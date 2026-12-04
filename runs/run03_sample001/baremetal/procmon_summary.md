# Procmon summary: Run 3, sample 001, Bare metal (OptiPlex)

- Rows read: 1,912,934 (log 5:45:59.2690814 PM to 5:59:59.9984445 PM); window: 15 min after first launch
- Sample processes followed: 7

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 5:45:59.2690879 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 6608 | 4640 |
| 5:46:00.4555433 PM | cmd.exe | 2908 | 6608 |
| 5:46:00.4690511 PM | Conhost.exe | 2256 | 2908 |
| 5:46:00.4767329 PM | cmd.exe | 3288 | 6608 |
| 5:46:00.4867887 PM | Conhost.exe | 2624 | 3288 |
| 5:46:00.5307903 PM | timeout.exe | 2400 | 2908 |
| 5:46:00.5436783 PM | timeout.exe | 3840 | 3288 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 5:46:00.4555365 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | `C:\Windows\System32\cmd.exe` | `"C:\Windows\System32\cmd.exe" /c timeout 2 & del /f /q "C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862f` |
| 5:46:00.4690430 PM | cmd.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |
| 5:46:00.4767263 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | `C:\Windows\System32\cmd.exe` | `"C:\Windows\System32\cmd.exe" /c timeout 2 & del /f /q "C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862f` |
| 5:46:00.4867810 PM | cmd.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |
| 5:46:00.5307842 PM | cmd.exe | `C:\Windows\system32\timeout.exe` | `timeout  2` |
| 5:46:00.5436715 PM | cmd.exe | `C:\Windows\system32\timeout.exe` | `timeout  2` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 5:46:00.4887285 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 6608 | 0 (success) |
| 5:46:02.1870303 PM | timeout.exe | 2400 | 0 (success) |
| 5:46:02.1942130 PM | cmd.exe | 2908 | 0 (success) |
| 5:46:02.1985042 PM | Conhost.exe | 2256 | 0 (success) |
| 5:46:02.2026850 PM | timeout.exe | 3840 | 0 (success) |
| 5:46:02.2094798 PM | cmd.exe | 3288 | 0 (success) |
| 5:46:02.2171451 PM | Conhost.exe | 2624 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

None

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

| Time | Process | PID | Connection | Why listed |
|---|---|---|---|---|
| 5:46:00.2983959 PM | svchost.exe | 1276 | `<host>.nam.int.local:50743 -> 18.166.93[.]101:670` | direct to public IP |
| 5:46:00.3023089 PM | netreport.exe | 6112 | `<host>:50744 -> <host>:1337` | within 60 s of launch |
| 5:46:18.2457284 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50745 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:18.2868928 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50746 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:18.3138320 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50747 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:19.0056062 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50748 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:19.8104384 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50749 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:24.1899736 PM | svchost.exe | 1788 | `<host>.nam.int.local:50750 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:24.6576707 PM | svchost.exe | 1788 | `<host>.nam.int.local:50751 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:24.7379873 PM | SystemSettings.exe | 5540 | `<host>.nam.int.local:50752 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:24.7391528 PM | SystemSettings.exe | 5540 | `<host>.nam.int.local:50753 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:24.8260003 PM | SearchApp.exe | 5172 | `<host>.nam.int.local:50754 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:25.1966132 PM | svchost.exe | 1788 | `<host>.nam.int.local:50755 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:25.6891386 PM | svchost.exe | 1788 | `<host>.nam.int.local:50756 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:26.1270717 PM | SystemSettings.exe | 5540 | `<host>.nam.int.local:50757 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:26.1280280 PM | SystemSettings.exe | 5540 | `<host>.nam.int.local:50758 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:26.1742274 PM | svchost.exe | 1788 | `<host>.nam.int.local:50759 -> 192.0.2.123:https` | within 60 s of launch |
| 5:46:26.7592223 PM | cmd.exe | 4768 | `<host>.nam.int.local:50760 -> 192.0.2.123:https` | within 60 s of launch |

## Files written (unique paths)

None

## Registry writes (unique keys/values)

- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\ProxyBypass` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\IntranetName` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\UNCAsIntranet` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\AutoDetect` Type: REG_DWORD, Length: 4, Data: 0
- RegSetValue: `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Notifications\Data\418A073AA3BC3475` Type: REG_BINARY, Length: 506, Data: 52 01 00 00 00 00 00 00 04 00 04 00 01 02 05 00

## Notable DLLs loaded

crypt32.dll, setupapi.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegOpenKey: 3,492
- RegQueryValue: 3,297
- RegQueryKey: 2,471
- RegCloseKey: 1,990
- CreateFile: 1,572
- CloseFile: 1,517
- CreateFileMapping: 786
- QueryStandardInformationFile: 657
- QueryDirectory: 580
- QueryBasicInformationFile: 422
- RegEnumValue: 280
- QuerySecurityFile: 246
- Load Image: 160
- QueryNameInformationFile: 148
- ReadFile: 113
