# Regshot comparison, filtered

| | VM | Bare metal |
|---|---|---|
| Regshot build | 1.9.0 x64 ANSI | 1.9.0 x64 Unicode |
| Shots taken | 2026/10/28 13:15:33 to 2026/10/28 13:37:07 | 2026/11/9 20:27:41 to 2026/11/9 20:50:57 |
| Total changes | 46,115 | 186,133 |
| Execution evidence: BAM | 38 | 108 |
| Persistence: Run / RunOnce | 0 | 0 |
| Persistence: services / drivers | 86 | 31,170 |
| Persistence: scheduled tasks | 170 | 166 |
| Persistence: Winlogon / IFEO / AppInit | 0 | 98 |
| Execution evidence: Compatibility Assistant | 5 | 4 |
| Execution evidence: UserAssist / MUICache | 647 | 790 |
| Security: Windows Defender | 4 | 14 |
| Security: Internet zones / proxy | 0 | 0 |
| Network: interfaces / DHCP | 0 | 60 |
| Error reporting | 16 | 4 |
| Input devices (DirectInput) | 0 | 0 |
| Noise | 837 | 23,213 |
| Other | 44,858 | 134,131 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## VM

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F4 08 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 65 22 00 00 4E 14 78 9E  …`

### Execution evidence: BAM (38)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  CC 12 DB D4 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  CC 12 DB D4 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000015`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000001D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  A5 88 4E F8 89 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  F9 11 A5 C6 DE 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  36 C0 C7 4F DE 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  14 7F D6 4F E0 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  B5 71 46 65 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  DB 08 DA 10 DF 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  F8 78 81 63 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  B7 EB 79 F2 E0 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  B6 F9 09 40 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  24 B2 19 5B E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  1A E7 D8 5C DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  A5 DF 4F 61 E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  CC 74 67 F7 DD 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  18 CF 11 69 E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  65 A8 D7 3A DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  89 F6 C9 6B E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000015`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000001D`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  A5 88 4E F8 89 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  F9 11 A5 C6 DE 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  36 C0 C7 4F DE 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  14 7F D6 4F E0 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  B5 71 46 65 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  DB 08 DA 10 DF 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  F8 78 81 63 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  B7 EB 79 F2 E0 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  B6 F9 09 40 DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  24 B2 19 5B E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  1A E7 D8 5C DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  A5 DF 4F 61 E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  CC 74 67 F7 DD 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  18 CF 11 69 E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  65 A8 D7 3A DE 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  89 F6 C9 6B E1 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (86)

- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\USBSTOR\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WpdUpFltr\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WUDFWpdFs\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl71f517a3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl71f517a3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl71f517a3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\USBSTOR\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WpdUpFltr\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WUDFWpdFs\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl71f517a3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl71f517a3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl71f517a3\Parameters\Wdf`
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
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\USBSTOR\Enum\Count: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\USBSTOR\Enum\NextInstance: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WpdUpFltr\Enum\Count: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WpdUpFltr\Enum\NextInstance: 0x00000000`
- … 46 more

### Persistence: scheduled tasks (170)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 42 22 8E B2 DF 66 DD 01 00 00 00 00 00 00 00 00 69 0D 9A B2 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 AD EF 1E 1A E1 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  5D 23 F9 B2 06 10 96 91 58 7E 1D 68 94 42 37 32 D4 79 8A B9 CD 74 BB 7B F4 95 A6 B8 B3 59 9D AC`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  25 FB 7E 59 EF D7 3E 4C 36 D9 9E 1B 0E 3B 13 55 E6 9B CF 72 E0 1B CC 3A 01 09 BF C6 07 5C DA 41`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 DD 47 50 AF 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 CE FD 06 82 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 DF 2F D6 DE 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 5B 87 C7 40 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 77 63 08 66 85 66 DD 01 00 00 00 00 00 00 00 00 22 0F 6A 6A 85 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 DD D9 D3 FB DF 66 DD 01 00 00 00 00 00 00 00 00 22 0F 6A 6A 85 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 04 E7 92 B2 DF 66 DD 01 00 00 00 00 00 00 00 10 B6 94 C2 B2 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 7B AB 97 B2 DF 66 DD 01 00 00 00 00 00 00 00 00 60 E5 FA B3 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 29 F4 D1 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 42 22 8E B2 DF 66 DD 01 00 00 00 00 00 00 00 00 5D CD FB B2 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 41 20 7C EC 2F 54 DD 01 00 00 00 00 00 00 00 00 D5 E4 80 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 AC 35 39 B1 DF 66 DD 01 00 00 00 00 00 00 00 00 AA 5A 5F B1 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 A7 32 C0 B2 DF 66 DD 01 00 00 00 00 03 40 00 80 5A 1C EB B2 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1B082C5C-87B6-41C9-B295-9D34AA7E3826}\DynamicInfo:  03 00 00 00 7F 8A C6 D4 F3 50 DD 01 DE 73 3E 7A 54 66 DD 01 00 00 00 00 00 00 00 00 36 8F 8F 80 54 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1B082C5C-87B6-41C9-B295-9D34AA7E3826}\DynamicInfo:  03 00 00 00 7F 8A C6 D4 F3 50 DD 01 D3 5A DF 50 DF 66 DD 01 00 00 00 00 00 00 00 00 27 8F 56 51 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 9C 67 06 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 DF BE 42 B1 DF 66 DD 01 00 00 00 00 00 00 00 00 F0 A6 8C B1 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 08 E8 AA ED 2F 54 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 54 2B 1A 1A E1 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 D2 A1 10 1A E1 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  9F 01 79 40 F2 7A CD CE 8B 16 52 C5 AF 7E 23 65 15 F6 9E 01 AE 59 7E FF 1E 5E 88 53 9A 6F 16 69`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  C0 C3 FE FF F2 00 D6 B7 B4 21 DE E4 5E FC 25 6B 95 42 81 C6 78 9E 6D C3 49 55 D8 4E C6 AD DF B0`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1D 00 00 6F 02 0F A7 67 DD 01 00 07 0A 00 00 00 1D 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 FC 28 54 98 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1D 00 00 8E 0C 09 A7 67 DD 01 00 07 0A 00 00 00 1D 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 FC DE 21 23 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 DF 1C BA EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 A7 A1 E9 B1 DF 66 DD 01 00 00 00 00 00 00 00 00 7E B2 1B B2 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{33AAE4B0-92E3-483C-9CCD-1263EF3E7D2B}\Triggers:  17 00 00 00 00 00 00 00 01 07 01 00 00 00 01 00 00 20 73 85 C9 A1 D4 01 00 07 01 00 00 00 01 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 63 6A 5B 35 48 48 48 48 0E 00 00 00 48 48 48 48 41 00 75 00 74 00 68 00 6F 00 72 00 00 00 48 48 00 00 00 00 48 48 48 48 00 48 48 48 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{33AAE4B0-92E3-483C-9CCD-1263EF3E7D2B}\Triggers:  17 00 00 00 00 00 00 00 01 07 01 00 00 00 01 00 00 20 73 85 C9 A1 D4 01 00 07 01 00 00 00 01 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 63 6A 5B 35 48 48 48 48 0E 00 00 00 48 48 48 48 41 00 75 00 74 00 68 00 6F 00 72 00 00 00 48 48 00 00 00 00 48 48 48 48 00 48 48 48 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{33AAE4B0-92E3-483C-9CCD-1263EF3E7D2B}\DynamicInfo:  03 00 00 00 33 ED 22 D9 8D 4F DD 01 45 85 23 7C 47 66 DD 01 00 00 00 00 0B 05 00 00 6F 5D D1 6C B2 60 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{33AAE4B0-92E3-483C-9CCD-1263EF3E7D2B}\DynamicInfo:  03 00 00 00 33 ED 22 D9 8D 4F DD 01 2C 5B 2C 9F DE 66 DD 01 00 00 00 00 00 00 00 00 8E 48 62 A0 DE 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 D0 42 D0 19 E1 66 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- … 130 more

### Execution evidence: Compatibility Assistant (5)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F4 08 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 65 22 00 00 4E 14 78 9E  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (647)

- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\system32\zipfldr.dll,-10195: "Compressed (zipped) Folder"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@C:\Windows\system32\windows.storage.dll,-10152: "File folder"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\drivers\mslldp.sys,-200: "Microsoft Link-Layer Discovery Protocol"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-15: "Balanced"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-14: "Automatically balances performance with energy consumption on capable hardware."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-13: "High performance"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-12: "Favors performance, but may use more energy."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-11: "Power saver"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\powrprof.dll,-10: "Saves energy by reducing your computer�s performance where possible."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\AJRouter.dll,-1: "Routes AllJoyn messages for the local AllJoyn clients. If this service is stopped the AllJoyn clients that do not have their own bundled routers will be unable to run."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\Alg.exe,-113: "Provides support for 3rd party protocol plug-ins for Internet Connection Sharing"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\appidsvc.dll,-101: "Determines and verifies the identity of an application. Disabling this service will prevent AppLocker from being enforced."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\appinfo.dll,-101: "Facilitates the running of interactive applications with additional administrative privileges.  If this service is stopped, users will be unable to launch applications with the additional administrative privileges they may require to perform desired user tasks."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\AppReadiness.dll,-1001: "Gets apps ready for use the first time a user signs in to this PC and when adding new apps."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\appxdeploymentserver.dll,-2: "Provides infrastructure support for deploying Store applications. This service is started on demand and if disabled Store applications will not be deployed to the system, and may not function properly."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\AudioEndpointBuilder.dll,-205: "Manages audio devices for the Windows Audio service.  If this service is stopped, audio devices and effects will not function properly.  If this service is disabled, any services that explicitly depend on it will fail to start"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\audiosrv.dll,-201: "Manages audio for Windows-based programs.  If this service is stopped, audio devices and effects will not function properly.  If this service is disabled, any services that explicitly depend on it will fail to start"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\autotimesvc.dll,-7: "This service sets time based on NITZ messages from a Mobile Network"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\AxInstSV.dll,-104: "Provides User Account Control validation for the installation of ActiveX controls from the Internet and enables management of ActiveX control installation based on Group Policy settings. This service is started on demand and if disabled the installation of ActiveX controls will behave according to default brows …`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\bdesvc.dll,-101: "BDESVC hosts the BitLocker Drive Encryption service. BitLocker Drive Encryption provides secure startup for the operating system, as well as full volume encryption for OS, fixed or removable volumes. This service allows BitLocker to prompt users for various actions related to their volumes when mounted, and unloc …`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\bfe.dll,-1002: "The Base Filtering Engine (BFE) is a service that manages firewall and Internet Protocol security (IPsec) policies and implements user mode filtering. Stopping or disabling the BFE service will significantly reduce the security of the system. It will also result in unpredictable behavior in IPsec management and fir …`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\qmgr.dll,-1001: "Transfers files in the background using idle network bandwidth. If the service is disabled, then any applications that depend on BITS, such as Windows Update or MSN Explorer, will be unable to automatically download programs and other information."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%windir%\system32\bisrv.dll,-101: "Windows infrastructure service that controls which background tasks can run on the system."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\browser.dll,-101: "Maintains an updated list of computers on the network and supplies this list to computers designated as browsers. If this service is stopped, this list will not be updated or maintained. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\BTAGService.dll,-102: "Service supporting the audio gateway role of the Bluetooth Handsfree Profile."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\BthAvctpSvc.dll,-102: "This is Audio Video Control Transport Protocol service"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\bthserv.dll,-102: "The Bluetooth service supports discovery and association of remote Bluetooth devices.  Stopping or disabling this service may cause already installed Bluetooth devices to fail to operate properly and prevent new devices from being discovered or associated."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\CapabilityAccessManager.dll,-2: "Provides facilities for managing UWP apps access to app capabilities as well as checking an app's access to specific app capabilities"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\cdpsvc.dll,-101: "This service is used for Connected Devices Platform scenarios"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\System32\certprop.dll,-12: "Copies user certificates and root certificates from smart cards into the current user's certificate store, detects when a smart card is inserted into a smart card reader, and, if needed, installs the smart card Plug and Play minidriver."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\ClipSVC.dll,-104: "Provides infrastructure support for the Microsoft Store. This service is started on demand and if disabled applications bought using Windows Store will not behave correctly."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@comres.dll,-948: "Manages the configuration and tracking of Component Object Model (COM)+-based components. If the service is stopped, most COM+-based components will not function properly. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\coremessaging.dll,-2: "Manages communication between system components."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\cryptsvc.dll,-1002: "Provides three management services: Catalog Database Service, which confirms the signatures of Windows files and allows new programs to be installed; Protected Root Service, which adds and removes Trusted Root Certification Authority certificates from this computer; and Automatic Root Certificate Update Servic …`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@combase.dll,-5013: "The DCOMLAUNCH service launches COM and DCOM servers in response to object activation requests. If this service is stopped or disabled, programs using COM or DCOM will not function properly. It is strongly recommended that you have the DCOMLAUNCH service running."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\dcsvc.dll,-102: "Process Declared Configuration documents recevied from MDM and other channels and perform configurations on device"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\defragsvc.dll,-102: "Helps the computer run more efficiently by optimizing files on storage drives."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\das.dll,-101: "Enables pairing between the system and wired or wireless devices."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\umpnpmgr.dll,-101: "Enables a computer to recognize and adapt to hardware changes with little or no user input. Stopping or disabling this service will result in system instability."`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\DevQueryBroker.dll,-101: "Enables apps to discover devices with a backgroud task"`
- … 607 more

### Security: Windows Defender (4)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  89 71 B9 BC 54 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  1C E5 94 31 DF 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  C2 22 2D 65 DE 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  E1 93 0C 54 DF 66 DD 01`

### Error reporting (16)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6768`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7420`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8324`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8344`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6768\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6768\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6768\CreationTime:  AF 1B EF B8 DF 66 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7420\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7420\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7420\CreationTime:  4A 24 C6 4C E0 66 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8324\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8324\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8324\CreationTime:  B6 1F C3 A1 DE 66 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8344\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8344\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8344\CreationTime:  20 17 67 EF DE 66 DD 01`

## Bare metal

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F4 08 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 65 22 00 00 50 BB 64 ED  …`

### Execution evidence: BAM (108)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-90-0-1`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-90-0-2`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-90-0-3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-18`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-90-0-1`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-90-0-2`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-90-0-3`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\SequenceNumber: 0x00000025`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\\Device\HarddiskVolume2\Windows\System32\csrss.exe:  9D 58 B1 99 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\SequenceNumber: 0x00000003`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Microsoft.Windows.CloudExperienceHost_cw5n1h2txyewy:  DF 68 F0 AF 82 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Microsoft.Windows.OOBENetworkConnectionFlow_cw5n1h2txyewy:  A2 96 16 9E 82 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  1B 1B E2 AF 82 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy:  A3 0C 09 2D 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000002B`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  60 8D EA 49 89 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  84 3D 76 68 88 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  C7 B2 D3 2D 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  A4 60 7A BB 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.LockApp_cw5n1h2txyewy:  73 DB BB 2D 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  BC 29 BD C8 DF 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.WindowsStore_8wekyb3d8bbwe:  C9 BA 9B 61 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\$WINDOWS.~BT\Sources\SetupHost.exe:  D7 AA 7E B5 F9 55 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  C1 AB 9F 67 88 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\Autoruns\Autoruns.exe:  74 CC 7B 9A 06 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\Procmon64.exe:  B0 EB 5E A5 06 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\OpenWith.exe:  20 DA 3F B7 08 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\5868dfe54db8887258\vs_bootstrapper_d15\vs_setup_bootstrapper.exe:  62 0C 5A EC 07 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\7a15ae8067510537ce9549\vs_bootstrapper_d15\vs_setup_bootstrapper.exe:  4A D6 6C 2E 08 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\602f1b\winzip77-home.exe:  FE B5 09 32 08 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- … 68 more

### Persistence: services / drivers (31170)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\0001\System\CurrentControlSet\SERVICES\TSDDD`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\0001\System\CurrentControlSet\SERVICES\TSDDD\DEVICE0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\Current\System\CurrentControlSet\SERVICES\TSDDD`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\Current\System\CurrentControlSet\SERVICES\TSDDD\DEVICE0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Data`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Data\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking 4.0.0.0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking 4.0.0.0\Linkage`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking 4.0.0.0\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for Oracle`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for Oracle\Linkage`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for Oracle\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for SqlServer`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for SqlServer\Linkage`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Data Provider for SqlServer\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Memory Cache 4.0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Memory Cache 4.0\Linkage`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET Memory Cache 4.0\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NETFramework`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NETFramework\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\1394ohci`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\3ware`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\3ware\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\3ware\Parameters\PnpInterface`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\3ware\StartOverride`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc_1cb6e`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc_1cb6e\Security`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI\Parameters\WakeUp`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AcpiDev`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpipagr`
- … 31130 more

### Persistence: scheduled tasks (166)

- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4BCE6391-0B05-40B4-B642-910B37FB1CE6}\Schema: 0x00010006`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Schema: 0x00010006`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 25 E1 61 BE 6F 49 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 25 E1 61 BE 6F 49 DD 01 CD 7B EF 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 08 F4 96 62 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 C3 A1 BE 4E 0C 56 DD 01 00 00 00 00 00 00 00 00 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 A3 8E D9 65 8A 70 DD 01 00 00 00 00 2B 04 07 80 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 25 A1 19 3C 82 50 DD 01 24 2B 6A 5A 07 56 DD 01 00 00 00 00 00 00 00 10 05 89 7D 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 25 A1 19 3C 82 50 DD 01 21 90 E3 5F 8A 70 DD 01 00 00 00 00 00 00 00 10 5B A4 A7 62 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 25 A1 72 92 5D 4D DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 25 A1 72 92 5D 4D DD 01 1B DE F1 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 C1 F0 04 60 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0CEC0B91-4AE9-4E8A-ACB2-3B4C811F442C}\DynamicInfo:  03 00 00 00 80 03 1C 3C 82 50 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0CEC0B91-4AE9-4E8A-ACB2-3B4C811F442C}\DynamicInfo:  03 00 00 00 80 03 1C 3C 82 50 DD 01 88 28 C2 DD 88 70 DD 01 00 00 00 00 00 00 00 00 1C 25 00 DE 88 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 DB 7B F3 3B 82 50 DD 01 92 E1 67 5A 07 56 DD 01 00 00 00 00 00 00 00 00 F7 E3 B4 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 DB 7B F3 3B 82 50 DD 01 CD 7B EF 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 1E C1 68 63 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 BC 7D 68 5A 07 56 DD 01 00 00 00 00 00 00 00 00 95 CF 6F 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 76 CB DE 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 73 19 ED 5F 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 54 EE 6A 5A 07 56 DD 01 00 00 00 00 03 40 00 80 24 44 E1 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 76 F2 E5 5F 8A 70 DD 01 00 00 00 00 03 40 00 80 FB 79 DE 62 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{16483E9E-3406-4B7D-AF04-A3BD17656236}\DynamicInfo:  03 00 00 00 A3 9D BF 3D 82 50 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{16483E9E-3406-4B7D-AF04-A3BD17656236}\DynamicInfo:  03 00 00 00 A3 9D BF 3D 82 50 DD 01 88 28 C2 DD 88 70 DD 01 00 00 00 00 00 00 00 00 C7 74 EF DD 88 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 1D EF 27 3C 82 50 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 1D EF 27 3C 82 50 DD 01 74 40 F4 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 75 23 6B 63 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 E8 F3 98 4C E4 55 DD 01 00 00 00 00 00 00 00 00 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 A3 8E D9 65 8A 70 DD 01 00 00 00 00 2B 04 07 80 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 0E 8A 4C B8 1A 56 DD 01 00 00 00 00 E0 10 07 80 F6 1E 73 BE 0A 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 74 40 F4 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 B5 8E 95 43 8B 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 BA A7 52 2E E2 55 DD 01 00 00 00 00 00 00 00 00 AF 42 3B C4 E3 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 24 42 D5 5F 8A 70 DD 01 00 00 00 00 2B 04 07 80 AF 42 3B C4 E3 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  C2 56 B1 C4 23 A9 EF 26 61 86 AA FF DF AF E5 52 54 1B 20 9E 6D 17 33 B6 1A 77 4A EB 21 8D 7A 3B`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  5F 20 3B F5 73 D4 6E 71 63 77 71 5D 54 48 79 6F 22 A5 FC FF 3C A9 B2 8C E2 6E 17 E7 52 65 2A 77`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0B 00 00 00 0A 00 00 27 F4 5B 51 71 DD 01 00 07 0B 00 00 00 0A 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 88 A9 C7 CB 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0B 00 00 00 0A 00 80 8D 9F 6F 51 71 DD 01 00 07 0B 00 00 00 0A 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 77 3B 57 55 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 C8 B3 2C 3C 82 50 DD 01 0C 0A 55 2E E2 55 DD 01 00 00 00 00 00 00 00 00 55 93 5E 2E E2 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 C8 B3 2C 3C 82 50 DD 01 7A A4 D7 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 0A CD 8F 62 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 DB 68 D8 11 B9 4F DD 01 E0 19 69 5A 07 56 DD 01 00 00 00 00 00 00 00 00 EB AA BC 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 DB 68 D8 11 B9 4F DD 01 CE 2D E1 5F 8A 70 DD 01 00 00 00 00 00 00 00 00 08 64 39 60 8A 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4671B5C1-A383-4428-A45A-8D348E4CB873}\DynamicInfo:  03 00 00 00 66 14 4E 3C 82 50 DD 01 96 92 A3 4E E1 55 DD 01 00 00 00 00 00 00 00 00 BD F6 7E 4F E1 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4671B5C1-A383-4428-A45A-8D348E4CB873}\DynamicInfo:  03 00 00 00 66 14 4E 3C 82 50 DD 01 96 C6 BF DD 88 70 DD 01 00 00 00 00 00 00 00 00 92 F3 1A E6 88 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4BCE6391-0B05-40B4-B642-910B37FB1CE6}\Hash:  EE 71 D1 85 9D FD 4B ED 87 9F 6D B1 48 78 D7 90 DC F9 7D 1A EC 70 66 03 16 73 85 A3 35 E5 0A D9`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4BCE6391-0B05-40B4-B642-910B37FB1CE6}\Hash:  C5 8B EC 84 4B 2B 04 11 08 11 92 80 98 FF 8E 1E 25 41 CE DB AC C0 E0 DA C3 50 0C 1C 9F 48 C4 33`
- … 126 more

### Persistence: Winlogon / IFEO / AppInit (98)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Dot3svc`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\GPClient`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Profiles`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Sens`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\SessionEnv`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\TermSrv`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\TrustedInstaller`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Wlansvc`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\WSearch`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Configurations`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Configurations\Default`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\Dot3svc`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\GPClient`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\Profiles`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\Sens`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\SessionEnv`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\TermSrv`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\TrustedInstaller`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\Wlansvc`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Components\WSearch`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Configurations`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\Winlogon\Notifications\Configurations\Default`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Dot3svc\Friendly Name: "Ethernet Authentication Service"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Dot3svc\ServiceName: "Dot3svc"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\GPClient\Events: "CreateSession,Logon,Logoff,StartShell,EndShell"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\GPClient\Friendly Name: "Group Policy Service"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\GPClient\ServiceName: "gpsvc"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Profiles\Events: "Logon,Logoff"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Profiles\ServiceName: "ProfSvc"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Sens\Events: "Shutdown,Logoff,Reconnect,Disconnect,Unlock,Lock,Logon,StartSSAsUser,StopSSAsUser,StartSSAsNoone,StopSSAsNoone,StartShell"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Sens\Friendly Name: "System Event Notification"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\Sens\ServiceName: "SENS"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\SessionEnv\Events: "StartShell,Logon,Logoff,Reconnect,Disconnect"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\SessionEnv\ServiceName: "SessionEnv"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\TermSrv\Events: "CreateSession,StartShell,EndShell,Logon,Logoff,Lock,Unlock,StartSSAsUser,StopSSAsUser,TerminateSession"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Winlogon\Notifications\Components\TermSrv\ServiceName: "System-LSM"`
- … 58 more

### Execution evidence: Compatibility Assistant (4)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\svchelper.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 40 9D 1B 00 F3 3A 1C 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 20 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450\3050a5206d0847d5cfa16e79944ce348db688294e311db4d7b6045ffbe337450.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F4 08 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 65 22 00 00 50 BB 64 ED  …`

### Execution evidence: UserAssist / MUICache (790)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\fipurycre.rkr.rkr:  00 00 00 00 01 00 00 00 01 00 00 00 BA 3E 01 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF F0 67 7B E0 88 70 DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{6Q809377-6NS0-444O-8957-N3773S02200R}\7-Mvc\7mT.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 5C 10 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\3050n5206q0847q5psn16r79944pr348qo688294r311qo4q7o6045ssor337450\3050n5206q0847q5psn16r79944pr348qo688294r311qo4q7o6045ssor337450.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\argercbeg.rkr.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 04 0F 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\drivers\ahcache.sys,-102: "Application Compatibility Cache"`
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
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\drivers\bam.sys,-100: "Background Activity Moderator Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\certprop.dll,-12: "Copies user certificates and root certificates from smart cards into the current user's certificate store, detects when a smart card is inserted into a smart card reader, and, if needed, installs the smart card Plug and Play minidriver."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\ClipSVC.dll,-104: "Provides infrastructure support for the Microsoft Store. This service is started on demand and if disabled applications bought using Windows Store will not behave correctly."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@comres.dll,-948: "Manages the configuration and tracking of Component Object Model (COM)+-based components. If the service is stopped, most COM+-based components will not function properly. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\ConsentUxClient.dll,-101: "Allows ConnectUX and PC Settings to Connect and Pair with WiFi displays and Bluetooth devices."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\coremessaging.dll,-2: "Manages communication between system components."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\drivers\bindflt.sys,-101: "Binds filesystem namespaces to different locations and hides this remapping from the user"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\drivers\bindflt.sys,-100: "Windows Bind Filter Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\CredentialEnrollmentManager.exe,-101: "Credential Enrollment Manager"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\wkssvc.dll,-2000: "NT Lan Manager Datagram Receiver Driver"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\wkssvc.dll,-2001: "Browser"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\cryptsvc.dll,-1002: "Provides three management services: Catalog Database Service, which confirms the signatures of Windows files and allows new programs to be installed; Protected Root Service, which adds and removes Trusted Root Certification Authority certificates from this computer; and Automatic Root Certificate Up …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@combase.dll,-5013: "The DCOMLAUNCH service launches COM and DCOM servers in response to object activation requests. If this service is stopped or disabled, programs using COM or DCOM will not function properly. It is strongly recommended that you have the DCOMLAUNCH service running."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\dcsvc.dll,-101: "Declared Configuration(DC) service"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\defragsvc.dll,-102: "Helps the computer run more efficiently by optimizing files on storage drives."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\deviceaccess.dll,-108: "Enables apps to pair devices"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\das.dll,-101: "Enables pairing between the system and wired or wireless devices."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\umpnpmgr.dll,-101: "Enables a computer to recognize and adapt to hardware changes with little or no user input. Stopping or disabling this service will result in system instability."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\Windows.Devices.Picker.dll,-1007: "This user service is used for managing the Miracast, DLNA, and DIAL UI"`
- … 750 more

### Security: Windows Defender (14)

- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MrtCache\C:%5CWindows%5CSystemApps%5CMicrosoft.Windows.AppRep.ChxApp_cw5n1h2txyewy%5Cresources.pri\1d5acddee1afafc\a37dfe62\@{C:\Windows\SystemApps\Microsoft.Windows.AppRep.ChxApp_cw5n1h2txyewy\resources.pri? ms-resource:///resources/DisplayName}: "Windows Defender SmartScreen"`
- [Values added] `HKU\S-1-5-20\SOFTWARE\Microsoft\Windows Defender\LastKnownGoodProxy: 0x00000001`
- [Values added] `ileId":"W~{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\quickassist.exe", "appIconLightAssetId":"", "appIconDarkAssetId":"", "displayName":"Quick Assist", "sortName":"Quick Assist", "suiteName":"Windows Accessories", "packageId":"", "action":"0", "shortcutArgs":"", "targetPath":"C:\Windows\system32\quickassist.exe"}{"tileId":"W~{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\SnippingTool.exe", "appIconLightAssetId":"", "appIconDarkA …`
- [Values added] `HKU\S-1-5-18\Software\Classes\Local Settings\MrtCache\C:%5CWindows%5CSystemApps%5CMicrosoft.Windows.AppRep.ChxApp_cw5n1h2txyewy%5Cresources.pri\1d5acddee1afafc\a37dfe62\@{C:\Windows\SystemApps\Microsoft.Windows.AppRep.ChxApp_cw5n1h2txyewy\resources.pri? ms-resource:///resources/DisplayName}: "Windows Defender SmartScreen"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  64 24 BF 2C 88 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  57 12 65 92 89 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  62 7B C9 55 88 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  8B 2C 6F CA 89 70 DD 01`

### Network: interfaces / DHCP (60)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\ManufacturingMode\Default\Services\DHCP`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{07A29C3D-26A4-41E2-856A-095B3EB8B6EF}`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{5855625E-4BD7-4B85-B3A7-9307BAB0B813}`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{CC3DF8E3-4111-48D0-9B21-7631021F7CA6}`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Control\SafeBoot\Network\Dhcp`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\ManufacturingMode\Default\Services\DHCP`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{07A29C3D-26A4-41E2-856A-095B3EB8B6EF}`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{5855625E-4BD7-4B85-B3A7-9307BAB0B813}`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{CC3DF8E3-4111-48D0-9B21-7631021F7CA6}`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Control\SafeBoot\Network\Dhcp`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\ManufacturingMode\Default\Services\DHCP\Start: 0x00000002`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\AddressAcquisition\Dependencies\DhcpModule: ""`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule\CLSID: "{bd69ecaa-ae5c-40d0-b968-7848f3778f56}"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule\Extensible: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule\ProgressDescription: "%windir%\system32\netcorehc.dll,5002"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule\Published: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\DhcpModule\Version: "1.0"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Extensible: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Published: 0x00000000`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Version: "1.0"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{07A29C3D-26A4-41E2-856A-095B3EB8B6EF}\Keywords:  FF FF FF FF 00 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{07A29C3D-26A4-41E2-856A-095B3EB8B6EF}\Level: 0x000000FF`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{07A29C3D-26A4-41E2-856A-095B3EB8B6EF}\Name: "DHCPv6 WPP"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{5855625E-4BD7-4B85-B3A7-9307BAB0B813}\Keywords:  FF FF FF FF 00 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{5855625E-4BD7-4B85-B3A7-9307BAB0B813}\Level: 0x000000FF`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{5855625E-4BD7-4B85-B3A7-9307BAB0B813}\Name: "DHCPv6 WPP"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{CC3DF8E3-4111-48D0-9B21-7631021F7CA6}\Keywords:  FF FF FF FF 00 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{CC3DF8E3-4111-48D0-9B21-7631021F7CA6}\Level: 0x000000FF`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\dhcp_wpp\Providers\{CC3DF8E3-4111-48D0-9B21-7631021F7CA6}\Name: "DHCPv4 WPP"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\nid_wpp\Dependencies\dhcp_wpp: ""`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetTrace\Scenarios\AddressAcquisitionServer\Description: "%windir%\system32\dhcpcore.dll,106"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\SafeBoot\Network\Dhcp\: "Service"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\ManufacturingMode\Default\Services\DHCP\Start: 0x00000002`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\NetCoreHelperClass\HelperClasses\AddressAcquisition\Dependencies\DhcpModule: ""`
- … 20 more

### Error reporting (4)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\456`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\456\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\456\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\456\CreationTime:  60 8D EA 49 89 70 DD 01`
