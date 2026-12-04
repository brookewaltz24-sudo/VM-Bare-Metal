# Procmon summary: Run 2, sample 009, VM

- Rows read: 6,979,884 (log 5:35:22.0000262 PM to 5:50:21.9999777 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 5:35:22.0000401 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | 1176 | 6068 |
| 5:35:23.4518108 PM | rollback.exe | 10528 | 1176 |
| 5:35:45.0436521 PM | WerFault.exe | 9724 | 10528 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 5:35:23.4517980 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | `C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe` | `"C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe"` |
| 5:35:45.0436400 PM | rollback.exe | `C:\Windows\system32\WerFault.exe` | `C:\Windows\system32\WerFault.exe -u -p 10528 -s 532` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 5:35:25.7152909 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | 1176 | 0 (success) |
| 5:36:00.2371039 PM | rollback.exe | 10528 | 0xC0000005 (access violation / crash) |

## Crashes (WerFault started for a sample process)

- 5:35:44.8172594 PM: `C:\Windows\system32\WerFault.exe -pss -s 504 -p 10528 -ip 10528`
- 5:35:45.0436521 PM: `C:\Windows\system32\WerFault.exe -u -p 10528 -s 532`

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

| Time | Process | Operation | Connection | Result |
|---|---|---|---|---|
| 5:35:24.5730226 PM | rollback.exe | TCP Reconnect | `<host>:57242 -> 23.224.221[.]82:4096` | SUCCESS |
| 5:35:26.5732029 PM | rollback.exe | TCP Reconnect | `<host>:57242 -> 23.224.221[.]82:4096` | SUCCESS |
| 5:35:30.5728578 PM | rollback.exe | TCP Reconnect | `<host>:57242 -> 23.224.221[.]82:4096` | SUCCESS |
| 5:35:38.5887090 PM | rollback.exe | TCP Reconnect | `<host>:57242 -> 23.224.221[.]82:4096` | SUCCESS |
| 5:35:44.6036201 PM | rollback.exe | TCP Disconnect | `<host>:57242 -> 23.224.221[.]82:4096` | SUCCESS |

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

None

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe`

## Registry writes (unique keys/values)

- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\ProxyBypass` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\IntranetName` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\UNCAsIntranet` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\AutoDetect` Type: REG_DWORD, Length: 4, Data: 0
- RegSetValue: `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Notifications\Data\418A073AA3BC3475` Type: REG_BINARY, Length: 598, Data: BB 03 00 00 00 00 00 00 04 00 04 00 01 02 11 00

## Notable DLLs loaded

dnsapi.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegQueryValue: 3,769
- RegQueryKey: 2,311
- RegOpenKey: 1,950
- RegCloseKey: 875
- CreateFile: 541
- RegSetInfoKey: 516
- CloseFile: 430
- RegEnumValue: 238
- RegEnumKey: 215
- QuerySecurityFile: 210
- CreateFileMapping: 205
- ReadFile: 174
- QueryBasicInformationFile: 135
- Load Image: 117
- QueryEAFile: 81
