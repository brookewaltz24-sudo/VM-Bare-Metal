# Per-run results

Sanitized output of the scripts in `../scripts/` for every run. Raw logs are not published (they contain user and host names and are up to 2 GB each).

| Run | Sample | Family | Verdict | Cause | Folder |
|---|---|---|---|---|---|
| 1 | 007 | CloverGame stealer | **Same** | GPU check rejected both machines | [`run01_sample007/`](run01_sample007/) |
| 2 | 009 | UpdaterSetup (vshell) | **Different** | VM had no working network | [`run02_sample009/`](run02_sample009/) |
| 3 | 001 | ValleyRAT / SilverFox | **Different** | Not explained by the setup | [`run03_sample001/`](run03_sample001/) |
| 4 | 002 | Injector | **Same** | - | [`run04_sample002/`](run04_sample002/) |
| 5 | 003 | PureLogs loader | **Different** | Windows Defender (VM only) | [`run05_sample003/`](run05_sample003/) |
| 6 | 006 | Fake Notepad++ installer | **Different** | User interaction (VM only) | [`run06_sample006/`](run06_sample006/) |
| 7 | 005 | main_kahre loader | **Same** | VM DNS never answered (network only) | [`run07_sample005/`](run07_sample005/) |
| 8 | 004 | escsvc (signed) | **Same** | Inert when run alone | [`run08_sample004/`](run08_sample004/) |

Network captures: [`pcap_summary_vm.md`](pcap_summary_vm.md) and [`pcap_summary_baremetal.md`](pcap_summary_baremetal.md).

Times inside each file are that machine's own clock; compare times only within one file.
