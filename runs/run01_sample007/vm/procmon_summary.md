# Procmon summary: Run 1, sample 007, VM

- Rows read: 3,990,763 (log 4:54:01.7530332 PM to 5:09:01.7531607 PM); window: 15 min after first launch
- Sample processes followed: 3

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 4:54:01.7531300 PM | e500490fb15288bc3d7ce87eb571ac6a4f70cc27f90930c9dbc73e8706dbe2eb.exe | 3136 | 6068 |
| 4:54:15.7148475 PM | check.exe | 2860 | 3136 |
| 4:54:15.7442052 PM | Conhost.exe | 2780 | 2860 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 4:54:15.7148355 PM | e500490fb15288bc3d7ce87eb571ac6a4f70cc27f90930c9dbc73e8706dbe2eb.exe | `C:\Users\<user>\AppData\Roaming\CloverGame Installer\check.exe` | `"C:\Users\<user>\AppData\Roaming\CloverGame Installer\check.exe"` |
| 4:54:15.7441891 PM | check.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 4:54:16.3514743 PM | check.exe | 2860 | 99 (0x00000063) |
| 4:54:16.3632470 PM | Conhost.exe | 2780 | 0 (success) |
| 4:54:20.3302127 PM | e500490fb15288bc3d7ce87eb571ac6a4f70cc27f90930c9dbc73e8706dbe2eb.exe | 3136 | 0 (success) |

## Crashes (WerFault started for a sample process)

None

## Windows Defender detections in this window

A new detection creates a new record file under `DetectionHistory\NN\<GUID>`. Rewrites of records that already existed (older detections) are counted separately.

No new detection record.

Rewrites of existing detection records: 1 (first at 4:54:45.7523152 PM).

## Network events

None

## Connections by other processes (possible injected code)

TCP connects by processes outside the sample's tree that went straight to a public IP, or happened within 60 s of launch. Injected code runs inside another process, so it shows up here.

None

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\nsl4E0A.tmp\ioSpecial.ini`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\nsl4E0A.tmp\modern-wizard.bmp`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\nsl4E0A.tmp\InstallOptions.dll`
- WriteFile: `C:\Users\<user>\AppData\Roaming\CloverGame Installer\check.exe`

## Registry writes (unique keys/values)

None

## Notable DLLs loaded

crypt32.dll, dxgi.dll, setupapi.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- RegOpenKey: 1,152
- RegQueryKey: 1,141
- ReadFile: 946
- RegQueryValue: 821
- CreateFile: 515
- CloseFile: 441
- RegCloseKey: 434
- RegEnumValue: 280
- QueryStandardInformationFile: 210
- RegSetInfoKey: 204
- CreateFileMapping: 162
- QuerySecurityFile: 156
- LockFile: 136
- UnlockFileSingle: 136
- Load Image: 117
