# Analysis scripts

Python 3 scripts that turn the raw logs from one run into short, sanitized reports.
They were run on the Ubuntu analysis VM (never on a machine that ran a sample).

```bash
pip install -r requirements.txt    # olefile and dpkt; the rest is standard library
```

| Script | Input | Output |
|---|---|---|
| `procmon_summary.py` | Procmon CSV export + the sample's file-name prefix (its hash) | Process tree, exit codes, crashes (WerFault), new Windows Defender detection records, the sample's network/file/registry activity, connections by *other* processes (injected code), and optionally a sanitized CSV extract |
| `regshot_filter.py` | One or two Regshot comparison reports (ANSI or Unicode build) | Category counts side by side (persistence, execution evidence, Defender, network, ...), every line that mentions the sample; Windows background noise dropped |
| `arn_diff.py` | Autoruns `.arn` snapshots before and after | Autostart entries added and removed, with publisher and timestamp |
| `pcap_summary.py` | FakeNet-NG / tcpdump `.pcap` files | DNS names, TLS server names, HTTP requests, DHCP request/reply counts (isolation check), ICMP unreachable, direct-to-IP connections (hard-coded C2) |
| `scrub.py` | (library) | Removes user names, computer names, SIDs and e-mail addresses; defangs non-Microsoft domains and public IPs |

## Examples (the exact commands behind `runs/`)

```bash
# Procmon (zip files can be streamed without unpacking)
unzip -p LogfileOpti3.zip | python3 procmon_summary.py /dev/stdin 08f52a82 \
    --label "Run 3, sample 001, Bare metal" \
    --out ../runs/run03_sample001/baremetal/procmon_summary.md \
    --extract ../runs/run03_sample001/baremetal/procmon_sample_events.csv

# Regshot, VM and bare metal side by side
python3 regshot_filter.py vm_res-x64.txt bm_res-x64.txt --label VM --label2 "Bare metal" \
    --keyword 08f52a82 --out ../runs/run03_sample001/regshot_filtered.md

# Autoruns
python3 arn_diff.py pre3.arn after3.arn --label "Run 3, bare metal" --out autoruns_diff.md

# Packet captures; "@start" keeps only packets after that UTC time (useful when
# FakeNet-NG kept appending to one capture across VM snapshot reverts)
python3 pcap_summary.py ../runs/pcap_summary_vm.md \
    "Run 3 / 001=packets_20261027_135919.pcap@2026-10-28 01:15:32"
```

## Notes on how they work

- **Finding the sample in Procmon.** Each sample was run as `<sha256>.exe`, so the script looks for the hash prefix on a `Process Start` command line and follows every child process from there. Process *names* alone are not trusted: Windows reuses PIDs, and Procmon can show a stale name. In the VM log for 001, a later Defender maintenance task appeared under the sample's name.
- **Defender detections.** A new detection creates a new record file under `ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory\NN\<GUID>`. Only those count. Opening the folder or rewriting an older record is routine and is not counted.
- **Injected code.** Code injected into another process does not appear in the sample's process tree. So the Procmon report also lists TCP connections from any process that go straight to a public IP, or that happen within 60 s of launch. This is how the `svchost.exe` connection for 001 and the `explorer.exe` connections for 005 were found.
- **Time window.** By default the Procmon report stops 15 minutes after the first launch (`--minutes`).
