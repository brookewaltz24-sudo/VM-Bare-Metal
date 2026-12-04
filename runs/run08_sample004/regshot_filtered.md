# Regshot comparison, filtered

| | VM | Bare metal |
|---|---|---|
| Regshot build | 1.9.0 x64 ANSI | 1.9.0 x64 Unicode |
| Shots taken | 2026/11/3 18:58:49 to 2026/11/3 19:17:18 | 2026/11/10 20:34:05 to 2026/11/10 20:55:20 |
| Total changes | 582,330 | 46,959 |
| Execution evidence: BAM | 108 | 22 |
| Persistence: Run / RunOnce | 0 | 0 |
| Persistence: services / drivers | 32,360 | 62 |
| Persistence: scheduled tasks | 128 | 129 |
| Persistence: Winlogon / IFEO / AppInit | 128 | 2 |
| Execution evidence: Compatibility Assistant | 1 | 4 |
| Execution evidence: UserAssist / MUICache | 616 | 788 |
| Security: Windows Defender | 14 | 7 |
| Security: Internet zones / proxy | 0 | 0 |
| Network: interfaces / DHCP | 68 | 0 |
| Error reporting | 56 | 16 |
| Input devices (DirectInput) | 0 | 0 |
| Noise | 33,604 | 1,905 |
| Other | 524,715 | 44,437 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## VM

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 C8 F1 07 00 A9 3B 02 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 22 00 00 4E 14 78 9E  …`

### Execution evidence: BAM (108)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-90-0-1`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-90-0-2`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-18`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-90-0-1`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-90-0-2`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\SequenceNumber: 0x0000000C`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\\Device\HarddiskVolume2\Windows\System32\csrss.exe:  65 E8 10 2D 51 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-18\\Device\HarddiskVolume2\Windows\System32\wevtutil.exe:  9D 39 51 6C 51 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\SequenceNumber: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Microsoft.Windows.CloudExperienceHost_cw5n1h2txyewy:  69 FC F3 0C 8E 4F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\Microsoft.Windows.OOBENetworkConnectionFlow_cw5n1h2txyewy:  48 85 A3 CF 8D 4F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1000\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  D8 5A E3 0C 8E 4F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Version: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy:  D3 A6 38 90 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003C`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  50 72 3B E0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  63 19 4B CD C5 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  6A 8E 76 77 C6 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  EC 3F 5D 1B C5 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Apprep.ChxApp_cw5n1h2txyewy:  30 C9 9B EE B3 60 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.LockApp_cw5n1h2txyewy:  0F 0E C0 98 4D 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  FB 1F F5 E3 C5 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.WindowsStore_8wekyb3d8bbwe:  F9 92 51 14 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  5A E4 C8 13 C5 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  81 1B 4F 41 C6 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\explorer.exe:  53 3E 4A 8F 55 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\VMware\VMware Tools\vmtoolsd.exe:  8B C4 FA 4A 51 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  A7 50 AC 5D C7 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  55 33 EA 3C C5 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  8E 17 96 4A C5 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  C0 FA 0A 08 56 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- … 68 more

### Persistence: services / drivers (32360)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\0001\System\CurrentControlSet\SERVICES\TSDDD`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\0001\System\CurrentControlSet\SERVICES\TSDDD\DEVICE0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\Current\System\CurrentControlSet\SERVICES\TSDDD`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Hardware Profiles\Current\System\CurrentControlSet\SERVICES\TSDDD\DEVICE0`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Data`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Data\Linkage`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Data\Performance`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\.NET CLR Networking\Linkage`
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
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc_5d08b`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AarSvc_5d08b\Security`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\ACPI\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\AcpiDev`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\acpiex\Parameters\Wdf`
- … 32320 more

### Persistence: scheduled tasks (128)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 A3 CF 76 BC C6 6B DD 01 00 00 00 00 00 00 00 00 43 89 35 BD C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{02E4B231-AAA2-4E31-8ADA-DE8A5292D789}\DynamicInfo:  03 00 00 00 77 AB CF D1 75 4F DD 01 CC 42 63 49 4A 66 DD 01 00 00 00 00 00 00 00 00 CE 8A 82 72 4A 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{02E4B231-AAA2-4E31-8ADA-DE8A5292D789}\DynamicInfo:  03 00 00 00 77 AB CF D1 75 4F DD 01 88 E0 7E BB C6 6B DD 01 00 00 00 00 00 00 00 00 54 63 38 E0 C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 9E 6B 72 CA C6 6B DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 62 3E 7C 1B C5 6B DD 01 00 00 00 00 CF 04 07 80 56 9E 9D 1B C5 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 EA 97 11 DE C7 6B DD 01 00 00 00 00 CF 04 07 80 32 17 B6 DE C7 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 AD 31 79 BC C6 6B DD 01 00 00 00 00 00 00 00 10 CD 4E 3A BD C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 39 94 7B BC C6 6B DD 01 00 00 00 00 00 00 00 00 98 85 73 BD C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 29 F4 D1 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 37 2D 6E BB C6 6B DD 01 00 00 00 00 00 00 00 00 A7 26 EA BB C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 41 20 7C EC 2F 54 DD 01 00 00 00 00 00 00 00 00 D5 E4 80 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 11 67 88 BB C6 6B DD 01 00 00 00 00 00 00 00 00 49 4F D2 BB C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 AF 69 B2 BC C6 6B DD 01 00 00 00 00 03 40 00 80 33 16 01 BD C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 9C 67 06 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 18 B5 96 BB C6 6B DD 01 00 00 00 00 00 00 00 00 4E 38 1C BC C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 08 E8 AA ED 2F 54 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 9E 6B 72 CA C6 6B DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 05 7A E4 BC C6 6B DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 DF 1C BA EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 9F AF 3C BD C6 6B DD 01 00 00 00 00 00 00 00 00 C9 BB CB BD C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 B0 C7 A9 BB C6 6B DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 18 E3 9F EC 2F 54 DD 01 00 00 00 00 00 00 00 00 CB A2 01 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 12 F7 C6 BD C6 6B DD 01 00 00 00 00 00 00 00 00 0A 77 6B BE C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 18 EE E5 EB 2F 54 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 6A A9 E5 B2 C6 6B DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D36FC3F-B740-4739-9A9D-C43793F201B8}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 05 2F DA 3A 51 66 DD 01 00 00 00 00 00 00 00 00 D3 97 56 9B 47 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D36FC3F-B740-4739-9A9D-C43793F201B8}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 3F 71 14 FD C8 6B DD 01 00 00 00 00 00 00 00 00 76 4D D4 95 C7 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D595DA6-BC59-47AE-A527-EC01FCE2E615}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 CA B2 EA EB 2F 54 DD 01 00 00 00 00 00 00 00 00 67 77 EF EB 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D595DA6-BC59-47AE-A527-EC01FCE2E615}\DynamicInfo:  03 00 00 00 56 B5 5C 57 8D 4F DD 01 A7 07 26 B3 C6 6B DD 01 00 00 00 00 00 00 00 00 C6 2D 4C B3 C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{52CF1826-DD62-4655-A6D0-59AB074A33F9}\DynamicInfo:  03 00 00 00 3E 20 5F 57 8D 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 CB A2 01 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{52CF1826-DD62-4655-A6D0-59AB074A33F9}\DynamicInfo:  03 00 00 00 3E 20 5F 57 8D 4F DD 01 F6 D8 DB BB C6 6B DD 01 00 00 00 00 00 00 00 00 A7 3E E9 BC C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{57C76B66-AD3C-4221-81FA-55045859B06F}\DynamicInfo:  03 00 00 00 7C E5 63 57 8D 4F DD 01 26 47 83 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 8D D0 8C EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{57C76B66-AD3C-4221-81FA-55045859B06F}\DynamicInfo:  03 00 00 00 7C E5 63 57 8D 4F DD 01 F6 D8 DB BB C6 6B DD 01 00 00 00 00 00 00 00 00 EB CC B4 BC C6 6B DD 01`
- … 88 more

### Persistence: Winlogon / IFEO / AppInit (128)

- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs`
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
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@xsd:type:  78 00 73 00 64 00 3A 00 73 00 74 00 72 00 69 00 6E 00 67 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@_type:  0C 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@default:  00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@handler:  72 00 65 00 67 00 6B 00 65 00 79 00 28 00 27 00 48 00 4B 00 45 00 59 00 5F 00 4C 00 4F 00 43 00 41 00 4C 00 5F 00 4D 00 41 00 43 00 48 00 49 00 4E 00 45 00 5C 00 53 00 4F 00 46 00 54 00 57 00 41 00 …`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@legacyType:  52 00 45 00 47 00 5F 00 53 00 5A 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@scope:  61 00 6C 00 6C 00 55 00 73 00 65 00 72 00 73 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@subScope:  6D 00 61 00 63 00 68 00 69 00 6E 00 65 00 49 00 6E 00 64 00 65 00 70 00 65 00 6E 00 64 00 65 00 6E 00 74 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@xsd:type:  78 00 73 00 64 00 3A 00 75 00 6E 00 73 00 69 00 67 00 6E 00 65 00 64 00 49 00 6E 00 74 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@_type:  05 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@default:  00 00 00 00`
- … 88 more

### Execution evidence: Compatibility Assistant (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 C8 F1 07 00 A9 3B 02 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 22 00 00 4E 14 78 9E  …`

### Execution evidence: UserAssist / MUICache (616)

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
- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\dhcpcore.dll,-101: "Registers and updates IP addresses and DNS records for this computer. If this service is stopped, this computer will not receive dynamic IP addresses and DNS updates. If this service is disabled, any services that explicitly depend on it will fail to start."`
- … 576 more

### Security: Windows Defender (14)

- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastRtpAndScanConfigsCollectedInHeartbeatTime:  60 22 BB 7B 8D 4F DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastRtpAndScanConfigsCollectedInHeartbeatTime:  8E 2D 5A C0 C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastHeartbeatReportTime:  B8 36 F8 1D 4A 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastHeartbeatReportTime:  D5 31 34 BE C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  89 71 B9 BC 54 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  35 E2 AB 76 C6 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  A6 FA 9C 6E 85 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  21 DA 6C C1 C6 6B DD 01`

### Network: interfaces / DHCP (68)

- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled`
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
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:type:  78 00 73 00 64 00 3A 00 62 00 6F 00 6F 00 6C 00 65 00 61 00 6E 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@_type:  0B 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:minOccurs:  00 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:type:  78 00 73 00 64 00 3A 00 62 00 6F 00 6F 00 6C 00 65 00 61 00 6E 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@_type:  0B 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:minOccurs:  00 00 00 00`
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
- … 28 more

### Error reporting (56)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11028`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1504`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1628`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1656`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3548`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5856`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6172`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6764`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6772`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7144`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7288`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7744`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\9040`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\916`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11028\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11028\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11028\CreationTime:  E3 4F DF 62 C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1504\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1504\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1504\CreationTime:  49 B7 A9 5E C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1628\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1628\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1628\CreationTime:  65 FE D9 B1 C7 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1656\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1656\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1656\CreationTime:  88 26 E4 3D C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3548\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3548\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3548\CreationTime:  8A C3 92 65 C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5856\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5856\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5856\CreationTime:  62 4C 16 53 C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6172\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6172\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6172\CreationTime:  7E 62 09 3F C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6764\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6764\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6764\CreationTime:  94 7A DA B8 C6 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6772\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6772\Reason: 0x00000004`
- … 16 more

## Bare metal

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 C8 F1 07 00 A9 3B 02 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 22 00 00 50 BB 64 ED  …`

### Execution evidence: BAM (22)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  38 12 C7 0A 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  8C 63 52 32 54 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  82 B8 45 50 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  88 49 C3 59 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  28 83 CE 79 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  38 12 C7 0A 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  8C 63 52 32 54 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  82 B8 45 50 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  88 49 C3 59 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  28 83 CE 79 53 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000001F`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000027`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  03 AF 19 BB 51 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  FA 34 83 49 53 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  76 A2 DB CE 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000001F`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000027`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  03 AF 19 BB 51 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  FA 34 83 49 53 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  76 A2 DB CE 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (62)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{2DC5AEF1-3453-4263-AEF8-7EDC88B73E0D}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{322E6BA5-B218-4539-B43E-9AB557AA9CE0}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI58882\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{2DC5AEF1-3453-4263-AEF8-7EDC88B73E0D}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{322E6BA5-B218-4539-B43E-9AB557AA9CE0}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI58882\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000002`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000003`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000CE`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000D6`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x0000000C`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x0000000D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: ""`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: "10.151.4.2"`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF37DE1`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF3804C`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF57821`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF57A8C`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF6F3D1`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF6F63C`
- … 22 more

### Persistence: scheduled tasks (129)

- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A5AFDB2-56EC-4352-AB44-069E7BF253A8}\Schema: 0x00010006`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 25 E1 61 BE 6F 49 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 25 E1 61 BE 6F 49 DD 01 88 DD 0A 32 54 71 DD 01 00 00 00 00 00 00 00 00 DB 80 7B 34 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 C3 A1 BE 4E 0C 56 DD 01 00 00 00 00 00 00 00 00 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 3C 01 FE 96 55 71 DD 01 00 00 00 00 2B 04 07 80 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 25 A1 19 3C 82 50 DD 01 24 2B 6A 5A 07 56 DD 01 00 00 00 00 00 00 00 10 05 89 7D 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 25 A1 19 3C 82 50 DD 01 DE F1 FE 31 54 71 DD 01 00 00 00 00 00 00 00 10 36 CD A8 34 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 25 A1 72 92 5D 4D DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 25 A1 72 92 5D 4D DD 01 DB 3F 0D 32 54 71 DD 01 00 00 00 00 00 00 00 00 DB B4 22 32 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 DB 7B F3 3B 82 50 DD 01 92 E1 67 5A 07 56 DD 01 00 00 00 00 00 00 00 00 F7 E3 B4 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 DB 7B F3 3B 82 50 DD 01 88 DD 0A 32 54 71 DD 01 00 00 00 00 00 00 00 00 DE 1E E1 35 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 BC 7D 68 5A 07 56 DD 01 00 00 00 00 00 00 00 00 95 CF 6F 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 30 2D FA 31 54 71 DD 01 00 00 00 00 00 00 00 00 2E 7B 08 32 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 54 EE 6A 5A 07 56 DD 01 00 00 00 00 03 40 00 80 24 44 E1 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 D3 65 1E 3C 82 50 DD 01 2F 54 01 32 54 71 DD 01 00 00 00 00 03 40 00 80 8B CB C7 34 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 1D EF 27 3C 82 50 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 1D EF 27 3C 82 50 DD 01 32 A2 0F 32 54 71 DD 01 00 00 00 00 00 00 00 00 36 AD 8D 35 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 E8 F3 98 4C E4 55 DD 01 00 00 00 00 00 00 00 00 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 3C 01 FE 96 55 71 DD 01 00 00 00 00 2B 04 07 80 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 0E 8A 4C B8 1A 56 DD 01 00 00 00 00 E0 10 07 80 F6 1E 73 BE 0A 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 E7 86 DD 95 55 71 DD 01 00 00 00 00 2B 04 07 80 F6 1E 73 BE 0A 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 BA A7 52 2E E2 55 DD 01 00 00 00 00 00 00 00 00 AF 42 3B C4 E3 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2ACE105D-6955-4749-B931-02A4F1532024}\DynamicInfo:  03 00 00 00 F4 E7 6C 36 E2 50 DD 01 E9 5F D6 95 55 71 DD 01 00 00 00 00 2B 04 07 80 AF 42 3B C4 E3 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 C8 B3 2C 3C 82 50 DD 01 0C 0A 55 2E E2 55 DD 01 00 00 00 00 00 00 00 00 55 93 5E 2E E2 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 C8 B3 2C 3C 82 50 DD 01 2F 06 F3 31 54 71 DD 01 00 00 00 00 00 00 00 00 88 BA 95 34 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 DB 68 D8 11 B9 4F DD 01 E0 19 69 5A 07 56 DD 01 00 00 00 00 00 00 00 00 EB AA BC 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 DB 68 D8 11 B9 4F DD 01 87 8F FC 31 54 71 DD 01 00 00 00 00 00 00 00 00 8C 63 52 32 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D595DA6-BC59-47AE-A527-EC01FCE2E615}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4D595DA6-BC59-47AE-A527-EC01FCE2E615}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 2F D3 5C 31 54 71 DD 01 00 00 00 00 00 00 00 00 DE 92 BE 31 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 B1 DD FC 23 52 71 DD 01 00 00 00 00 E7 2E 07 80 6D E5 4D 2B 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 79 8B 96 36 54 71 DD 01 00 00 00 00 00 22 C5 87 BE 15 E9 37 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{57C76B66-AD3C-4221-81FA-55045859B06F}\DynamicInfo:  03 00 00 00 B5 EB 65 3C 82 50 DD 01 95 C3 63 5A 07 56 DD 01 00 00 00 00 00 00 00 00 39 D1 C5 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{57C76B66-AD3C-4221-81FA-55045859B06F}\DynamicInfo:  03 00 00 00 B5 EB 65 3C 82 50 DD 01 85 68 F5 31 54 71 DD 01 00 00 00 00 00 00 00 00 8F 6C 06 36 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{58CCC4DA-C86D-4E3D-8FAF-A7B24D8F3950}\DynamicInfo:  03 00 00 00 0E 4E 68 3C 82 50 DD 01 C4 86 64 5A 07 56 DD 01 00 00 00 00 00 00 00 00 49 49 A2 5A 07 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{58CCC4DA-C86D-4E3D-8FAF-A7B24D8F3950}\DynamicInfo:  03 00 00 00 0E 4E 68 3C 82 50 DD 01 DE CA F7 31 54 71 DD 01 00 00 00 00 00 00 00 00 88 E1 9C 34 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{61B4D08B-1B23-4CC8-869E-CF0B7996EF5F}\DynamicInfo:  03 00 00 00 5D D7 71 3C 82 50 DD 01 49 4D B5 2D E2 55 DD 01 00 00 00 00 00 00 00 00 34 D8 C0 2D E2 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{61B4D08B-1B23-4CC8-869E-CF0B7996EF5F}\DynamicInfo:  03 00 00 00 5D D7 71 3C 82 50 DD 01 8B 35 5F 31 54 71 DD 01 00 00 00 00 00 00 00 00 84 7E CA 31 54 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 61 5B 56 4D E4 55 DD 01 00 00 00 00 00 00 00 00 E4 56 CA 4D E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 3C 01 FE 96 55 71 DD 01 00 00 00 00 2B 04 07 80 E4 56 CA 4D E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 1E 04 6A 5A 07 56 DD 01 00 00 00 00 00 00 00 00 06 AD 6D 5A 07 56 DD 01`
- … 89 more

### Persistence: Winlogon / IFEO / AppInit (2)

- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 07 00 09 00 88 0C 00 00 D2 0C 00 00 D2 0C 00 00 D2 00 00 00 01 00 0A 00 33 F3 3F 03 7F D9 00 00 C7 3E 00 00 33 07 00 00 EB 06 00 00 66 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 42 15 00 00 4C 01 00 00 12 00 00 00 89 34 2F C1 1D 56 DD 01 88 0C 00 00 00 00 00 00 01 00 00 00 88 0C 00 00 65 4A 00 00 AC 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 08 00 0A 00 1D 0E 00 00 6C 0E 00 00 6C 0E 00 00 D2 00 00 00 01 00 0B 00 33 F3 3F 03 6D DC 00 00 B5 41 00 00 04 08 00 00 6D 07 00 00 BD 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 DE 16 00 00 81 01 00 00 14 00 00 00 0D 18 97 77 53 71 DD 01 1D 0E 00 00 00 00 00 00 01 00 00 00 1D 0E 00 00 65 4A 00 00 00 00  …`

### Execution evidence: Compatibility Assistant (4)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\svchelper.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 40 9D 1B 00 F3 3A 1C 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 20 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81\336e6c683d014775b1e9fc5e9953f5ae01d240969adc652705a7ddb1ba744a81.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 C8 F1 07 00 A9 3B 02 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 22 00 00 50 BB 64 ED  …`

### Execution evidence: UserAssist / MUICache (788)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\fipurycre.rkr.rkr:  00 00 00 00 01 00 00 00 01 00 00 00 3C BC 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 20 58 BF ED 52 71 DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\NccQngn\Ybpny\Grzc\flfercbeg.rkr64.rkr:  00 00 00 00 00 00 00 00 00 00 00 00 3B 0B 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{6Q809377-6NS0-444O-8957-N3773S02200R}\7-Mvc\7mT.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 49 0E 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\336r6p683q014775o1r9sp5r9953s5nr01q240969nqp652705n7qqo1on744n81\336r6p683q014775o1r9sp5r9953s5nr01q240969nqp652705n7qqo1on744n81.rkr:  00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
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
- … 748 more

### Security: Windows Defender (7)

- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MrtCache\C:%5CWindows%5CSystemApps%5CMicrosoft.Windows.AppRep.ChxApp_cw5n1h2txyewy%5Cresources.pri\1d5acddee1afafc\a37dfe62\@{C:\Windows\SystemApps\Microsoft.Windows.AppRep.ChxApp_cw5n1h2txyewy\resources.pri? ms-resource:///resources/DisplayName}: "Windows Defender SmartScreen"`
- [Values added] `HKU\S-1-5-20\SOFTWARE\Microsoft\Windows Defender\LastKnownGoodProxy: 0x00000001`
- [Values added] `HKU\S-1-5-18\Software\Classes\Local Settings\MrtCache\C:%5CWindows%5CSystemApps%5CMicrosoft.Windows.AppRep.ChxApp_cw5n1h2txyewy%5Cresources.pri\1d5acddee1afafc\a37dfe62\@{C:\Windows\SystemApps\Microsoft.Windows.AppRep.ChxApp_cw5n1h2txyewy\resources.pri? ms-resource:///resources/DisplayName}: "Windows Defender SmartScreen"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  AA 40 88 BA 51 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  EA B1 26 20 53 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  68 99 40 B5 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  23 38 CC 50 53 71 DD 01`

### Error reporting (16)

- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1000`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1452`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7320`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3796`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1000\Terminator: "HAM"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1000\Reason: 0x00000004`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1000\CreationTime:  28 AA 90 D6 51 71 DD 01`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1452\Terminator: "HAM"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1452\Reason: 0x00000004`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1452\CreationTime:  55 D1 97 D6 51 71 DD 01`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7320\Terminator: "HAM"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7320\Reason: 0x00000004`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7320\CreationTime:  5F 3C BB BC 51 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3796\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3796\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3796\CreationTime:  FA 34 83 49 53 71 DD 01`
