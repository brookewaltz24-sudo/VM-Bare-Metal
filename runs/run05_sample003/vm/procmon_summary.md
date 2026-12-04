# Procmon summary: Run 5, sample 003, VM

- Rows read: 18,216,262 (log 5:35:06.4728582 PM to 5:50:06.3441861 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 5:35:06.4728791 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 7108 | 6068 |
| 5:35:15.6860009 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 3876 | 6068 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 5:35:06.8497623 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 7108 | 0 (success) |
| 5:35:16.2064745 PM | 3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe | 3876 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

- 5:35:06.8388887 PM: new detection record `C:\ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory\12\43C22690-F054-441F-A65D-F572A5E089F2`
- 5:35:16.1977648 PM: new detection record `C:\ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory\08\D471379A-84FA-44C8-9EA7-6B0E32FAB72B`

Rewrites of existing detection records: 5 (first at 5:35:06.8390362 PM).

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

amsi.dll, crypt32.dll

## Operation counts (sample process tree)

- RegOpenKey: 551
- CreateFile: 408
- RegQueryKey: 386
- RegQueryValue: 360
- CloseFile: 326
- RegCloseKey: 319
- QuerySecurityFile: 173
- CreateFileMapping: 150
- RegEnumKey: 118
- QueryBasicInformationFile: 111
- Load Image: 93
- RegEnumValue: 70
- ReadFile: 36
- QueryStandardInformationFile: 34
- QueryDirectory: 28
