# Procmon summary: Run 8, sample 004, VM

- Rows read: 10,289,154 (log 11:02:47.5881093 AM to 11:17:46.9999928 AM); window: 15 min after first launch
- Sample processes followed: 1

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 11:02:47.5881631 AM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 8456 | 6068 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 11:02:47.7121544 AM | 336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe | 8456 | 0 (success) |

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

- RegOpenKey: 95
- QuerySecurityFile: 39
- CreateFile: 33
- RegQueryValue: 31
- RegCloseKey: 30
- CloseFile: 29
- Load Image: 23
- RegSetInfoKey: 23
- RegQueryKey: 18
- QueryBasicInformationFile: 7
- CreateFileMapping: 6
- Thread Create: 4
- QueryStandardInformationFile: 4
- Thread Exit: 4
- QueryNameInformationFile: 2
