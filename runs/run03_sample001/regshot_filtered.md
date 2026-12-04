# Regshot comparison, filtered

| | VM | Bare metal |
|---|---|---|
| Regshot build | 1.9.0 x64 ANSI | 1.9.0 x64 Unicode |
| Shots taken | 2026/10/28 01:15:32 to 2026/10/28 01:37:49 | 2026/11/7 01:23:37 to 2026/11/7 02:12:04 |
| Total changes | 850 | 45,929 |
| Execution evidence: BAM | 44 | 40 |
| Persistence: Run / RunOnce | 0 | 0 |
| Persistence: services / drivers | 56 | 62 |
| Persistence: scheduled tasks | 124 | 47 |
| Persistence: Winlogon / IFEO / AppInit | 0 | 2 |
| Execution evidence: Compatibility Assistant | 5 | 5 |
| Execution evidence: UserAssist / MUICache | 65 | 723 |
| Security: Windows Defender | 0 | 14 |
| Security: Internet zones / proxy | 0 | 0 |
| Network: interfaces / DHCP | 0 | 0 |
| Error reporting | 248 | 56 |
| Input devices (DirectInput) | 0 | 0 |
| Noise | 444 | 951 |
| Other | 424 | 45,013 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## VM

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 AE 01 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 43 20 00 00 4E 14 78 9E  …`

### Execution evidence: BAM (44)

- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000040`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  50 72 3B E0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  80 11 59 EF 7C 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  39 BB 2C 90 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  45 65 CC 99 7A 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  93 33 81 A6 79 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  3D D0 8A D3 7C 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  0E 65 E7 A9 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  03 EC 36 66 7A 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  FA 49 42 7B 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  1D 88 9F 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  F5 97 57 C4 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  5F 39 4C EE 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  65 30 BF A6 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  0B 93 7E D6 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  C0 FA 0A 08 56 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  C4 21 D7 C1 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  AE F4 8C C6 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  72 D0 D3 EE 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  40 BE 9C C7 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  D2 81 41 C3 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003D`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000040`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  50 72 3B E0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  80 11 59 EF 7C 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  39 BB 2C 90 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  45 65 CC 99 7A 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  93 33 81 A6 79 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  3D D0 8A D3 7C 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  0E 65 E7 A9 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  03 EC 36 66 7A 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  FA 49 42 7B 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  1D 88 9F 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  F5 97 57 C4 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  5F 39 4C EE 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  65 30 BF A6 79 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  0B 93 7E D6 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  C0 FA 0A 08 56 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  C4 21 D7 C1 7C 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- … 4 more

### Persistence: services / drivers (56)

- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl0a32d596`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl0a32d596\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl0a32d596\Parameters\Wdf`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Type: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Start: 0x00000003`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\ErrorControl: 0x00000000`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\ImagePath: "\??\C:\ProgramData\Microsoft\Windows Defender\Definition Updates\{18A947FB-A29A-45C8-8D88-1A105B6153B3}\MpKslDrv.sys"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Version: "1.1.26080.64012"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\DeviceName: "MpKsl70a4ffdf"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\AllowedProcessName: "\Device\HarddiskVolume2\Program Files\Windows Defender\MsMpEng.exe"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMinorVersion: 0x0000000F`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Type: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Start: 0x00000003`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\ErrorControl: 0x00000000`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\ImagePath: "\??\C:\ProgramData\Microsoft\Windows Defender\Definition Updates\{18A947FB-A29A-45C8-8D88-1A105B6153B3}\MpKslDrv.sys"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Version: "1.1.26080.64012"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\DeviceName: "MpKsl70a4ffdf"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\AllowedProcessName: "\Device\HarddiskVolume2\Program Files\Windows Defender\MsMpEng.exe"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMinorVersion: 0x0000000F`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Start: 0x00000003`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\ErrorControl: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\ImagePath: "\??\C:\ProgramData\Microsoft\Windows Defender\Definition Updates\{39EBA3DD-E407-463A-A379-8ADF1E6083F1}\MpKslDrv.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Version: "1.1.26090.64001"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\DeviceName: "MpKsl0a32d596"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\AllowedProcessName: "\Device\HarddiskVolume2\Program Files\Windows Defender\MsMpEng.exe"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl0a32d596\Parameters\Wdf\WdfMinorVersion: 0x0000000F`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl0a32d596\Type: 0x00000001`
- … 16 more

### Persistence: scheduled tasks (124)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 C3 C1 B9 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 2E 82 FC 5F 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 8D 43 39 64 7B 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  76 32 CF 00 0E BC 51 5B 92 F0 D6 C5 06 09 7B C1 F3 A8 D8 88 E9 B1 3C 0D 3D 82 BB 52 27 55 7D DD`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  36 7F CC AA 27 D8 78 9A 9C 1E B2 93 E6 10 3A 7E 8E 42 F9 15 06 E5 FB 07 4A 40 CF 47 9E EB 34 91`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 DC CF 4F AF 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 30 56 23 D5 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 DE BF 4F AF 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 78 98 8E F7 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 53 9B 8D 57 79 66 DD 01 00 00 00 00 00 00 00 00 34 AC 32 6A 79 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 46 B7 1D 6D 7B 66 DD 01 00 00 00 00 00 00 00 00 C9 0D EB 87 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 39 E8 C0 5F 7B 66 DD 01 00 00 00 00 00 00 00 10 6D A7 22 60 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 6B 4A C3 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 A6 18 76 60 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 29 F4 D1 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C3 C1 B9 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 53 8F 6C 60 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 41 20 7C EC 2F 54 DD 01 00 00 00 00 00 00 00 00 D5 E4 80 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 10 3D 0A 5E 7B 66 DD 01 00 00 00 00 00 00 00 00 B8 12 41 5E 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 2E 82 FC 5F 7B 66 DD 01 00 00 00 00 03 40 00 80 93 30 2C 60 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 9C 67 06 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 18 8B 18 5E 7B 66 DD 01 00 00 00 00 00 00 00 00 B2 4A 7A 5E 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 08 E8 AA ED 2F 54 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 BC F5 2A 64 7B 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 6D A7 22 60 7B 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  AD 59 C0 9D 98 76 BA D5 9F EA 0B D9 18 1C 6B 7D E5 31 E2 D6 41 F8 99 61 BD 39 E7 1B 2C 95 42 D2`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  F0 47 1E 0A E7 C5 07 21 B1 5E BE 25 69 C8 25 CB 7E 4B 6C 41 90 36 A5 7B 73 67 CF 21 C6 85 EE 1C`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 00 BB 33 24 1F 67 DD 01 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 BB F6 8C 7D 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 80 B9 55 2E 1F 67 DD 01 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 94 E4 F9 43 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 DF 1C BA EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 25 F5 E7 5E 7B 66 DD 01 00 00 00 00 00 00 00 00 1E 1A 0E 5F 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 3D D9 26 5E 7B 66 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 18 E3 9F EC 2F 54 DD 01 00 00 00 00 00 00 00 00 CB A2 01 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 C5 65 28 5F 7B 66 DD 01 00 00 00 00 00 00 00 00 9E 4C A4 5F 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 18 EE E5 EB 2F 54 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 C0 74 3A 5A 7B 66 DD 01 00 00 00 00 00 00 00 00 37 87 4D 5A 7B 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D36FC3F-B740-4739-9A9D-C43793F201B8}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 05 2F DA 3A 51 66 DD 01 00 00 00 00 00 00 00 00 D3 97 56 9B 47 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D36FC3F-B740-4739-9A9D-C43793F201B8}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 05 2F DA 3A 51 66 DD 01 00 00 00 00 00 00 00 00 4E 42 F7 BE 7B 66 DD 01`
- … 84 more

### Execution evidence: Compatibility Assistant (5)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 AE 01 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 43 20 00 00 4E 14 78 9E  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (65)

- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\drivers\mslldp.sys,-200: "Microsoft Link-Layer Discovery Protocol"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\08s52n82o862ss7o8057s69n6214o087rn2q4sp44np9sp3rq1n279791545p625\08s52n82o862ss7o8057s69n6214o087rn2q4sp44np9sp3rq1n279791545p625.rkr:  00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34582: "Camera Roll"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-103: "Delivery Optimization Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-104: "Delivery Optimization files are files that were previously downloaded to your computer and can be deleted if currently unused by the Delivery Optimization service."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34595: "Pictures"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\SearchFolder.dll,-38271: "Update Indexer Status"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\utcutil.dll,-301: "Diagnostic data viewer database files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\utcutil.dll,-302: "Files used for the Diagnostic Data Viewer application."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1070: "Downloaded Program Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1071: "Downloaded Program Files are ActiveX controls and Java applets downloaded automatically from the Internet when you view certain pages. They are temporarily stored in the Downloaded Program Files folder on your hard disk."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1072: "&View Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\DATACLEN.DLL,-1010: "Setup Log Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\DATACLEN.DLL,-1011: "Files created by Windows"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-100: "System error memory dump files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-101: "Remove system error memory dump files."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-102: "System error minidump files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-103: "Remove system error minidump files."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\scavengeui.dll,-1002: "Windows Update Cleanup"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\scavengeui.dll,-1003: "Windows keeps copies of all installed updates from Windows Update, even after installing newer versions of updates. Windows Update cleanup deletes or compresses older versions of updates that are no longer needed and taking up space. (You might need to restart your computer.)"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%ProgramFiles%\Windows Defender\MpAsDesc.dll,-300: "Microsoft Defender Antivirus"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%ProgramFiles%\Windows Defender\MpAsDesc.dll,-380: "Non critical files used by Microsoft Defender Antivirus"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\wer.dll,-305: "Windows error reports and feedback diagnostics"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\wer.dll,-306: "Diagnostics files generated from Windows errors and user feedback."`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34582: "Camera Roll"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-103: "Delivery Optimization Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-104: "Delivery Optimization files are files that were previously downloaded to your computer and can be deleted if currently unused by the Delivery Optimization service."`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34595: "Pictures"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\SearchFolder.dll,-38271: "Update Indexer Status"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\utcutil.dll,-301: "Diagnostic data viewer database files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\utcutil.dll,-302: "Files used for the Diagnostic Data Viewer application."`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1070: "Downloaded Program Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1071: "Downloaded Program Files are ActiveX controls and Java applets downloaded automatically from the Internet when you view certain pages. They are temporarily stored in the Downloaded Program Files folder on your hard disk."`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\System32\occache.dll,-1072: "&View Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\DATACLEN.DLL,-1010: "Setup Log Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\DATACLEN.DLL,-1011: "Files created by Windows"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-100: "System error memory dump files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-101: "Remove system error memory dump files."`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-102: "System error minidump files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\werfault.exe,-103: "Remove system error minidump files."`
- … 25 more

### Error reporting (248)

- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10156`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10212`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10656`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10696`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10932`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11044`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11052`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11728`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11824`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11916`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\12116`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1236`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1636`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1920`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2408`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2524`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2784`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2932`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3400`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3852`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4280`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4360`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4404`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4580`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4824`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5420`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5444`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\572`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5784`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6564`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\68`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7100`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7184`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7412`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7420`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7552`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7736`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7904`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8132`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8140`
- … 208 more

## Bare metal

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 AE 01 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 43 20 00 00 50 BB 64 ED  …`

### Execution evidence: BAM (40)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  E0 83 3B 50 5C 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  89 6C 06 5E 5D 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  66 3B F5 D4 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\notepad.exe:  79 C6 E8 CA 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  43 2C 69 53 58 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  96 24 DF DA 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  E0 83 3B 50 5C 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  89 6C 06 5E 5D 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  66 3B F5 D4 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\notepad.exe:  79 C6 E8 CA 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  43 2C 69 53 58 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  96 24 DF DA 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  E0 6C 26 74 54 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  A4 46 E1 02 57 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  6E B9 72 9B 54 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  3F A1 27 D4 59 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\OpenWith.exe:  20 DA 3F B7 08 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\OpenWith.exe:  33 7C 02 F6 57 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  DD 30 1B B8 08 56 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  45 A6 CA D3 59 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  46 74 33 E6 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  9D 56 64 7C 56 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  32 30 5F 8D 59 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003D`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  E0 6C 26 74 54 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  A4 46 E1 02 57 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  6E B9 72 9B 54 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  3F A1 27 D4 59 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\OpenWith.exe:  20 DA 3F B7 08 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\OpenWith.exe:  33 7C 02 F6 57 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  DD 30 1B B8 08 56 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  45 A6 CA D3 59 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  46 74 33 E6 5B 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  9D 56 64 7C 56 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  32 30 5F 8D 59 6E DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (62)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{D93DFEA9-A3A6-4AB4-869C-996C6D31B8FA}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{86AC0F67-789D-4A38-B09F-19735D523DB7}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI53362\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{D93DFEA9-A3A6-4AB4-869C-996C6D31B8FA}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{86AC0F67-789D-4A38-B09F-19735D523DB7}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI53362\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000002`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000003`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000D0`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000D8`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x0000000C`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x0000000D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: ""`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: "10.151.4.2"`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AEE79F6`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AEE8073`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF07436`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF07AB3`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF1EFE6`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF1F663`
- … 22 more

### Persistence: scheduled tasks (47)

- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Schema: 0x00010006`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 D3 3D 8B E4 55 6E DD 01 00 00 00 00 2B 04 07 80 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 69 C2 D8 7D 5A 6E DD 01 00 00 00 00 2B 04 07 80 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 40 EF 8A E4 55 6E DD 01 00 00 00 00 2B 04 07 80 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 69 C2 D8 7D 5A 6E DD 01 00 00 00 00 2B 04 07 80 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 8F E4 69 E1 55 6E DD 01 00 00 00 00 00 00 00 00 48 62 AB 4D 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 1E 2D 40 7D 5A 6E DD 01 00 00 00 00 E0 10 07 80 48 62 AB 4D 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 E3 F8 5D E1 55 6E DD 01 00 00 00 00 2B 04 07 80 AF 42 3B C4 E3 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 13 60 D6 7D 5A 6E DD 01 00 00 00 00 02 00 00 00 12 AE E4 7D 5A 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 EA 56 7A FF FE 55 DD 01 00 00 00 00 00 00 00 00 F2 1B 7F FF FE 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 C7 CA 3D 7D 5A 6E DD 01 00 00 00 00 00 00 00 00 74 52 66 7D 5A 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 D2 15 F3 94 56 6E DD 01 00 00 00 00 E7 2E 07 80 78 39 38 95 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 D4 CE 06 CD 59 6E DD 01 00 00 00 00 8F 2F 07 80 28 05 5F CD 59 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 40 EF 8A E4 55 6E DD 01 00 00 00 00 2B 04 07 80 E4 56 CA 4D E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 69 C2 D8 7D 5A 6E DD 01 00 00 00 00 2B 04 07 80 E4 56 CA 4D E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 8C BD 62 E1 55 6E DD 01 00 00 00 00 00 00 00 00 38 82 67 E1 55 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 1E 2D 40 7D 5A 6E DD 01 00 00 00 00 00 00 00 00 CA 18 4C 7D 5A 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 E8 46 6C E1 55 6E DD 01 00 00 00 00 00 00 00 00 30 7F 24 F6 55 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 1E 2D 40 7D 5A 6E DD 01 00 00 00 00 E0 10 07 80 30 7F 24 F6 55 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6F063424-E8AD-40FA-92B9-CD047EC2A92A}\DynamicInfo:  03 00 00 00 5B A5 05 3E CB 4B DD 01 D3 3D 8B E4 55 6E DD 01 00 00 00 00 2B 04 07 80 B0 44 C2 7E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6F063424-E8AD-40FA-92B9-CD047EC2A92A}\DynamicInfo:  03 00 00 00 5B A5 05 3E CB 4B DD 01 69 C2 D8 7D 5A 6E DD 01 00 00 00 00 2B 04 07 80 B0 44 C2 7E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{73469C3A-0B60-4A11-AD8A-FC67A901B741}\DynamicInfo:  03 00 00 00 B5 87 82 3C 82 50 DD 01 38 82 67 E1 55 6E DD 01 00 00 00 00 2B 04 07 80 84 C0 23 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{73469C3A-0B60-4A11-AD8A-FC67A901B741}\DynamicInfo:  03 00 00 00 B5 87 82 3C 82 50 DD 01 69 C2 D8 7D 5A 6E DD 01 00 00 00 00 2B 04 07 80 84 C0 23 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 3E 91 C8 E0 55 6E DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 1E 2D 40 7D 5A 6E DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Hash:  B3 B0 4A 3C 7B 55 C9 1C 34 67 87 05 21 05 2D 31 3A 21 E2 BC D8 DE B1 DD 4A 8C B2 46 9D 7C 3F 16`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Hash:  DE 8C 4D 17 CE C7 2A A8 95 E1 09 89 2A FB 87 5F 11 51 A2 92 85 10 E4 4D 69 5E FB 2A D4 71 0C 90`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Triggers:  17 00 00 00 00 00 00 00 00 B2 61 1A A0 B2 61 1A 00 00 00 00 00 00 00 00 00 4C 63 37 80 8D B7 1C FF FF FF FF FF FF FF FF C8 21 42 42 48 48 48 48 5E AC 7D 01 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Triggers:  17 00 00 00 00 00 00 00 00 DA 67 AB 90 00 00 00 00 00 00 00 00 00 00 00 00 07 09 00 00 00 01 00 FF FF FF FF FF FF FF FF C8 21 42 42 48 48 48 48 A5 BD C7 9C 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\DynamicInfo:  03 00 00 00 AB AE 89 3C 82 50 DD 01 43 9F 17 DD 54 6E DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\DynamicInfo:  03 00 00 00 AB AE 89 3C 82 50 DD 01 43 9F 17 DD 54 6E DD 01 00 00 00 00 00 00 00 00 8B 29 FC AF 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 D2 FA 25 8B 56 6E DD 01 00 00 00 00 00 00 00 00 C9 A7 74 8B 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 1E 2D 40 7D 5A 6E DD 01 00 00 00 00 00 00 00 00 BE D6 CC 7D 5A 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{80AC8EAA-E863-46B8-9886-1548A94128BC}\DynamicInfo:  03 00 00 00 AB AE 89 3C 82 50 DD 01 D2 4F 28 DD 54 6E DD 01 00 00 00 00 54 01 04 80 D2 76 2F DD 54 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{80AC8EAA-E863-46B8-9886-1548A94128BC}\DynamicInfo:  03 00 00 00 AB AE 89 3C 82 50 DD 01 06 9C 8D 3F 5D 6E DD 01 00 00 00 00 54 01 04 80 57 FE 8F 3F 5D 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 43 9F 17 DD 54 6E DD 01 00 00 00 00 00 00 00 00 BB B5 36 F8 54 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 FC 79 29 3F 5D 6E DD 01 00 00 00 00 00 00 00 00 19 A1 30 3F 5D 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8FF5DE67-C947-4488-997B-4184221E7D50}\Hash:  D1 69 E5 E3 B6 1C C0 04 05 EB 75 67 2B 52 E0 07 7B DA 84 AA 23 FE 06 84 CF DF 2C 8D A2 EB 42 F1`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8FF5DE67-C947-4488-997B-4184221E7D50}\Hash:  3C BE F6 AE FE 7C CC 34 90 91 2F B9 16 6E B2 44 52 28 6E 12 28 48 50 62 6B B7 93 9D 1A B2 F8 86`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8FF5DE67-C947-4488-997B-4184221E7D50}\Triggers:  17 00 00 00 00 00 00 00 00 DA BB B7 8E 00 00 00 00 00 00 00 00 00 00 00 00 DA BB B7 8E 00 00 00 FF FF FF FF FF FF FF FF 48 20 42 42 48 48 48 48 7F 19 7D AC 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- … 7 more

### Persistence: Winlogon / IFEO / AppInit (2)

- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 07 00 09 00 88 0C 00 00 D2 0C 00 00 D2 0C 00 00 D2 00 00 00 01 00 0A 00 33 F3 3F 03 7F D9 00 00 C7 3E 00 00 33 07 00 00 EB 06 00 00 66 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 42 15 00 00 4C 01 00 00 12 00 00 00 89 34 2F C1 1D 56 DD 01 88 0C 00 00 00 00 00 00 01 00 00 00 88 0C 00 00 65 4A 00 00 AC 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 08 00 0A 00 11 0E 00 00 5F 0E 00 00 5F 0E 00 00 D2 00 00 00 01 00 0B 00 33 F3 3F 03 07 DE 00 00 4F 43 00 00 EA 07 00 00 5A 07 00 00 B3 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 F3 16 00 00 6C 01 00 00 14 00 00 00 4C 42 25 25 57 6E DD 01 11 0E 00 00 00 00 00 00 01 00 00 00 11 0E 00 00 65 4A 00 00 00 00  …`

### Execution evidence: Compatibility Assistant (5)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\svchelper.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 40 9D 1B 00 F3 3A 1C 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 20 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport\netreport.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625\08f52a82b862ff7b8057f69a6214b087ea2d4fc44ac9fc3ed1a279791545c625.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 AE 01 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 43 20 00 00 50 BB 64 ED  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\sysreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 28 F7 40 00 08 48 41 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (723)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\fipurycre.rkr.rkr:  00 00 00 00 02 00 00 00 03 00 00 00 FB AB 01 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 30 6E B2 37 5C 6E DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\NccQngn\Ybpny\Grzc\flfercbeg.rkr64.rkr:  00 00 00 00 00 00 00 00 03 00 00 00 06 12 02 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\argercbeg\argercbeg.rkr:  00 00 00 00 00 00 00 00 03 00 00 00 63 2E 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\08s52n82o862ss7o8057s69n6214o087rn2q4sp44np9sp3rq1n279791545p625\08s52n82o862ss7o8057s69n6214o087rn2q4sp44np9sp3rq1n279791545p625.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\flfercbeg.rkr.rkr:  00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF F0 C5 1B 7A 5C 6E DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@C:\Windows\system32\cabview.dll,-20: "Cabinet File"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%windir%\system32\bisrv.dll,-101: "Windows infrastructure service that controls which background tasks can run on the system."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\browser.dll,-101: "Maintains an updated list of computers on the network and supplies this list to computers designated as browsers. If this service is stopped, this list will not be updated or maintained. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\BTAGService.dll,-102: "Service supporting the audio gateway role of the Bluetooth Handsfree Profile."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\BthAvctpSvc.dll,-102: "This is Audio Video Control Transport Protocol service"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-101: "Identifies an application and enforces software restriction policies."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-100: "AppID Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\bthserv.dll,-102: "The Bluetooth service supports discovery and association of remote Bluetooth devices.  Stopping or disabling this service may cause already installed Bluetooth devices to fail to operate properly and prevent new devices from being discovered or associated."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-103: "Identifies files created by authorized installers."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-102: "Smartlocker Filter Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\CapabilityAccessManager.dll,-2: "Provides facilities for managing UWP apps access to app capabilities as well as checking an app's access to specific app capabilities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\CaptureService.dll,-101: "Enables optional screen capture functionality for applications that call the Windows.Graphics.Capture API."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\mprmsg.dll,-32000: "RAS Asynchronous Media Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\cbdhsvc.dll,-101: "This user service is used for Clipboard scenarios"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\cdpsvc.dll,-101: "This service is used for Connected Devices Platform scenarios"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\cdpusersvc.dll,-101: "This user service is used for Connected Devices Platform scenarios"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\drivers\bam.sys,-101: "Controls activity of background applications"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\certprop.dll,-12: "Copies user certificates and root certificates from smart cards into the current user's certificate store, detects when a smart card is inserted into a smart card reader, and, if needed, installs the smart card Plug and Play minidriver."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\ClipSVC.dll,-104: "Provides infrastructure support for the Microsoft Store. This service is started on demand and if disabled applications bought using Windows Store will not behave correctly."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@comres.dll,-948: "Manages the configuration and tracking of Component Object Model (COM)+-based components. If the service is stopped, most COM+-based components will not function properly. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\ConsentUxClient.dll,-101: "Allows ConnectUX and PC Settings to Connect and Pair with WiFi displays and Bluetooth devices."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\coremessaging.dll,-2: "Manages communication between system components."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\drivers\bindflt.sys,-101: "Binds filesystem namespaces to different locations and hides this remapping from the user"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\CredentialEnrollmentManager.exe,-101: "Credential Enrollment Manager"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\wkssvc.dll,-2000: "NT Lan Manager Datagram Receiver Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\cryptsvc.dll,-1002: "Provides three management services: Catalog Database Service, which confirms the signatures of Windows files and allows new programs to be installed; Protected Root Service, which adds and removes Trusted Root Certification Authority certificates from this computer; and Automatic Root Certificate Up …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@combase.dll,-5013: "The DCOMLAUNCH service launches COM and DCOM servers in response to object activation requests. If this service is stopped or disabled, programs using COM or DCOM will not function properly. It is strongly recommended that you have the DCOMLAUNCH service running."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\dcsvc.dll,-101: "Declared Configuration(DC) service"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\defragsvc.dll,-102: "Helps the computer run more efficiently by optimizing files on storage drives."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\deviceaccess.dll,-108: "Enables apps to pair devices"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\das.dll,-101: "Enables pairing between the system and wired or wireless devices."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\umpnpmgr.dll,-101: "Enables a computer to recognize and adapt to hardware changes with little or no user input. Stopping or disabling this service will result in system instability."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\Windows.Devices.Picker.dll,-1007: "This user service is used for managing the Miracast, DLNA, and DIAL UI"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\DevicesFlowBroker.dll,-104: "Allows ConnectUX and PC Settings to Connect and Pair with WiFi displays and Bluetooth devices."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\DevQueryBroker.dll,-101: "Enables apps to discover devices with a backgroud task"`
- … 683 more

### Security: Windows Defender (14)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\ScansSinceLastRecap: 0x00000000`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\ScansSinceLastRecap: 0x00000001`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastScanRun:  95 4E 1E 31 E2 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastScanRun:  FC 69 7B A4 58 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanID: "{2E57386E-6E6A-4E6F-BD4A-0430247935B9}"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanID: "{E1815B19-E43B-4C8E-8805-B1F427253925}"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanResourceCount:  A8 80 05 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanResourceCount:  7F 03 04 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  55 97 4F 86 E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  7A 84 68 A4 58 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  D4 91 36 D9 55 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  FB B7 89 A4 58 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  A9 70 C6 6C 56 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  48 5D 88 0D 5A 6E DD 01`

### Error reporting (56)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1208`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2164`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2416`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\32`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4476`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5088`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5116`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5540`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6104`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6540`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6828`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7200`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7220`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\916`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1208\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1208\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1208\CreationTime:  61 89 7A 3F 5D 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2164\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2164\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2164\CreationTime:  30 31 07 C7 58 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2416\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2416\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2416\CreationTime:  45 A6 CA D3 59 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\32\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\32\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\32\CreationTime:  9C 5C 73 A5 58 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4476\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4476\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4476\CreationTime:  C8 86 D4 A3 58 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5088\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5088\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5088\CreationTime:  0B 0C D4 81 59 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5116\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5116\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5116\CreationTime:  33 AD B6 D4 59 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5540\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5540\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5540\CreationTime:  E3 3E 25 D4 59 6E DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6104\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6104\Reason: 0x00000004`
- … 16 more
