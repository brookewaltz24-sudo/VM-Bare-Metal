# Procmon summary: Run 8, sample 004, Bare metal (OptiPlex)

- Rows read: 2,158,607 (log 12:39:34.8856443 PM to 12:54:33.9170248 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 12:39:34.8856511 PM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 6260 | 4816 |
| 12:39:47.8851381 PM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 6352 | 4816 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 12:39:34.9614594 PM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 6260 | 0 (success) |
| 12:39:47.9322557 PM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 6352 | 0 (success) |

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
| 12:39:35.9334839 PM | svchost.exe | 3644 | `<host>.nam.int.local:51011 -> 192.0.2.123:http` | within 60 s of launch |
| 12:39:48.9947581 PM | svchost.exe | 3644 | `<host>.nam.int.local:51012 -> 192.0.2.123:http` | within 60 s of launch |
| 12:39:49.0236366 PM | svchost.exe | 3644 | `<host>.nam.int.local:51013 -> 192.0.2.123:http` | within 60 s of launch |

## Files written (unique paths)

None

## Registry writes (unique keys/values)

None

## Notable DLLs loaded

None

## Operation counts (sample process tree)

- RegOpenKey: 188
- RegQueryValue: 85
- QuerySecurityFile: 73
- CreateFile: 61
- RegCloseKey: 59
- CloseFile: 54
- RegSetInfoKey: 45
- Load Image: 44
- RegQueryKey: 36
- QueryNameInformationFile: 28
- QueryBasicInformationFile: 12
- CreateFileMapping: 12
- QueryStandardInformationFile: 8
- Thread Create: 6
- Thread Exit: 6
