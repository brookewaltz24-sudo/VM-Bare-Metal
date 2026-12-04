#!/usr/bin/env python3
"""Summarize what one malware sample did in a Process Monitor CSV export.

The sample is found by part of its file name (we ran every sample as
<sha256>.exe, so the first 8+ characters of the hash work). The script
follows every process the sample started (children, grandchildren, ...),
and reports process starts/exits and exit codes, crashes (WerFault), Defender
detections, file and registry writes, network connections and loaded DLLs.

Optionally writes a sanitized CSV containing only the sample's process tree
(plus Defender and WerFault rows), safe to publish.

Usage:
  python3 procmon_summary.py LOG.CSV HASHPREFIX [--minutes 15] [--label "VM 001"]
                             [--out report.md] [--extract sanitized.csv]

Export the CSV from Procmon with the default columns:
Time of Day, Process Name, PID, Operation, Path, Result, Detail.
Standard library only.
"""
import argparse
import collections
import csv
import datetime as dt
import re
import sys

from scrub import Scrubber, defang_text_ips, is_private_ip

csv.field_size_limit(1 << 30)

PID_RE = re.compile(r"PID: (\d+)")
PPID_RE = re.compile(r"Parent PID: (\d+)")
GUID_FILE = re.compile(r"\\DetectionHistory\\\d+\\[0-9A-F-]{36}$", re.I)
IPV4 = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
EXIT_RE = re.compile(r"Exit Status: (-?\d+)")
WRITE_OPS = {"WriteFile", "SetDispositionInformationFile", "SetRenameInformationFile", "CreateFile"}
REG_WRITE_OPS = {"RegSetValue", "RegCreateKey", "RegDeleteValue", "RegDeleteKey"}
NET_PREFIXES = ("TCP ", "UDP ")
INTERESTING_DLLS = ("ws2_32", "wininet", "winhttp", "amsi", "dnsapi", "crypt32", "wintrust", "dxgi",
                    "d3d", "setupapi", "wbem", "wmi", "vbox", "vmware", "sbiedll", "dbghelp")
STATUS_NAMES = {0: "0 (success)", -1073741819: "0xC0000005 (access violation / crash)",
                -1073740940: "0xC0000374 (heap corruption)", -1073741510: "0xC000013A (Ctrl+C / closed)",
                -1073740972: "0xC0000354 (debugger)", -1073741676: "0xC0000094 (divide by zero)",
                -1073740791: "0xC0000409 (stack buffer overrun)", -1073741502: "0xC0000142 (DLL init failed)",
                -1073740756: "0xC000042C (elevation required)"}


def parse_time(s):
    for fmt in ("%I:%M:%S.%f %p", "%H:%M:%S.%f"):
        try:
            # Procmon gives 7 fractional digits; strptime accepts 6.
            head, _, tail = s.partition(".")
            frac, _, ampm = tail.partition(" ")
            return dt.datetime.strptime(f"{head}.{frac[:6]} {ampm}".strip(), fmt)
        except ValueError:
            continue
    return None


def status_text(code):
    code = int(code)
    return STATUS_NAMES.get(code, f"{code} (0x{code & 0xFFFFFFFF:08X})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("hashprefix", help="first characters of the sample's file name, e.g. 08f52a82")
    ap.add_argument("--minutes", type=float, default=15, help="stop this many minutes after first launch (default 15)")
    ap.add_argument("--label", default="")
    ap.add_argument("--out", help="write the markdown report here (default: stdout)")
    ap.add_argument("--extract", help="write a sanitized CSV of the sample's process tree here")
    a = ap.parse_args()

    prefix = a.hashprefix.lower()
    scrub = Scrubber()
    tree = set()            # live PIDs belonging to the sample
    followed = set()        # every PID ever followed
    pid_seen = set()        # PIDs whose Process Start we have seen
    names = {}              # PID -> process name
    launches, exits, creates = [], [], []
    ops = collections.Counter()
    files, regw, net, dlls, werfault, defender = [], [], [], set(), [], []
    defender_updates = []   # rewrites of existing detection records
    other_net = []          # connections by processes outside the tree (possible injection)
    first = last = start = None
    rows = 0
    wr = None
    if a.extract:
        fx = open(a.extract, "w", newline="", encoding="utf-8")
        wr = csv.writer(fx)
        wr.writerow(["Time of Day", "Process Name", "PID", "Operation", "Path", "Result", "Detail"])

    with open(a.csv, newline="", encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f):
            rows += 1
            t = r["Time of Day"]
            if first is None:
                first = t
            last = t
            name, pid, op, path, det = r["Process Name"], r["PID"], r["Operation"], r["Path"], r["Detail"]
            if start is not None and a.minutes:
                tt = parse_time(t)
                if tt and tt < start:          # crossed midnight
                    tt += dt.timedelta(days=1)
                if tt and (tt - start).total_seconds() > a.minutes * 60:
                    break

            is_sample_name = name.lower().startswith(prefix)
            if op == "Process Start":
                ppid = (PPID_RE.search(det) or [None, "?"])[1]
                cmdline = det.split("Command line:", 1)[-1].split(", Current directory")[0]
                pid_seen.add(pid)
                # The sample itself: its own image path is on the command line.
                # (Process names cannot be trusted alone: Procmon can show a stale
                # name when Windows reuses a PID.) Children: parent is alive in the tree.
                if prefix in cmdline.lower() or ppid in tree:
                    if start is None:
                        start = parse_time(t)
                    is_wer = "werfault" in cmdline.lower()
                    if not is_wer:
                        tree.add(pid)
                        followed.add(pid)
                    names[pid] = name
                    launches.append((t, name, pid, ppid))
            elif is_sample_name and pid not in tree and pid not in pid_seen and start is None:
                # The log began after the sample started: adopt it on first sight.
                start = parse_time(t)
                tree.add(pid)
                followed.add(pid)
                names[pid] = name
            in_tree = pid in tree

            if op == "Process Create" and in_tree:
                cmd = det.split("Command line:", 1)[-1].strip()
                creates.append((t, name, path, cmd))
            if "WerFault" in name and op == "Process Start" and any(f"-p {p} " in det + " " for p in followed):
                werfault.append((t, det.split("Command line:", 1)[-1].split(", Current directory")[0].strip()))
            if name.lower().startswith("msmpeng") and "\\DetectionHistory\\" in path:
                # A new detection record is a new GUID file under DetectionHistory\NN\.
                # Opening folders or rewriting an existing record is routine housekeeping.
                if op == "CreateFile" and "OpenResult: Created" in det and GUID_FILE.search(path):
                    defender.append((t, "new detection record", path))
                elif op == "WriteFile" and GUID_FILE.search(path):
                    defender_updates.append((t, path))

            if not in_tree and op == "TCP Connect" and start is not None:
                remote = path.rsplit("-> ", 1)[-1].rsplit(":", 1)[0]
                tt = parse_time(t)
                early = tt is not None and 0 <= (tt - start).total_seconds() <= 60
                if (IPV4.match(remote) and not is_private_ip(remote)) or early:
                    other_net.append((t, name, pid, path, "direct to public IP" if IPV4.match(remote) and not is_private_ip(remote) else "within 60 s of launch"))
            keep = in_tree or (other_net and other_net[-1][0] == t) or (werfault and werfault[-1][0] == t) or \
                (defender and defender[-1][0] == t)
            if in_tree:
                ops[op] += 1
                if op == "Process Exit":
                    m = EXIT_RE.search(det)
                    exits.append((t, name, pid, status_text(m.group(1)) if m else "?"))
                    tree.discard(pid)       # Windows may reuse this PID later
                elif op in ("WriteFile", "SetDispositionInformationFile", "SetRenameInformationFile") and r["Result"] == "SUCCESS":
                    files.append((op, path))
                elif op in REG_WRITE_OPS and r["Result"] == "SUCCESS" and \
                        (op != "RegCreateKey" or "REG_CREATED_NEW_KEY" in det):
                    regw.append((op, path, det))
                elif op.startswith(NET_PREFIXES):
                    net.append((t, name, op, path, r["Result"]))
                elif op == "Load Image":
                    low = path.lower()
                    if any(k in low for k in INTERESTING_DLLS):
                        dlls.add(path.rsplit("\\", 1)[-1])
            if wr and keep:
                wr.writerow([t, name, pid, op, defang_text_ips(scrub(path)), r["Result"], defang_text_ips(scrub(det))])
    if wr:
        fx.close()

    def S(x):
        return defang_text_ips(scrub(x))

    out = []
    p = out.append
    p(f"# Procmon summary{': ' + a.label if a.label else ''}\n")
    p(f"- Rows read: {rows:,} (log {first} to {last}); window: {a.minutes:g} min after first launch")
    p(f"- Sample processes followed: {len(followed)}\n")
    if not followed:
        p(f"**No process whose name starts with `{prefix}` was found in this log.**")
    p("## Process starts\n\n| Time | Process | PID | Parent PID |\n|---|---|---|---|")
    for t, n, pid, pp in launches:
        p(f"| {t} | {S(n)} | {pid} | {pp} |")
    p("\n## Processes created by the sample\n\n| Time | Parent | Image | Command line |\n|---|---|---|---|")
    for t, n, path, cmd in creates:
        p(f"| {t} | {S(n)} | `{S(path)}` | `{S(cmd)[:160]}` |")
    p("\n## Exits\n\n| Time | Process | PID | Exit status |\n|---|---|---|---|")
    for t, n, pid, st in exits:
        p(f"| {t} | {S(n)} | {pid} | {st} |")
    p("\n## Crashes (WerFault started for a sample process)\n")
    p("\n".join(f"- {t}: `{S(c)}`" for t, c in werfault) or "None")
    p("\n## Windows Defender detections in this window\n")
    p("A new detection creates a new record file under `DetectionHistory\\NN\\<GUID>`. "
      "Rewrites of records that already existed (older detections) are counted separately.\n")
    p("\n".join(f"- {t}: {op} `{S(path)}`" for t, op, path in defender[:20]) or "No new detection record.")
    if defender_updates:
        p(f"\nRewrites of existing detection records: {len(defender_updates)} "
          f"(first at {defender_updates[0][0]}).")
    p("\n## Network events\n")
    if net:
        p("| Time | Process | Operation | Connection | Result |\n|---|---|---|---|---|")
        for t, n, op, path, res in net[:60]:
            p(f"| {t} | {S(n)} | {op} | `{S(path)}` | {res} |")
    else:
        p("None")
    p("\n## Connections by other processes (possible injected code)\n")
    p("TCP connects by processes outside the sample's tree that went straight to a public IP, or "
      "happened within 60 s of launch. Injected code runs inside another process, so it shows up here.\n")
    if other_net:
        p("| Time | Process | PID | Connection | Why listed |\n|---|---|---|---|---|")
        for t, n, pid, path, why in other_net[:40]:
            p(f"| {t} | {S(n)} | {pid} | `{S(path)}` | {why} |")
    else:
        p("None")
    p("\n## Files written (unique paths)\n")
    seen = collections.OrderedDict((S(path), op) for op, path in files)
    p("\n".join(f"- {op}: `{path}`" for path, op in list(seen.items())[:80]) or "None")
    p("\n## Registry writes (unique keys/values)\n")
    seen = collections.OrderedDict((S(path), (op, S(det)[:120])) for op, path, det in regw)
    p("\n".join(f"- {op}: `{path}` {det}" for path, (op, det) in list(seen.items())[:80]) or "None")
    p("\n## Notable DLLs loaded\n")
    p(", ".join(sorted(dlls)) or "None")
    p("\n## Operation counts (sample process tree)\n")
    p("\n".join(f"- {op}: {c:,}" for op, c in ops.most_common(15)) or "None")
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
