# Procmon summary: Run 7, sample 005, VM

- Rows read: 6,322,774 (log 7:32:20.0953912 AM to 7:47:19.9868883 AM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 7:32:20.0954241 AM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 2044 | 6068 |
| 7:32:37.4472678 AM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 10452 | 6068 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 7:32:20.2288553 AM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 2044 | 0 (success) |
| 7:32:37.7418574 AM | 22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe | 10452 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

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

None

## Operation counts (sample process tree)

- RegOpenKey: 125
- CreateFile: 74
- QuerySecurityFile: 65
- CloseFile: 56
- RegCloseKey: 47
- RegQueryValue: 46
- Load Image: 32
- CreateFileMapping: 20
- QueryBasicInformationFile: 16
- QueryStandardInformationFile: 8
- Thread Create: 7
- Thread Exit: 7
- Process Start: 2
- QueryNameInformationFile: 2
- RegQueryKey: 2
