#!/usr/bin/env python3
"""Compare two Autoruns snapshots (.arn files saved from the Autoruns GUI,
File > Save) and list the autostart entries that were added or removed.

An .arn file is an OLE compound file. Each entry lives in a storage
Items/<n>/ with one stream per field; strings are stored as a 4-byte
character count followed by UTF-16LE text.

Usage:
  python3 arn_diff.py BEFORE.arn AFTER.arn [--label "Run 8, bare metal"] [--out diff.md]

Requires: olefile (pip install olefile)
"""
import argparse
import collections
import sys

import olefile

from scrub import Scrubber

import datetime as dt

STRING_FIELDS = ("Name", "KeyOrValueName", "ImagePath", "Description", "Publisher", "AdditionalPath")


def read_string(blob):
    if not blob or len(blob) < 4:
        return ""
    n = int.from_bytes(blob[:4], "little")
    return blob[4:4 + 2 * n].decode("utf-16le", "replace").rstrip("\x00")


def read_filetime(blob):
    if not blob or len(blob) < 8:
        return ""
    ft = int.from_bytes(blob[:8], "little")
    if ft <= 0:
        return ""
    try:
        return (dt.datetime(1601, 1, 1) + dt.timedelta(microseconds=ft // 10)).strftime("%Y-%m-%d %H:%M:%S")
    except OverflowError:
        return ""


def load(path):
    """Return the autostart entries in an .arn file as dicts with
    Location, Entry, ImagePath, Publisher, Description, Time."""
    ole = olefile.OleFileIO(path)
    items = collections.defaultdict(dict)
    for parts in ole.listdir(streams=True, storages=False):
        if len(parts) == 3 and parts[0] == "Items":
            items[parts[1]][parts[2]] = ole.openstream(parts).read()
    entries = []
    location = ""
    for k in sorted(items, key=lambda x: int(x) if x.isdigit() else 0):
        f = items[k]
        s = {name: read_string(f.get(name)) for name in STRING_FIELDS}
        if "ImagePath" not in f:
            # Rows with no ImagePath stream are location headers (e.g. HKLM\...\Run).
            location = s["Name"] or location
            continue
        entries.append({"Location": location, "Entry": s["Name"], "ImagePath": s["ImagePath"],
                        "Publisher": s["Publisher"], "Description": s["Description"],
                        "Time": read_filetime(f.get("TimeStamp"))})
    ole.close()
    return entries


def key(e):
    return (e.get("Location", "").lower(), e.get("Entry", "").lower(), e.get("ImagePath", "").lower())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--label", default="")
    ap.add_argument("--out")
    a = ap.parse_args()

    before, after = load(a.before), load(a.after)
    kb, ka = {key(e): e for e in before}, {key(e): e for e in after}
    added = [ka[k] for k in ka if k not in kb]
    removed = [kb[k] for k in kb if k not in ka]
    S = Scrubber()

    def row(e):
        cells = [e.get("Location", ""), e.get("Entry", ""), e.get("ImagePath", ""), e.get("Publisher", ""), e.get("Time", "")]
        return "| " + " | ".join(S(c).replace("|", "\\|") for c in cells) + " |"

    out = [f"# Autoruns diff{': ' + a.label if a.label else ''}\n",
           f"Entries before: {len(before):,}. After: {len(after):,}. Added: {len(added)}. Removed: {len(removed)}.\n",
           "Unsigned or unknown-publisher entries are the ones to look at first.\n",
           f"## Added after the run ({len(added)})\n"]
    hdr = "| Location | Entry | Image path | Publisher | Timestamp |\n|---|---|---|---|---|"
    out += [hdr] + [row(e) for e in added] if added else ["None."]
    out += [f"\n## Removed after the run ({len(removed)})\n"]
    out += [hdr] + [row(e) for e in removed] if removed else ["None."]
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
