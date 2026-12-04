# Procmon summary: Run 7, sample 005, Bare metal (OptiPlex)

- Rows read: 343,217 (log 12:53:34.3890652 PM to 1:08:34.9452105 PM); window: 15 min after first launch
- Sample processes followed: 1

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 12:53:34.3890726 PM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 5456 | 4652 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 12:53:34.4726291 PM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 5456 | 0 (success) |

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
| 12:53:34.4996610 PM | Explorer.EXE | 4652 | `<host>.nam.int.local:54951 -> 192.0.2.123:https` | within 60 s of launch |
| 12:53:34.6505118 PM | Explorer.EXE | 4652 | `<host>.nam.int.local:54952 -> 192.0.2.123:https` | within 60 s of launch |
| 12:53:35.3186022 PM | Explorer.EXE | 4652 | `<host>.nam.int.local:54953 -> 192.0.2.123:https` | within 60 s of launch |

## Files written (unique paths)

None

## Registry writes (unique keys/values)

None

## Notable DLLs loaded

None

## Operation counts (sample process tree)

- RegOpenKey: 64
- CreateFile: 38
- QuerySecurityFile: 33
- RegQueryValue: 30
- CloseFile: 29
- RegCloseKey: 24
- Load Image: 16
- CreateFileMapping: 10
- QueryBasicInformationFile: 9
- QueryNameInformationFile: 7
- QueryStandardInformationFile: 4
- Thread Create: 3
- Thread Exit: 3
- Process Start: 1
- RegQueryKey: 1
