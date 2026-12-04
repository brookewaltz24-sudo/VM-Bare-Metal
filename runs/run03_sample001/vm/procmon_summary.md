# Procmon summary: Run 3, sample 001, VM

- Rows read: 6,176,281 (log 6:20:07.5623357 PM to 6:35:07.6366197 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 6:20:07.5623680 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 8004 | 6068 |
| 6:20:08.0602355 PM | WerFault.exe | 8120 | 8004 |
| 6:20:29.0607126 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 4768 | 6068 |
| 6:20:29.5632978 PM | WerFault.exe | 11744 | 4768 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 6:20:08.0602125 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | `C:\Windows\system32\WerFault.exe` | `C:\Windows\system32\WerFault.exe -u -p 8004 -s 356` |
| 6:20:29.5632757 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | `C:\Windows\system32\WerFault.exe` | `C:\Windows\system32\WerFault.exe -u -p 4768 -s 308` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 6:20:22.7321443 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 8004 | 0xC0000005 (access violation / crash) |
| 6:20:31.8972591 PM | 08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe | 4768 | 0xC0000005 (access violation / crash) |

## Crashes (WerFault started for a sample process)

- 6:20:07.8332310 PM: `C:\Windows\system32\WerFault.exe -pss -s 444 -p 8004 -ip 8004`
- 6:20:08.0602355 PM: `C:\Windows\system32\WerFault.exe -u -p 8004 -s 356`
- 6:20:29.3876253 PM: `C:\Windows\system32\WerFault.exe -pss -s 560 -p 4768 -ip 4768`
- 6:20:29.5632978 PM: `C:\Windows\system32\WerFault.exe -u -p 4768 -s 308`

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

## Network events

None

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

None

## Files written (unique paths)

None

## Registry writes (unique keys/values)

None

## Notable DLLs loaded

crypt32.dll, setupapi.dll, wintrust.dll

## Operation counts (sample process tree)

- RegOpenKey: 137
- QuerySecurityFile: 93
- CreateFile: 79
- CloseFile: 70
- RegCloseKey: 55
- RegQueryValue: 50
- Load Image: 46
- CreateFileMapping: 20
- QueryBasicInformationFile: 16
- QueryNameInformationFile: 10
- QueryStandardInformationFile: 8
- RegQueryKey: 8
- Thread Create: 7
- Thread Exit: 7
- Process Start: 2
