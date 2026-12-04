# Procmon summary: Run 1, sample 007, Bare metal (OptiPlex)

- Rows read: 2,704,068 (log 9:05:13.5703650 PM to 9:20:00.0001123 PM); window: 15 min after first launch
- Sample processes followed: 3

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 9:05:13.5704140 PM | check.exe | 7896 | 820 |
| 9:05:13.5782407 PM | Conhost.exe | 8168 | 7896 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 9:05:13.5704082 PM | e500490fb15288bc3d7ce87eb571ac6a4f70cc27f90930c9dbc73e8706dbe2eb.exe | `C:\Users\<user>\AppData\Roaming\CloverGame Installer\check.exe` | `"C:\Users\<user>\AppData\Roaming\CloverGame Installer\check.exe"` |
| 9:05:13.5782328 PM | check.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 9:05:13.6935335 PM | check.exe | 7896 | 99 (0x00000063) |
| 9:05:13.6984700 PM | Conhost.exe | 8168 | 0 (success) |
| 9:05:16.1652686 PM | e500490fb15288bc3d7ce87eb571ac6a4f70cc27f90930c9dbc73e8706dbe2eb.exe | 820 | 0 (success) |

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
| 9:05:40.3369533 PM | svchost.exe | 2072 | `<host>.nam.int.local:56059 -> 192.0.2.123:http` | within 60 s of launch |
| 9:06:10.4770267 PM | svchost.exe | 2072 | `<host>.nam.int.local:56060 -> 192.0.2.123:http` | within 60 s of launch |

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\nswDB9B.tmp\ioSpecial.ini`

## Registry writes (unique keys/values)

- RegSetValue: `HKLM\System\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\conhost.exe` Type: REG_BINARY, Length: 24, Data: 68 CA 0F 13 1A 6C DD 01 00 00 00 00 00 00 00 00

## Notable DLLs loaded

crypt32.dll, dxgi.dll, setupapi.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegOpenKey: 329
- RegQueryValue: 290
- CreateFile: 213
- CloseFile: 201
- RegCloseKey: 150
- RegEnumValue: 140
- RegQueryKey: 115
- QueryStandardInformationFile: 105
- CreateFileMapping: 84
- ReadFile: 72
- LockFile: 66
- UnlockFileSingle: 66
- Load Image: 61
- QuerySecurityFile: 57
- QueryBasicInformationFile: 48
