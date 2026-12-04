#!/usr/bin/env python3
"""Filter a Regshot comparison report down to the changes that matter.

A 15-minute Regshot comparison on Windows 10 contains thousands of changes,
nearly all from Windows itself (servicing, certificates, telemetry, caches).
This script drops known noise, sorts what is left into categories
(persistence, execution evidence, network, security settings, ...), lists
every line that mentions the sample, and scrubs user, host and SID values.

Give one report, or two (VM and bare metal) to put the category counts side by side.

Usage:
  python3 regshot_filter.py REPORT.txt [--label "VM"] [REPORT2.txt --label2 "Bare metal"]
                            [--keyword HASHPREFIX ...] [--out filtered.md]

Handles both Regshot builds: ANSI/UTF-8 output and the Unicode build's
UTF-16LE output (with or without a byte-order mark). Standard library only.
"""
import argparse
import collections
import datetime as dt
import re
import sys

from scrub import Scrubber

SECTIONS = ("Keys deleted", "Keys added", "Values deleted", "Values added", "Values modified",
            "Files deleted", "Files added", "Files [attributes?] modified", "Folders added", "Folders deleted")

# (category, regex) - first match wins. Categories in KEEP are reported in full.
RULES = [
    ("Execution evidence: BAM", r"\\Services\\bam\\State\\"),
    ("Persistence: Run / RunOnce", r"\\CurrentVersion\\Run(Once|Services|ServicesOnce)?(\\|:|$)"),
    ("Persistence: services / drivers", r"\\CurrentControlSet\\Services\\|\\ControlSet00\d\\Services\\(?!bam\\)"),
    ("Persistence: scheduled tasks", r"\\Schedule\\TaskCache\\"),
    ("Persistence: Winlogon / IFEO / AppInit", r"\\Winlogon\\|Image File Execution Options|AppInit_DLLs|\\Explorer\\Shell Folders"),
    ("Execution evidence: Compatibility Assistant", r"Compatibility Assistant\\Store"),
    ("Execution evidence: UserAssist / MUICache", r"\\UserAssist\\|\\MuiCache\\"),
    ("Security: Windows Defender", r"Windows Defender|\\Microsoft Antimalware"),
    ("Security: Internet zones / proxy", r"\\Internet Settings\\(ZoneMap|Connections|ProxyEnable|ProxyServer|ProxyOverride)"),
    ("Network: interfaces / DHCP", r"\\Tcpip6?\\Parameters\\Interfaces\\|\\NetworkList\\|\\Dhcp"),
    ("Error reporting", r"Windows Error Reporting"),
    ("Input devices (DirectInput)", r"\\DirectInput\\"),
    # Noise: Windows' own background activity.
    ("Noise", r"SystemCertificates|Component Based Servicing|ContentDeliveryManager|\\Explorer\\SessionInfo|"
              r"Internet Settings\\5\.0\\Cache|\\Dfrg\\|Group Policy\\|\\OneDrive\\|\\CloudStore\\|\\Perflib|"
              r"\\WINEVT\\|DeliveryOptimization|WindowsUpdate|\\Tracing\\|\\Diagnostics\\|\\SideBySide\\|"
              r"\\Appx|AppModel|\\StateRepository|\\Notifications\\|\\PushNotifications\\|SettingSync|"
              r"\\Search\\|\\WindowsSearch|\\Store\\Configuration|\\BackgroundAccessApplications|"
              r"\\Explorer\\(FeatureUsage|RecentDocs|ComDlg32|StreamsMRU|Streams|BagMRU|Bags)|\\Shell\\Bag|"
              r"\\Microsoft\\Windows\\CurrentVersion\\Installer\\|\\Classes\\Local Settings|\\WMI\\Autologger|"
              r"\\Enum\\|\\DeviceClasses\\|\\SoftwareProtectionPlatform|\\Superfetch|\\Prefetcher|\\WaaSMedic|"
              r"\\UpdateOrchestrator|\\Edge|\\EdgeUpdate|\\Fax|\\Spooler|\\TaskFlow|\\Capability|"
              r"\\InstallService|\\WinTrust\\|\\Cryptography\\|\\Speech|\\InputPersonalization|\\IdentityCRL|"
              r"\\Identity\\|\\TokenBroker|\\Windows\\CurrentVersion\\Lock Screen|\\Shell Extensions\\Cached|"
              r"\\GameDVR|\\GameBar|\\Feeds|\\Shell\\Associations|\\FileExts\\|\\Sensor\\|\\Wcmsvc|"
              r"\\DeviceAccess|\\DeviceAssociationService|\\Time Zones|\\W32Time|\\TimeZoneInformation|\\SharedAccess"),
]
RULES = [(c, re.compile(r, re.I)) for c, r in RULES]


def decode(path):
    b = open(path, "rb").read()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return b.decode("utf-16")
    if b"\x00" in b[:4]:
        return b.decode("utf-16-le", "replace")
    return b.decode("utf-8-sig", "replace")


def parse(path):
    text = decode(path)
    meta, changes, totals = {}, [], {}
    section = None
    for line in text.splitlines():
        s = line.strip()
        if not s or set(s) == {"-"}:
            continue
        m = re.match(r"^(Regshot|Comments|Datetime|Computer|Username)[: ]\s*(.*)$", s)
        if m and section is None:
            meta[m.group(1)] = m.group(2)
            continue
        m = re.match(r"^([A-Za-z \[\]?]+): (\d+)$", s)
        if m:
            name = m.group(1).strip()
            totals[name] = int(m.group(2))
            section = name if name != "Total changes" else None
            continue
        if section:
            changes.append((section, s))
    return meta, changes, totals


def categorize(line):
    for cat, rx in RULES:
        if rx.search(line):
            return cat
    return "Other"


def bam_time(line):
    """BAM values start with an 8-byte FILETIME: the program's last run time (UTC)."""
    m = re.search(r":\s+((?:[0-9A-F]{2} ){8})", line)
    if not m:
        return ""
    ft = int.from_bytes(bytes.fromhex(m.group(1).replace(" ", "")), "little")
    try:
        return " (last run " + (dt.datetime(1601, 1, 1) + dt.timedelta(microseconds=ft // 10)).strftime("%Y-%m-%d %H:%M:%S UTC") + ")"
    except OverflowError:
        return ""


def report(path, label, keywords, S):
    meta, changes, totals = parse(path)
    for k in ("Username", "Computer"):          # scrub these names everywhere
        for v in meta.get(k, "").split(","):
            if v.strip():
                S.names.add(v.strip())
    by_cat = collections.defaultdict(list)
    hits = []
    for section, line in changes:
        cat = categorize(line)
        by_cat[cat].append((section, line))
        if any(k in line.lower() for k in keywords):
            hits.append((section, cat, line))
    return meta, totals, by_cat, hits


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("report2", nargs="?")
    ap.add_argument("--label", default="Report 1")
    ap.add_argument("--label2", default="Report 2")
    ap.add_argument("--keyword", action="append", default=[], help="text that identifies the sample (repeatable)")
    ap.add_argument("--max", type=int, default=40, help="max lines listed per category (default 40)")
    ap.add_argument("--out")
    a = ap.parse_args()

    S = Scrubber()
    kws = [k.lower() for k in a.keyword]
    runs = [(a.label, report(a.report, a.label, kws, S))]
    if a.report2:
        runs.append((a.label2, report(a.report2, a.label2, kws, S)))

    def trunc(x, n=420):
        x = S(x)
        return x if len(x) <= n else x[:n] + " …"

    out = ["# Regshot comparison, filtered\n"]
    p = out.append
    p("| | " + " | ".join(l for l, _ in runs) + " |\n|---|" + "---|" * len(runs))
    p("| Regshot build | " + " | ".join(r[0].get("Regshot", "") for _, r in runs) + " |")
    p("| Shots taken | " + " | ".join(r[0].get("Datetime", "").replace("  ,  ", " to ") for _, r in runs) + " |")
    p("| Total changes | " + " | ".join(f"{r[1].get('Total changes', sum(r[1].values())):,}" for _, r in runs) + " |")
    cats = [c for c, _ in RULES] + ["Other"]
    for c in cats:
        p(f"| {c} | " + " | ".join(f"{len(r[2].get(c, [])):,}" for _, r in runs) + " |")
    p("\n\"Noise\" is Windows' own background activity and is not listed. \"Other\" is listed "
      "only where it mentions the sample.\n")

    for label, (meta, totals, by_cat, hits) in runs:
        p(f"\n## {label}\n")
        p(f"### Lines that mention the sample ({len(hits)})\n")
        if not kws:
            p("No --keyword given.")
        for section, cat, line in hits[: a.max * 2]:
            extra = bam_time(line) if cat == "Execution evidence: BAM" else ""
            p(f"- [{section}] `{trunc(line)}`{extra}")
        if kws and not hits:
            p("None.")
        for c in cats:
            if c in ("Noise", "Other") or not by_cat.get(c):
                continue
            rows = by_cat[c]
            p(f"\n### {c} ({len(rows)})\n")
            for section, line in rows[: a.max]:
                p(f"- [{section}] `{trunc(line)}`")
            if len(rows) > a.max:
                p(f"- … {len(rows) - a.max} more")
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
