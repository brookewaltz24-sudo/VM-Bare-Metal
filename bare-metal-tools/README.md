# Bare-metal monitoring tools and configuration

Everything used to monitor a sample run on the Dell OptiPlex 7010, except the
tool binaries themselves (they are third-party software: download them from
the official links below rather than from this archive).

## Contents

| Path | What it is |
|---|---|
| `scripts/verify_sample.ps1` | Checks a sample's SHA-256 right before it is run |
| `scripts/start_monitoring.ps1` | Starts FakeNet-NG and Process Monitor hidden, then lists the manual Regshot/Autoruns steps |
| `scripts/stop_monitoring.ps1` | Stops Procmon cleanly (`/Terminate`), exports the CSV, stops FakeNet-NG, collects the PCAP and hashes all logs |
| `scripts/intake_logs.sh` | Ubuntu analysis VM: mounts the log USB read-only, copies and hash-checks the logs, prints the wipe commands |
| `config/fakenet_notes.md` | The FakeNet-NG configuration used and its visible side effects |
| `config/vmx_hardening.txt` | The `.vmx` lines used to harden the VM side (for comparison) |
| `clonezilla_restore.md` | How the OptiPlex was reset between runs |

The analysis scripts that read these logs are in `../scripts/`.

## Tool manifest

Tools live in one non-default folder, `C:\Users\<user>\Documents\Support\`, under
innocuous names so a sample listing processes or files does not see analysis tools.

| Tool | Version | Official source | Renamed to (on disk) | Used for |
|---|---|---|---|---|
| Process Monitor (Sysinternals) | record yours: `(Get-Item .\svchelper.exe.exe).VersionInfo` | https://learn.microsoft.com/sysinternals/downloads/procmon | `svchelper.exe.exe` | Every process, file, registry and network event |
| Autoruns (Sysinternals) | record yours (as above) | https://learn.microsoft.com/sysinternals/downloads/autoruns | `sysreport.exe.exe` | Autostart entries before and after (File > Save, `.arn`) |
| Regshot | 1.9.0 x64 Unicode (from the report headers) | https://sourceforge.net/projects/regshot/ | `sysutil.exe.exe` | Registry before/after comparison |
| FakeNet-NG (Mandiant FLARE) | record yours: `netreport.exe.exe -h` banner | https://github.com/mandiant/flare-fakenet-ng/releases | `netreport.exe.exe` | Simulated internet + packet capture |
| Clonezilla Live | record yours (boot screen) | https://clonezilla.org/downloads.php | - | Disk image and restore between runs |
| Pafish / al-khaser | - | https://github.com/a0rtega/pafish, https://github.com/LordNoteworthy/al-khaser | - | Calibration only (VM-detection checks before/after hardening) |

The double `.exe.exe` is real: the files were renamed in File Explorer with
extensions hidden. It shows in the Regshot BAM entries, so use the full names in
PowerShell. Before submitting a repeat, record each binary's hash:

```powershell
Get-ChildItem $env:USERPROFILE\Documents\Support -File | Get-FileHash -Algorithm SHA256
```

## One run, in order

1. Re-image the OptiPlex (see `clonezilla_restore.md`); unplug the image drive.
2. Copy the sample in from the sample-only USB; remove the USB.
3. `.\start_monitoring.ps1 -Run 3` (as Administrator).
4. Regshot 1st shot; Autoruns File > Save `before3.arn`.
5. `.\verify_sample.ps1 -Path <sample>`; run the sample; wait 15 minutes. Do not touch anything the sample created.
6. Regshot 2nd shot + Compare (save the report); Autoruns File > Save `after3.arn`.
7. `.\stop_monitoring.ps1 -Run 3`.
8. Shut down; copy the log folder to the log USB; on the Ubuntu VM run `intake_logs.sh`.

## Known detection vectors left in place

- Regshot's window title is compiled in and was not changed.
- FakeNet-NG's behavior (answering every name with 192.0.2.123, the WinDivert driver,
  its root certificate) is detectable no matter what the file is called.
- Windows Defender was left on, as on a normal PC. It detected sample 003 in the VM
  only, which became one of the differences (see `../analysis/results.md`).
