---
title: "Limitations, Validity and Lessons Learned"
subtitle: "Bare-Metal vs. VM Malware Analysis"
author: "Brooke Waltz · CYBR 498W Capstone"
date: "Fall 2026"
---

This document lists everything that limits how far the results can be trusted, in rough order of impact. It also lists what changed from the proposal and what a repeat should do differently.

# 1. Differences between the two environments (biggest impact)

| Limitation | Effect on results | Fix for a repeat |
|---|---|---|
| **The VM's simulated network did not work.** The guest had a self-assigned 169.254.x.x address and no default route on VMnet2, so FakeNet-NG's DNS answers never arrived and direct-IP connections failed with "no route" | Sample 009's stager crashed after its connection failed in the VM, but stayed running on bare metal. Sample 005's C2 lookups went unanswered in the VM only. The VM shows less network activity overall | Give the guest a static IP, gateway and DNS pointing at itself before starting FakeNet-NG. Check with `Resolve-DnsName` before every run |
| **Windows Defender was on in both environments, with different definitions** (the VM was updated during the project; the OptiPlex image was not) | Sample 003 was detected and stopped in the VM only, which looks like evasion but is not | Either turn Defender off on both, or snapshot both with identical definition versions (`Get-MpComputerStatus`) |
| **User interaction differed.** In the VM, sample 006's desktop shortcut was opened (explorer.exe launched the payload twice); on bare metal it never was | 006's payload, Run-key persistence and C2 lookups appear in the VM only | Touch nothing during the 15 minutes, or script the same interaction on both sides |
| **Hardware realism.** The OptiPlex is a 2012 office PC with Intel HD 2500 graphics | Sample 007's GPU check rejected the bare-metal machine just as it rejected the VMware adapter. "Bare metal" is not enough; it must also look like a real, current PC | Use newer hardware or a discrete GPU for the bare-metal side |
| **Different Regshot builds**: 1.9.0 x64 ANSI in the VM, 1.9.0 x64 Unicode on the OptiPlex | Report encodings and some counts differ. `regshot_filter.py` handles both | Use the same build on both |

# 2. Method and data limitations

- **One run per sample per environment.** The proposal planned 2 repeat runs for any sample that diverged. Time did not allow it, so no difference has been shown to be reproducible.
- **8 samples, not the planned 10 to 15.** The 8 samples span 6 families (ValleyRAT/SilverFox ×3, vshell, PureLogs, a multiablo loader, an injector and the CloverGame stealer). That is enough for a case study but not for statistics.
- **15-minute window instead of 45 minutes.** Malware that waits longer than 15 minutes (sleep timers, scheduled stages) would look inert in both environments.
- **CAPE was built but not used to launch the samples.** All runs were manual with the same in-guest tools as the bare-metal side. This makes the comparison fairer (same tools on both sides), but CAPE's own report was not used as a cross-check.
- **Regshot was registry-only** (its folder scan was off), so file changes come from Procmon, not Regshot.
- **The tool start order was not identical in every run.** For example, Regshot's first shot was sometimes taken after FakeNet-NG had started, so FakeNet's own registry changes appear in some reports. The filter script labels these.
- **Clocks were inconsistent.** The OptiPlex Procmon clock is 8 hours off from its Regshot and PCAP clock. The VM's Procmon times line up with US Pacific time, while its Regshot and capture times are in UTC. Times are only compared within one log, never across logs.
- **Some logs come from a different attempt than the others.** The VM Regshot report for sample 002 was taken on 11/3, in a later re-run, while its Procmon and PCAP are from 10/27. The VM Regshot for sample 005 is missing. VM Autoruns snapshots are only available for run 8. The bare-metal Autoruns baseline for run 1 was saved from an earlier state of the image (before 7-Zip was added and some scheduled tasks were removed), so its diff shows those image changes as well.
- **Samples were sometimes launched twice** (the first launch of 002 in the VM failed for lack of administrator rights, and 001, 003 and 005 were started twice in the VM). Each launch is reported separately.
- **Code injection is inferred, not observed.** Procmon does not record cross-process memory writes. Injection for 001 (into svchost.exe) and 005 (into explorer.exe) is inferred from timing: a connection to the sample's C2 address from another process milliseconds after the sample acted.
- **Procmon can show a stale process name when Windows reuses a PID.** In the VM log for 001, a later Defender maintenance task was shown under the sample's name. `procmon_summary.py` identifies samples by their command line, not their name, to avoid this.

# 3. Containment limitations

- Firmware integrity was not verified after each run (tools like CHIPSEC were out of scope). A verified BIOS recovery USB was kept instead.
- The tools' own artifacts can be detected: Regshot's compiled-in window title, the FakeNet-NG WinDivert driver, its root certificate and its "every name resolves to 192.0.2.123" behavior.
- All 8 VM runs wrote their logs to one virtual log disk. Only data files (CSV, TXT, PCAP, ARN) were written there and they were only read on the analysis VM, so the cross-contamination risk is low but not zero.

# 4. What could have been done differently

1. Fix the VM's network so that FakeNet-NG answers there exactly as it does on bare metal.
2. Control Windows Defender: off on both, or identical definitions on both.
3. Use the same Regshot build, the same tool start order and a static IP on both machines.
4. Use a fresh log disk or USB for every run, and record the date and the time zone with each log.
5. Run each sample at least twice per environment, and longer than 15 minutes.
6. Use CAPE to automate the VM runs, keeping the same in-guest tools, so the runs are consistent.

# 5. Validity of the main finding

Despite these limitations, the main finding holds: sample 001 crashed in the VM before doing anything, while on bare metal it ran, contacted its server and deleted itself. None of the setup differences explain that. The crash came within half a second, before any network use, so the broken VM network is not the cause. No Defender detection was recorded for it in the VM, so antivirus is not the cause either. Nobody interacted with the sample, and it was launched the same way in both environments. It is still a single run, so a repeat run is the first thing to do next.
