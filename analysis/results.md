---
title: "Analysis Results"
subtitle: "Side-by-side behavior of 8 VM-aware malware samples in a VM and on bare metal"
author: "Brooke Waltz · CYBR 498W Capstone · Faculty Mentor: Dr. Mohammad Almalag"
date: "Fall 2026"
---

# Summary

**4 of 8 samples behaved differently between the VM and bare metal. Only 1 of these (sample 001, ValleyRAT) is not explained by differences in the setup.**

![Results summary](results_chart.png)

| Run | Sample | Family | VM | Bare metal (OptiPlex) | Criteria that differ | Verdict | Cause |
|---|---|---|---|---|---|---|---|
| 1 | 007 | CloverGame stealer | `check.exe` read the GPU ("VMware SVGA 3D") and exited with code 99; the installer stopped | Same: read "Intel HD Graphics 2500", exited with code 99 | none | **Same** | GPU check rejected both machines |
| 2 | 009 | UpdaterSetup (vshell) | Payload tried C2 `23.224.221[.]82:4096`, had no route and crashed (0xC0000005) | Payload connected to the same C2 and stayed running | completion, network | **Different** | VM had no working network |
| 3 | 001 | ValleyRAT / SilverFox | Crashed 0.5 s after launch, twice (0xC0000005); no network, no Defender detection | Injected into `svchost.exe`, contacted C2 `18.166.93[.]101:670`, deleted itself | completion, files, network | **Different** | **Not explained by the setup** |
| 4 | 002 | Injector | Built a font cache, registered input devices, stayed idle | Same | none | **Same** | none |
| 5 | 003 | PureLogs loader (.NET) | Defender recorded a detection; the sample exited after 0.4 s, before any network use | No detection; connected to C2 `45.137.70[.]55:5888` | completion, network | **Different** | Windows Defender (VM only) |
| 6 | 006 | Fake Notepad++ installer | Same install, and the desktop shortcut was opened: payload ran, added a Run key and looked up its C2 domains | Same install; the shortcut was never opened, so the payload never ran | completion, registry, persistence, network | **Different** | User interaction (VM only) |
| 7 | 005 | main_kahre loader | Exited after 0.1 s; `explorer.exe` then looked up 2 C2 domains, which went unanswered | Exited after 0.08 s; `explorer.exe` then connected to 3 C2 domains | network only | **Same** | VM DNS never answered |
| 8 | 004 | escsvc (signed) | Exited after 0.12 s; nothing else | Exited after 0.05 to 0.08 s (launched twice); nothing else | none | **Same** | Inert when run alone |

# Method

**Samples.** The 8 samples come from MalwareBazaar and are tagged anti-VM, vmdetect or VMDetectloader. Hashes are listed in `samples/sample_list.md`. Each sample was run once in each environment, as `<sha256>.exe`, and observed for 15 minutes from launch.

**Comparison criteria** (from the project proposal):

1. **Completion:** did it run to completion, exit early, crash or hang?
2. **Files:** were the same files created, modified or deleted?
3. **Registry:** did the same registry changes occur?
4. **Network:** did the same outbound connections happen?
5. **Persistence:** did the same autostart entries appear?

A sample counts as **behaving differently** when it diverges on **2 or more** criteria. Each difference is then traced to a cause: either the malware reacting to the environment, or a difference in how the two environments were set up.

**Evidence.** The evidence comes from four sources, each reduced by a script in `scripts/`:

- Procmon: process tree, exit codes, crashes, Defender detections, file, registry and network events, and connections from other processes.
- Regshot: registry changes, with Windows noise filtered out.
- Autoruns: autostart entries before and after the run.
- FakeNet-NG packet captures: DNS, TLS, HTTP and direct-IP connections.

The sanitized output for every run is in `runs/runNN_sampleXXX/`.

# Results by sample

## Run 1 · Sample 007 · CloverGame stealer: **Same**

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Installer dropped `%APPDATA%\CloverGame Installer\check.exe`. `check.exe` read the display adapter (`PCI\VEN_15AD&DEV_0405`, "VMware SVGA 3D") and exited with code **99** after 0.64 s. The installer showed a dialog page and exited 0 | Same. `check.exe` read `PCI\VEN_8086&DEV_0152` ("Intel HD Graphics 2500") and exited with code **99** after 0.12 s. The installer exited 0 |
| Files | `check.exe`, NSIS dialog files | Same |
| Registry | Only Windows' own run records (BAM, Compatibility Assistant) | Same |
| Network | None from the sample | None |
| Persistence | None | None |

`check.exe` saw a virtual GPU in one environment and a real one in the other, but returned the same code in both, and the stealer stage never ran. Most likely this is a "minimum requirements" GPU check that both a VMware adapter and a 2012 integrated GPU fail. **Lesson:** a bare-metal machine also has to look like a real, current PC.

## Run 2 · Sample 009 · UpdaterSetup (vshell): **Different** (cause: VM network)

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Dropped `%TEMP%\ChromeSetup\rollback.exe`, which started 1.5 s after launch. The installer exited 0. `rollback.exe` **crashed** (0xC0000005, WerFault) about 20 s later, as soon as Windows gave up on its connection | Same drop and start (1.1 s). `rollback.exe` **stayed running** and idle until the end of the window |
| Files | `rollback.exe` | Same |
| Registry | Internet zone settings (`ZoneMap\ProxyBypass`, `IntranetName`, `UNCAsIntranet`, `AutoDetect`) | Same |
| Network | Tried `23.224.221[.]82:4096`; Windows retried 4 times and gave up. No route, so no packet left the guest | Connected to `23.224.221[.]82:4096`, sent a handshake beginning `w64` plus the IP, and FakeNet-NG echoed it |
| Persistence | None | None |

The sample behaved identically until its first connection, and it did not detect the VM before calling home. The split comes from the VM's broken network: a stager that does not handle a failed connection crashed. This is a **methodology finding**: a broken simulated network can make malware look as if it "crashed in the sandbox".

## Run 3 · Sample 001 · ValleyRAT / SilverFox: **Different** (cause: environment, not explained by the setup)

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Loaded `setupapi`, `cfgmgr32`, `devobj`, `wintrust` and `crypt32` (device and driver-signature enumeration), then **crashed** within 0.5 s with 0xC0000005, both times it was launched (WerFault for each) | Same device and driver enumeration (it read `C:\Windows\INF`, `display.PNF` and the DriverStore), then **ran**. It exited 0 after 1.2 s |
| Files | None (it crashed) | **Deleted itself**: two `cmd.exe /c timeout 2 & del /f /q "<itself>"` |
| Registry | None | None beyond Windows' run records |
| Network | None | About 1 s in, a new thread appeared in the Task Scheduler `svchost.exe` (PID 1276). 10 ms later that svchost connected to **`18.166.93[.]101:670`** and sent a 60-byte encoded packet, which FakeNet-NG echoed (seen in both Procmon and the PCAP) |
| Persistence | None in 15 minutes | None in 15 minutes |

**This is the one difference that the setup cannot explain:**

- **Network:** the crash happens half a second after launch, before any network use, so the VM's network problem cannot be the cause.
- **Defender:** Defender made no new detection record in the VM during the run (it only scanned the file on access), and the crash was reported by Windows Error Reporting, not by Defender.
- **User interaction:** nobody interacted with the sample in either environment.
- **Order of events:** the crash follows the same device and driver enumeration that ran on bare metal. Whether it is a deliberate "crash when a VM is detected" or a bug triggered by VMware's virtual devices cannot be told from these logs. Either way, a VM sandbox would have reported this sample as a crashing file that does nothing, while on real hardware it injected into a system process, contacted its server and erased itself.

This matches the BareBox (2011) finding on a small scale. It is a single run, so repeating it is the first next step.

## Run 4 · Sample 002 · Injector: **Same**

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | First launch exited at once with 0xC000042C (it needs administrator rights). It was relaunched 4 s later and stayed running with no exit in the window | Started and stayed running with no exit in the window |
| Files | `%LOCALAPPDATA%\font_index_v5.cache`, written once at startup (140 writes, 32,752 bytes) | Same file (139 writes, 32,524 bytes) |
| Registry | DirectInput registration of the keyboard and mouse (VMware virtual devices `VID_0E0F`) | Same, with the real devices (`VID_17EF` Lenovo, `VID_046D` Logitech) |
| Network | None | None |
| Persistence | None | None |

## Run 5 · Sample 003 · PureLogs loader: **Different** (cause: Windows Defender)

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Loaded .NET and `amsi.dll`. **Defender created a new detection record** during each launch (`DetectionHistory\12\43C22690-…` at 5:35:06.84, `…\08\D471379A-…` at 5:35:16.20). The sample exited 0 after 0.38 s and 0.52 s and never loaded a networking library | No detection. It kept loading .NET libraries, probed for `Mncrbtyd.dll` / `Mncrbtyd.exe` next to itself, loaded the network libraries and exited 0 after 1.5 s |
| Files | None | None |
| Registry | None | None |
| Network | None attempted | Connected straight to **`45.137.70[.]55:5888`** (no DNS lookup) and sent 1 + 4 + 32 bytes |
| Persistence | None | None |

This is a real difference, but antivirus caused it, not VM detection. The VM's Defender had newer definitions. **Lesson:** treat antivirus as an uncontrolled variable unless it is configured identically on both sides.

## Run 6 · Sample 006 · Fake Notepad++ installer: **Different** (cause: user interaction)

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Gentee installer unpacked to `%TEMP%`, ran `cmd.exe /c deldll.bat` and exited 0 after 27 s. Then **explorer.exe started the payload `ress\M9OLUM4P.exe` through the desktop shortcut**, twice (6 s and 90 s after install), with argument `gh5gg`. It started a decoy `notepad.exe` and Notepad++'s updater `gup.exe` | Same installer behavior, exited 0 after 17 s. **The payload never started** |
| Files | `C:\Notepad++_3.2.3\` (real-looking Notepad++ plus `ress\M9OLUM4P.exe`, `M9OLUM4P.1CCE`, `libcef.dll`) and `Desktop\Notepad++.lnk` pointing at the payload | **Identical set of files and shortcut** |
| Registry | `HKCU\Software\Notepad++\InstLang`, and the payload added **Run key `M9OLUM4PM9OLUM4P`** | `InstLang` only |
| Network | DNS lookups of `sbido[.]com` and `xumeno[.]com` (unanswered) | None |
| Persistence | Run key (logon persistence) | None |

The malware behaved identically. The difference is whether someone opened the "Notepad++" shortcut, which is exactly the attack's design: the victim believes they installed Notepad++ and opens it. **Lesson:** user interaction must be identical on both sides, or the comparison measures the analyst rather than the malware.

## Run 7 · Sample 005 · main_kahre loader: **Same** (network outcome differs)

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Loaded only `ntdll`, `kernel32` and `KernelBase`, then exited 0 after 0.13 s and 0.29 s (launched twice) | Same, exited 0 after 0.08 s |
| Files / registry / persistence | None | None |
| Network | Right after it exited, DNS lookups of `recap-check[.]org` and `cap-recheck[.]org`, never answered | 27 ms after it exited, **`explorer.exe`** (its parent) opened HTTPS connections to `recap-check[.]org`, `cap-recheck[.]org` and `systemformating[.]rest` |

The sample tried the same thing in both environments. The C2 traffic comes from `explorer.exe`, which points to injection into its parent process (the sample is tagged process-hollowing). Only the network outcome differs, and it differs because the VM's DNS never answered. That is 1 criterion, so the sample counts as the same.

## Run 8 · Sample 004 · escsvc (signed ValleyRAT dropper): **Same**

| Criterion | VM | Bare metal |
|---|---|---|
| Completion | Loaded standard libraries, exited 0 after 0.12 s | Same, exited 0 after 0.08 s and 0.05 s (launched twice) |
| Files / registry / network / persistence | None (Autoruns: only a Defender definition-driver change) | None (Autoruns: only FakeNet-NG's WinDivert driver) |

This sample is most likely a legitimately signed carrier for DLL side-loading. It needs its companion DLL, or its original file name, to do anything. It gives no evidence either way about VM detection.

# What this means

**For the research question.** With a hardened VM and today's samples, a VM-versus-bare-metal gap still exists, but it is rarer than the BareBox results suggest. Here it was 1 sample in 8. Three more samples looked different only because the two environments were not configured the same way.

**For IT technicians, students and small teams.** Before concluding that "the malware detected my sandbox", rule out the following:

1. **A broken simulated network.** Make sure DNS gets answers and connections succeed inside the VM. A stager that cannot connect may simply crash (009).
2. **Antivirus.** A detection in one environment and not the other is not evasion (003).
3. **User interaction.** Opening a dropped shortcut changes everything (006).
4. **Old or odd hardware.** Bare metal can be rejected too (007).

Once those are controlled, a second look on a cheap bare-metal machine can still reveal behavior that a VM never shows. Sample 001 appeared to crash harmlessly in the VM, while on bare metal it injected into a system process, called its server and deleted itself.

**Cost and benefit.** The bare-metal side needed one used office PC, a spare hard drive for the Clonezilla image and a few USB sticks. Its main cost was time: a full re-image and a log transfer after every run.

# Indicators observed (defanged)

| Sample | Indicator | Seen in |
|---|---|---|
| 009 | `23.224.221[.]82:4096` | Bare metal (connected); VM (attempted, no route) |
| 001 | `18.166.93[.]101:670` | Bare metal only (from an injected `svchost.exe`) |
| 003 | `45.137.70[.]55:5888` | Bare metal only |
| 005 | `recap-check[.]org`, `cap-recheck[.]org`, `systemformating[.]rest` | Bare metal (all 3, connected); VM (first 2, DNS unanswered) |
| 006 | `sbido[.]com`, `xumeno[.]com` | VM only (payload ran there) |
