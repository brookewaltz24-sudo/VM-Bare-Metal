# Procmon summary: Run 5, sample 003, Bare metal (OptiPlex)

- Rows read: 3,739,059 (log 12:34:59.5558989 PM to 12:49:59.5560526 PM); window: 15 min after first launch
- Sample processes followed: 1

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 12:34:59.5559053 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 6988 | 4692 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 12:35:01.0161328 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 6988 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

| Time | Process | Operation | Connection | Result |
|---|---|---|---|---|
| 12:35:00.6220032 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Connect | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.6270382 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Send | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.6522788 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP TCPCopy | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.6522949 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Receive | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9261996 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Send | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9279501 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Send | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9500776 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP TCPCopy | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9501097 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Receive | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9986906 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP TCPCopy | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:00.9987218 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Receive | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |
| 12:35:01.0137185 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | TCP Disconnect | `<host>.nam.int.local:64858 -> 45.137.70[.]55:5888` | SUCCESS |

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

| Time | Process | PID | Connection | Why listed |
|---|---|---|---|---|
| 12:35:00.6280032 PM | netreport.exe.exe | 4132 | `<host>:64859 -> <host>:1337` | within 60 s of launch |
| 12:35:16.8705552 PM | svchost.exe | 3620 | `<host>.nam.int.local:64860 -> 192.0.2.123:http` | within 60 s of launch |
| 12:35:16.8928298 PM | svchost.exe | 3620 | `<host>.nam.int.local:64861 -> 192.0.2.123:http` | within 60 s of launch |

## Files written (unique paths)

None

## Registry writes (unique keys/values)

None

## Notable DLLs loaded

amsi.dll, crypt32.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegQueryValue: 462
- RegOpenKey: 408
- RegQueryKey: 307
- ReadFile: 260
- CreateFile: 253
- RegCloseKey: 235
- CloseFile: 206
- QuerySecurityFile: 101
- CreateFileMapping: 82
- QueryBasicInformationFile: 67
- RegEnumKey: 59
- Load Image: 54
- QueryNameInformationFile: 37
- RegEnumValue: 35
- QueryNetworkOpenInformationFile: 23
