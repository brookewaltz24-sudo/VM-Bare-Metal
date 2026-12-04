# Procmon summary: Run 6, sample 006 payload (M9OLUM4P.exe), VM

- Rows read: 6,359,310 (log 6:57:07.0334082 AM to 7:12:06.9691798 AM); window: 15 min after first launch
- Sample processes followed: 5

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 6:57:40.9014311 AM | M9OLUM4P.exe | 1628 | 6068 |
| 6:57:42.1874182 AM | notepad.exe | 1148 | 1628 |
| 6:57:44.3356477 AM | gup.exe | 8588 | 1148 |
| 6:59:04.9033887 AM | M9OLUM4P.exe | 1572 | 6068 |
| 6:59:05.5394362 AM | notepad.exe | 8348 | 1572 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 6:57:42.1873981 AM | M9OLUM4P.exe | `C:\Notepad++_3.2.3\notepad.exe` | `"C:\Notepad++_3.2.3\notepad.exe"` |
| 6:57:44.3356285 AM | notepad.exe | `C:\Notepad++_3.2.3\updater\gup.exe` | `"C:\Notepad++_3.2.3\updater\gup.exe" -v8.85 -px64` |
| 6:59:05.5394130 AM | M9OLUM4P.exe | `C:\Notepad++_3.2.3\notepad.exe` | `"C:\Notepad++_3.2.3\notepad.exe"` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 6:57:47.7309338 AM | gup.exe | 8588 | -1 (0xFFFFFFFF) |
| 6:59:04.1909198 AM | notepad.exe | 1148 | 0 (success) |
| 6:59:05.8647176 AM | M9OLUM4P.exe | 1572 | 0 (success) |
| 7:00:29.5490331 AM | notepad.exe | 8348 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

| Time | Process | Operation | Connection | Result |
|---|---|---|---|---|
| 6:57:42.9551008 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62559 -> 255.255.255.255:icslap` | SUCCESS |
| 6:57:47.6876517 AM | gup.exe | TCP Connect | `<host>:62561 -> <host>:62560` | SUCCESS |
| 6:57:47.6904535 AM | gup.exe | TCP Accept | `<host>:62560 -> <host>:62561` | SUCCESS |
| 6:57:47.6937451 AM | gup.exe | TCP Receive | `<host>:62560 -> <host>:62561` | SUCCESS |
| 6:57:47.6946877 AM | gup.exe | TCP Send | `<host>:62561 -> <host>:62560` | SUCCESS |
| 6:57:47.7262659 AM | gup.exe | TCP Receive | `<host>:62561 -> <host>:62560` | SUCCESS |
| 6:57:47.7264674 AM | gup.exe | TCP Disconnect | `<host>:62561 -> <host>:62560` | SUCCESS |
| 6:57:47.7267620 AM | gup.exe | TCP Send | `<host>:62560 -> <host>:62561` | SUCCESS |
| 6:57:47.7276237 AM | gup.exe | TCP Disconnect | `<host>:62560 -> <host>:62561` | SUCCESS |
| 6:58:12.9811651 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62562 -> 255.255.255.255:icslap` | SUCCESS |
| 6:58:55.0724849 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62563 -> 255.255.255.255:icslap` | SUCCESS |
| 6:59:25.1027796 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62564 -> 255.255.255.255:icslap` | SUCCESS |
| 7:00:07.2027270 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62565 -> 255.255.255.255:icslap` | SUCCESS |
| 7:00:49.2656070 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62566 -> 255.255.255.255:icslap` | SUCCESS |
| 7:01:31.3415633 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62567 -> 255.255.255.255:icslap` | SUCCESS |
| 7:02:01.3707883 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62568 -> 255.255.255.255:icslap` | SUCCESS |
| 7:02:43.4466580 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62569 -> 255.255.255.255:icslap` | SUCCESS |
| 7:03:25.5390113 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62570 -> 255.255.255.255:icslap` | SUCCESS |
| 7:03:55.5683885 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62571 -> 255.255.255.255:icslap` | SUCCESS |
| 7:04:37.6599337 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62572 -> 255.255.255.255:icslap` | SUCCESS |
| 7:05:07.6753497 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62573 -> 255.255.255.255:icslap` | SUCCESS |
| 7:05:37.7051096 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62574 -> 255.255.255.255:icslap` | SUCCESS |
| 7:06:07.7365230 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62575 -> 255.255.255.255:icslap` | SUCCESS |
| 7:06:37.7650938 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62576 -> 255.255.255.255:icslap` | SUCCESS |
| 7:07:07.7948349 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62577 -> 255.255.255.255:icslap` | SUCCESS |
| 7:07:49.9021292 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62578 -> 255.255.255.255:icslap` | SUCCESS |
| 7:08:32.0101466 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62579 -> 255.255.255.255:icslap` | SUCCESS |
| 7:09:02.0395590 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62580 -> 255.255.255.255:icslap` | SUCCESS |
| 7:09:44.1470943 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62581 -> 255.255.255.255:icslap` | SUCCESS |
| 7:10:26.2390506 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62582 -> 255.255.255.255:icslap` | SUCCESS |
| 7:10:56.2695931 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62583 -> 255.255.255.255:icslap` | SUCCESS |
| 7:11:26.2999948 AM | M9OLUM4P.exe | TCP Disconnect | `<host>:62584 -> 255.255.255.255:icslap` | SUCCESS |

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

None

## Files written (unique paths)

- WriteFile: `C:\Notepad++_3.2.3\notepad.exe`
- WriteFile: `C:\Users\<user>\AppData\Roaming\Notepad++\plugins\Config\converter.ini`
- WriteFile: `C:\Users\<user>\AppData\Roaming\Notepad++\config.xml`
- WriteFile: `C:\Users\<user>\AppData\Roaming\Notepad++\session.xml`
- WriteFile: `C:\Users\<user>\AppData\Roaming\Notepad++\backup\new 1@2026-10-28_065915.tmp`
- SetRenameInformationFile: `C:\Users\<user>\AppData\Roaming\Notepad++\backup\new 1@2026-10-28_065915`
- WriteFile: `C:\Users\<user>\AppData\Roaming\Notepad++\backup\new.c@2026-10-28_065915.tmp`

## Registry writes (unique keys/values)

- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\ProxyBypass` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\IntranetName` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\UNCAsIntranet` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\AutoDetect` Type: REG_DWORD, Length: 4, Data: 0
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run\M9OLUM4PM9OLUM4P` Type: REG_SZ, Length: 74, Data: C:\Notepad++_3.2.3\ress\M9OLUM4P.exe
- RegSetValue: `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Notifications\Data\418A073AA3BC3475` Type: REG_BINARY, Length: 604, Data: D6 03 00 00 00 00 00 00 04 00 04 00 01 02 11 00
- RegSetValue: `HKLM\System\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Notepad++_3.2.3\notepad.exe` Type: REG_BINARY, Length: 24, Data: 7C 32 B4 7E E4 66 DD 01 00 00 00 00 00 00 00 00

## Notable DLLs loaded

crypt32.dll, d3d10warp.dll, d3d11.dll, dbghelp.dll, dnsapi.dll, dxgi.dll, setupapi.dll, wininet.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegQueryKey: 7,054
- RegOpenKey: 6,681
- RegQueryValue: 5,058
- RegCloseKey: 2,958
- CreateFile: 1,694
- CloseFile: 1,316
- CreateFileMapping: 760
- ReadFile: 756
- RegSetInfoKey: 725
- QueryBasicInformationFile: 477
- QuerySecurityFile: 467
- RegEnumValue: 464
- Load Image: 394
- QueryStandardInformationFile: 248
- RegEnumKey: 245
