# Procmon summary: Run 2, sample 009, Bare metal (OptiPlex)

- Rows read: 339,375 (log 9:43:20.6220848 PM to 9:57:59.9778942 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 9:43:20.6220931 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | 6488 | 4588 |
| 9:43:21.7393348 PM | rollback.exe | 6152 | 6488 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 9:43:21.7393260 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | `C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe` | `"C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe"` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 9:43:24.7060173 PM | 95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe | 6488 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

| Time | Process | Operation | Connection | Result |
|---|---|---|---|---|
| 9:43:21.8022869 PM | rollback.exe | TCP Connect | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8049711 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8065841 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8065965 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066039 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066105 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066164 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066221 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066275 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066329 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8066382 PM | rollback.exe | TCP Send | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8400773 PM | rollback.exe | TCP TCPCopy | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |
| 9:43:21.8401107 PM | rollback.exe | TCP Receive | `<host>.nam.int.local:53882 -> 23.224.221[.]82:4096` | SUCCESS |

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

| Time | Process | PID | Connection | Why listed |
|---|---|---|---|---|
| 9:43:21.8180179 PM | netreport.exe | 7556 | `<host>:53883 -> <host>:1337` | within 60 s of launch |

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\ChromeSetup\rollback.exe`

## Registry writes (unique keys/values)

- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\ProxyBypass` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\IntranetName` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\UNCAsIntranet` Type: REG_DWORD, Length: 4, Data: 1
- RegSetValue: `HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\ZoneMap\AutoDetect` Type: REG_DWORD, Length: 4, Data: 0
- RegSetValue: `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Notifications\Data\418A073AA3BC3475` Type: REG_BINARY, Length: 490, Data: 66 01 00 00 00 00 00 00 04 00 04 00 01 02 05 00

## Notable DLLs loaded

dnsapi.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegQueryValue: 3,904
- RegQueryKey: 2,356
- RegOpenKey: 2,088
- ReadFile: 981
- RegCloseKey: 946
- CreateFile: 700
- CloseFile: 592
- RegSetInfoKey: 590
- CreateFileMapping: 537
- RegEnumValue: 235
- QueryStandardInformationFile: 232
- RegEnumKey: 215
- QuerySecurityFile: 208
- QueryInformationVolume: 177
- QueryAllInformationFile: 177
