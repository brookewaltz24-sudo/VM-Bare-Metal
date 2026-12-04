# Regshot comparison, filtered

| | VM | Bare metal |
|---|---|---|
| Regshot build | 1.9.0 x64 ANSI | 1.9.0 x64 Unicode |
| Shots taken | 2026/10/28 00:32:48 to 2026/10/28 00:51:49 | 2026/11/4 05:24:54 to 2026/11/4 05:59:26 |
| Total changes | 488,334 | 906 |
| Execution evidence: BAM | 110 | 34 |
| Persistence: Run / RunOnce | 0 | 0 |
| Persistence: services / drivers | 32,358 | 90 |
| Persistence: scheduled tasks | 148 | 28 |
| Persistence: Winlogon / IFEO / AppInit | 96 | 2 |
| Execution evidence: Compatibility Assistant | 5 | 5 |
| Execution evidence: UserAssist / MUICache | 65 | 46 |
| Security: Windows Defender | 6 | 9 |
| Security: Internet zones / proxy | 0 | 0 |
| Network: interfaces / DHCP | 60 | 0 |
| Error reporting | 220 | 48 |
| Input devices (DirectInput) | 0 | 0 |
| Noise | 27,376 | 661 |
| Other | 431,988 | 924 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## VM

### Lines that mention the sample (3)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  BA 27 76 39 74 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-10-28 00:35:25 UTC)
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  BA 27 76 39 74 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-10-28 00:35:25 UTC)
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 FA 00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 75 22 00 00 4E 14 78 9E  …`

### Execution evidence: BAM (110)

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
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000043`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  50 72 3B E0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  3E 0F 68 5A 73 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  0F EA 5F 89 74 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  2A BC 3B DA 73 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Apprep.ChxApp_cw5n1h2txyewy:  30 C9 9B EE B3 60 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.LockApp_cw5n1h2txyewy:  0F 0E C0 98 4D 50 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  56 45 4E 67 76 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.WindowsStore_8wekyb3d8bbwe:  F9 92 51 14 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  6E E7 5F C2 73 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  ED 1C C8 55 74 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\explorer.exe:  53 3E 4A 8F 55 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\VMware\VMware Tools\vmtoolsd.exe:  8B C4 FA 4A 51 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  40 74 08 02 75 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysreport\sysreport.exe.exe:  95 C0 2D 78 76 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  51 AD CE 6A 76 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  FD C4 E3 7F 76 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- … 70 more

### Persistence: services / drivers (32358)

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
- … 32318 more

### Persistence: scheduled tasks (148)

- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Plain\{F298A88C-A256-4708-95CC-21FD2016234E}`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Plain\{212675EA-C015-46B4-83CB-5FC4E188D5B5}`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Path: "\Microsoft\Windows\RemovalTools\MRT_ERROR_HB"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Hash:  6E 6E 3B 00 E0 B9 17 CB EB B7 29 CF 7D BD A5 C5 82 4A B2 B0 B7 47 F7 DE 2B 70 DC 04 E7 2E 22 9C`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Schema: 0x00010002`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Author: "Microsoft"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\URI: "\Microsoft\Windows\RemovalTools\MRT_ERROR_HB"`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Triggers:  17 00 00 00 00 00 00 00 00 07 09 00 00 00 1E 00 80 81 A8 D7 85 50 DD 01 00 07 0B 00 00 00 1D 00 80 81 71 C8 AB 7F DD 01 88 21 42 43 48 48 48 48 13 3C 7C 25 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\Actions:  03 00 16 00 00 00 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 66 66 00 00 00 00 36 00 00 00 43 00 3A 00 5C 00 57 00 69 00 6E 00 64 00 6F 00 77 00 73 00 5C 00 73 00 79 00 73 00 74 00 65 00 6D 00 33 00 32 00 5C 00 4D 00 52 00 54 00 2E 00 65 00 78 00 65 00 9E 00 00 00 2F 00 45 …`
- [Values deleted] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{F298A88C-A256-4708-95CC-21FD2016234E}\DynamicInfo:  03 00 00 00 55 AE E4 EE 5B 50 DD 01 77 4D 5C 4C 52 66 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Path: "\Microsoft\Windows\RemovalTools\MRT_ERROR_HB"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Hash:  CA 9B 37 BE 9B 19 92 C3 C7 12 BC 71 1D 9C FD CA 3D 6A B4 6D 69 77 89 52 2D 3A DB 03 10 5E 96 7D`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Schema: 0x00010002`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Author: "Microsoft"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\URI: "\Microsoft\Windows\RemovalTools\MRT_ERROR_HB"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 80 A8 A3 AD 9F 66 DD 01 00 07 0C 00 00 00 1B 00 80 A8 6C 9E C5 95 DD 01 88 21 42 43 48 48 48 48 72 99 23 30 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\Actions:  03 00 16 00 00 00 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 66 66 00 00 00 00 36 00 00 00 43 00 3A 00 5C 00 57 00 69 00 6E 00 64 00 6F 00 77 00 73 00 5C 00 73 00 79 00 73 00 74 00 65 00 6D 00 33 00 32 00 5C 00 4D 00 52 00 54 00 2E 00 65 00 78 00 65 00 E2 00 00 00 2F 00 45 …`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{212675EA-C015-46B4-83CB-5FC4E188D5B5}\DynamicInfo:  03 00 00 00 91 98 00 C5 75 66 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 A6 61 F5 01 75 66 DD 01 00 00 00 00 00 00 00 00 CD 22 38 02 75 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 73 B1 F3 0A 75 66 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  8D D3 14 6D B4 B0 5F EF 59 19 9A 34 1E F4 BB BA 17 CD 52 FE CE 70 D7 D8 2D A8 8C 42 E5 84 C1 A0`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Hash:  49 59 11 D6 24 A7 D2 05 14 D7 9A CA 39 C0 65 E8 79 D7 F2 F2 5C 7F 39 CF 6E 9F 61 3D 8D 1C 64 C8`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 D9 BF 4F AF 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 66 7C D6 49 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\Triggers:  17 00 00 00 00 00 00 00 00 DC 7B 4F AF 00 00 00 00 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF C0 21 42 42 48 48 48 48 1E F9 5A FC 48 48 48 48 18 00 00 00 48 48 48 48 4C 00 6F 00 63 00 61 00 6C 00 53 00 79 00 73 00 74 00 65 00 6D 00 00 00 00 00 00 00 48 48 48 48 00 48 4 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 07 C4 AD BB 73 66 DD 01 00 00 00 00 00 00 00 00 EB 58 82 CE 73 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 EF 39 95 23 76 66 DD 01 00 00 00 00 00 00 00 00 07 B9 C4 33 76 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 3A 26 FA 01 75 66 DD 01 00 00 00 00 00 00 00 10 CC BE 54 02 75 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 3A 26 FA 01 75 66 DD 01 00 00 00 00 00 00 00 00 09 E9 1D 02 75 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 29 F4 D1 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 9F FF F2 01 75 66 DD 01 00 00 00 00 00 00 00 00 9F 58 F8 03 75 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 41 20 7C EC 2F 54 DD 01 00 00 00 00 00 00 00 00 D5 E4 80 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 7D A9 17 01 75 66 DD 01 00 00 00 00 00 00 00 00 1E E3 31 01 75 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 A3 D6 0A 02 75 66 DD 01 00 00 00 00 03 40 00 80 DD 2A 05 03 75 66 DD 01`
- … 108 more

### Persistence: Winlogon / IFEO / AppInit (96)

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
- … 56 more

### Execution evidence: Compatibility Assistant (5)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 FA 00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 75 22 00 00 4E 14 78 9E  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\svchelper.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Taxes\sysmaint\sysmaint.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E 77 50 DD 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (65)

- [Values added] `HKU\.DEFAULT\Software\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\drivers\mslldp.sys,-200: "Microsoft Link-Layer Discovery Protocol"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\95np4s25pn24nno7n5n443o813n3s92s0ooop0n431r5r75764609s9214p114o3\95np4s25pn24nno7n5n443o813n3s92s0ooop0n431r5r75764609s9214p114o3.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 EF 07 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34582: "Camera Roll"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34595: "Pictures"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\SearchFolder.dll,-38271: "Update Indexer Status"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-103: "Delivery Optimization Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-104: "Delivery Optimization files are files that were previously downloaded to your computer and can be deleted if currently unused by the Delivery Optimization service."`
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
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@windows.storage.dll,-34595: "Pictures"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%SystemRoot%\system32\SearchFolder.dll,-38271: "Update Indexer Status"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-103: "Delivery Optimization Files"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\c\52C64B7E\@%systemroot%\system32\domgmt.dll,-104: "Delivery Optimization files are files that were previously downloaded to your computer and can be deleted if currently unused by the Delivery Optimization service."`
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

### Security: Windows Defender (6)

- [Values added] `HKLM\SYSTEM\ControlSet001\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\NetDiagFx\Microsoft\HostDLLs\WPPTrace\HelperClasses\netsec_dbg\Providers\{5eefebdb-e90c-423a-8abf-0241e7c5b87d}\Name: "Windows Defender Firewall Service"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderCleanup: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Cleanup"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Control\Ubpm\CriticalMaintenance_DefenderVerification: "NT Task\Microsoft\Windows\Windows Defender\Windows Defender Verification"`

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

### Error reporting (220)

- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10156`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10212`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10656`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10696`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10760`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10932`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10952`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11044`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11052`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11728`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11824`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11832`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\11916`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\12116`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1236`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1636`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1920`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2408`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2524`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2784`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3400`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3852`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4280`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4360`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4404`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4472`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4580`
- [Keys deleted] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4824`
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
- … 180 more

## Bare metal

### Lines that mention the sample (3)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  D9 F0 AD 68 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-04 05:43:24 UTC)
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  D9 F0 AD 68 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-04 05:43:24 UTC)
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 FA 00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 75 22 00 00 50 BB 64 ED  …`

### Execution evidence: BAM (34)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  B7 72 89 9F 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  E2 44 CE A2 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  98 14 1A 9E 1D 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  AB A3 76 A4 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\PickerHost.exe:  5D 34 89 8E 1E 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  39 86 F4 3A 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  D9 F0 AD 68 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  B7 72 89 9F 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  E2 44 CE A2 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  98 14 1A 9E 1D 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  AB A3 76 A4 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\PickerHost.exe:  5D 34 89 8E 1E 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  39 86 F4 3A 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  D9 F0 AD 68 1F 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000032`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  63 47 03 BF 18 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  B5 21 DD 3A 1D 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  BC DC 5A E7 18 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  D8 F3 52 90 1E 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  DD 30 1B B8 08 56 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  1D 08 2F A8 1E 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  4E 4D 03 A5 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000032`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  63 47 03 BF 18 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  B5 21 DD 3A 1D 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  BC DC 5A E7 18 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  D8 F3 52 90 1E 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  DD 30 1B B8 08 56 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  1D 08 2F A8 1E 6C DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  4E 4D 03 A5 21 6C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (90)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\ASR Writer`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\COM+ REGDB Writer`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\Registry Writer`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\Shadow Copy Optimization Writer`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\SwProvider_{b5946137-7b9f-4925-af80-51abd60b20d5}`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\VSS\Diag\VssapiPublisher`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\ASR Writer`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\COM+ REGDB Writer`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\Registry Writer`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\Shadow Copy Optimization Writer`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\SwProvider_{b5946137-7b9f-4925-af80-51abd60b20d5}`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\VSS\Diag\VssapiPublisher`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{24446830-E89C-4BFF-80C3-05A43186A5A1}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{3DEB72DC-BA5C-4660-B340-1B7DAF8547EA}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI75922\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{24446830-E89C-4BFF-80C3-05A43186A5A1}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{3DEB72DC-BA5C-4660-B340-1B7DAF8547EA}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI75922\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000002`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000003`
- … 50 more

### Persistence: scheduled tasks (28)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 BE 3D F4 31 1A 6C DD 01 00 00 00 00 2B 04 07 80 B5 92 D6 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 25 E1 AF 11 B9 4F DD 01 1A 52 5D 64 21 6C DD 01 00 00 00 00 00 00 00 00 0C EE 79 64 21 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 1B EF F3 31 1A 6C DD 01 00 00 00 00 2B 04 07 80 17 02 BA 4C E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 1D 2F BE 11 B9 4F DD 01 15 48 17 65 21 6C DD 01 00 00 00 00 00 00 00 00 21 BB 4B 65 21 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 6B 92 37 2F 1A 6C DD 01 00 00 00 00 00 00 00 00 71 4F C5 97 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 42 1F C7 63 21 6C DD 01 00 00 00 00 E0 10 07 80 71 4F C5 97 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 EA 56 7A FF FE 55 DD 01 00 00 00 00 00 00 00 00 F2 1B 7F FF FE 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 63 26 27 F9 1F 6C DD 01 00 00 00 00 00 00 00 00 A0 35 78 F9 1F 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 16 6E 9C E0 1A 6C DD 01 00 00 00 00 E7 2E 07 80 76 2F DF E0 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 E7 4D 61 86 1E 6C DD 01 00 00 00 00 8F 2F 07 80 DB 21 B7 86 1E 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 BE 3D F4 31 1A 6C DD 01 00 00 00 00 2B 04 07 80 E4 56 CA 4D E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{638672E6-20F1-499D-BFCC-9EA7935257C4}\DynamicInfo:  03 00 00 00 B1 39 74 3C 82 50 DD 01 0C EA 9E 67 21 6C DD 01 00 00 00 00 2B 04 07 80 F7 0B 5D 66 21 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 E2 AE 30 2F 1A 6C DD 01 00 00 00 00 00 00 00 00 2B BE 33 2F 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 0E EB 2B F9 1F 6C DD 01 00 00 00 00 00 00 00 00 5E C2 43 F9 1F 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 41 1A 39 2F 1A 6C DD 01 00 00 00 00 00 00 00 00 23 87 43 43 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 42 1F C7 63 21 6C DD 01 00 00 00 00 E0 10 07 80 23 87 43 43 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6F063424-E8AD-40FA-92B9-CD047EC2A92A}\DynamicInfo:  03 00 00 00 5B A5 05 3E CB 4B DD 01 BE 3D F4 31 1A 6C DD 01 00 00 00 00 2B 04 07 80 B0 44 C2 7E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6F063424-E8AD-40FA-92B9-CD047EC2A92A}\DynamicInfo:  03 00 00 00 5B A5 05 3E CB 4B DD 01 33 69 FA 66 21 6C DD 01 00 00 00 00 00 00 00 00 0B 90 01 67 21 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{73469C3A-0B60-4A11-AD8A-FC67A901B741}\DynamicInfo:  03 00 00 00 B5 87 82 3C 82 50 DD 01 31 AA 34 2F 1A 6C DD 01 00 00 00 00 2B 04 07 80 84 C0 23 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{73469C3A-0B60-4A11-AD8A-FC67A901B741}\DynamicInfo:  03 00 00 00 B5 87 82 3C 82 50 DD 01 0C EA 9E 67 21 6C DD 01 00 00 00 00 2B 04 07 80 84 C0 23 4E 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 FA 89 93 2E 1A 6C DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 42 1F C7 63 21 6C DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 7F 26 07 D6 1A 6C DD 01 00 00 00 00 00 00 00 00 E4 70 53 D6 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 42 1F C7 63 21 6C DD 01 00 00 00 00 00 00 00 00 C9 7A 45 64 21 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 4D 09 5E 6F 19 6C DD 01 00 00 00 00 00 00 00 00 D4 E1 FC 96 19 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 7D 29 73 E2 1C 6C DD 01 00 00 00 00 00 00 00 00 7B 7F C4 F8 1C 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{D9353C30-D505-4F11-8F95-55F3DDA1E214}\DynamicInfo:  03 00 00 00 9E BF BB 3C 82 50 DD 01 BE 3D F4 31 1A 6C DD 01 00 00 00 00 2B 04 07 80 7D 04 FF A3 0C 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{D9353C30-D505-4F11-8F95-55F3DDA1E214}\DynamicInfo:  03 00 00 00 9E BF BB 3C 82 50 DD 01 0C EA 9E 67 21 6C DD 01 00 00 00 00 2B 04 07 80 7D 04 FF A3 0C 56 DD 01`

### Persistence: Winlogon / IFEO / AppInit (2)

- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 07 00 09 00 88 0C 00 00 D2 0C 00 00 D2 0C 00 00 D2 00 00 00 01 00 0A 00 33 F3 3F 03 7F D9 00 00 C7 3E 00 00 33 07 00 00 EB 06 00 00 66 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 42 15 00 00 4C 01 00 00 12 00 00 00 89 34 2F C1 1D 56 DD 01 88 0C 00 00 00 00 00 00 01 00 00 00 88 0C 00 00 65 4A 00 00 AC 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 08 00 0A 00 49 0E 00 00 93 0E 00 00 93 0E 00 00 D2 00 00 00 01 00 0B 00 33 F3 3F 03 A0 E0 00 00 E8 45 00 00 D8 07 00 00 7A 07 00 00 82 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 DA 18 00 00 69 01 00 00 15 00 00 00 A4 A3 0E FC 1C 6C DD 01 49 0E 00 00 00 00 00 00 01 00 00 00 49 0E 00 00 65 4A 00 00 00 00  …`

### Execution evidence: Compatibility Assistant (5)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport\netreport.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3\95ac4f25ca24aab7a5a443b813a3f92f0bbbc0a431e5e75764609f9214c114b3.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 FA 00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 75 22 00 00 50 BB 64 ED  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\sysreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 28 F7 40 00 08 48 41 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\sysreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 28 F7 40 00 08 48 41 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (46)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\NccQngn\Ybpny\Grzc\flfercbeg.rkr64.rkr:  00 00 00 00 00 00 00 00 00 00 00 00 D5 0E 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\argercbeg\argercbeg.rkr:  00 00 00 00 00 00 00 00 02 00 00 00 9E 46 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{6Q809377-6NS0-444O-8957-N3773S02200R}\7-Mvc\7mT.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 BC 0D 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\95np4s25pn24nno7n5n443o813n3s92s0ooop0n431r5r75764609s9214p114o3\95np4s25pn24nno7n5n443o813n3s92s0ooop0n431r5r75764609s9214p114o3.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 4A 0B 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@C:\Windows\system32\cabview.dll,-20: "Cabinet File"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\wsdapi.dll,-200: "Trusted Devices"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@C:\Windows\SysWOW64\AppxPackaging.dll,-1001: "Trusted Packaged App Installation Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\SessEnv.dll,-101: "Remote Desktop"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\CertCA.dll,-304: "Endorsement Key Trusted Root Certification Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\CertCA.dll,-305: "Endorsement Key Intermediate Certification Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\FirewallControlPanel.dll,-1: "Windows Defender Firewall"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\users\<user>\documents\support\netreport\netreport.exe.FriendlyAppName: "netreport"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Windows\system32\windows.storage.dll.FriendlyAppName: "Microsoft WinRT Storage API"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Windows\system32\windows.storage.dll.ApplicationCompany: "Microsoft Corporation"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@C:\Windows\system32\cabview.dll,-20: "Cabinet File"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\wsdapi.dll,-200: "Trusted Devices"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@C:\Windows\SysWOW64\AppxPackaging.dll,-1001: "Trusted Packaged App Installation Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\SessEnv.dll,-101: "Remote Desktop"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\CertCA.dll,-304: "Endorsement Key Trusted Root Certification Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\CertCA.dll,-305: "Endorsement Key Intermediate Certification Authorities"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\FirewallControlPanel.dll,-1: "Windows Defender Firewall"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\users\<user>\documents\support\netreport\netreport.exe.FriendlyAppName: "netreport"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Windows\system32\windows.storage.dll.FriendlyAppName: "Microsoft WinRT Storage API"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Windows\system32\windows.storage.dll.ApplicationCompany: "Microsoft Corporation"`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\HRZR_PGYFRFFVBA:  00 00 00 00 94 00 00 00 D0 00 00 00 13 4F 4D 00 24 00 00 00 28 00 00 00 AB 48 1B 00 4D 00 69 00 63 00 72 00 6F 00 73 00 6F 00 66 00 74 00 2E 00 57 00 69 00 6E 00 64 00 6F 00 77 00 73 00 2E 00 45 00 78 00 70 00 6C 00 6F 00 72 00 65 00 72 00 00 00 00 00 00 00 00 00 00 00 0 …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\HRZR_PGYFRFFVBA:  00 00 00 00 9B 00 00 00 02 01 00 00 0E 50 60 00 24 00 00 00 36 00 00 00 E2 07 20 00 4D 00 69 00 63 00 72 00 6F 00 73 00 6F 00 66 00 74 00 2E 00 57 00 69 00 6E 00 64 00 6F 00 77 00 73 00 2E 00 45 00 78 00 70 00 6C 00 6F 00 72 00 65 00 72 00 00 00 00 00 00 00 00 00 00 00 0 …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.Frnepu_pj5a1u2gklrjl!PbegnanHV:  00 00 00 00 00 00 00 00 04 00 00 00 B7 7B 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.Frnepu_pj5a1u2gklrjl!PbegnanHV:  00 00 00 00 00 00 00 00 05 00 00 00 06 AD 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.NhgbTrarengrq.{923QQ477-5846-686O-N659-0SPPQ73851N8}:  00 00 00 00 00 00 00 00 02 00 00 00 4E 13 02 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.NhgbTrarengrq.{923QQ477-5846-686O-N659-0SPPQ73851N8}:  00 00 00 00 00 00 00 00 10 00 00 00 60 80 05 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.Rkcybere:  00 00 00 00 24 00 00 00 28 00 00 00 AB 48 1B 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF A0 94 0A C6 18 6C DD 01 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.Rkcybere:  00 00 00 00 24 00 00 00 36 00 00 00 E2 07 20 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF A0 94 0A C6 18 6C DD 01 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\jvaqbjf.vzzrefvirpbagebycnary_pj5a1u2gklrjl!zvpebfbsg.jvaqbjf.vzzrefvirpbagebycnary:  00 00 00 00 03 00 00 00 04 00 00 00 4C 24 01 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF A0 AC 3F 85 09 56 DD 01 …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\jvaqbjf.vzzrefvirpbagebycnary_pj5a1u2gklrjl!zvpebfbsg.jvaqbjf.vzzrefvirpbagebycnary:  00 00 00 00 04 00 00 00 05 00 00 00 1C 41 01 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF E0 A4 0B 83 1E 6C DD 01 …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.FrpUrnyguHV_pj5a1u2gklrjl!FrpUrnyguHV:  00 00 00 00 01 00 00 00 01 00 00 00 51 3E 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF A0 9E 29 96 08 56 DD 01 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\Zvpebfbsg.Jvaqbjf.FrpUrnyguHV_pj5a1u2gklrjl!FrpUrnyguHV:  00 00 00 00 02 00 00 00 02 00 00 00 EF 77 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 90 07 C3 86 1E 6C DD 01 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{1NP14R77-02R7-4R5Q-O744-2RO1NR5198O7}\JvaqbjfCbjreFuryy\i1.0\cbjrefuryy.rkr:  00 00 00 00 02 00 00 00 02 00 00 00 CF 5D 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 80 43 C4 7A 09 56 DD 01 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{1NP14R77-02R7-4R5Q-O744-2RO1NR5198O7}\JvaqbjfCbjreFuryy\i1.0\cbjrefuryy.rkr:  00 00 00 00 06 00 00 00 10 00 00 00 89 F4 08 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF A0 E1 A1 8D 21 6C DD 01 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\flfercbeg.rkr.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 40 60 93 A0 1C 6C DD 01 00 00 00 00`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\flfercbeg.rkr.rkr:  00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF E0 DD 4B 1F 1D 6C DD 01 00 00 00 00`
- … 6 more

### Security: Windows Defender (9)

- [Values added] `HKLM\SOFTWARE\Microsoft\Windows Defender\Exclusions\Paths\C:\Users\<user>\Documents: 0x00000000`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastExclusionsHeartbeatReportTime:  51 5F 18 9F 08 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastExclusionsHeartbeatReportTime:  AC 79 08 8F 1E 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  55 97 4F 86 E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  99 9E 0C EF 1C 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  70 C0 DB 23 1A 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  47 F1 1B EF 1C 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  E5 68 58 8F 1C 6C DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  21 79 08 8F 1E 6C DD 01`

### Error reporting (48)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1272`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1716`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2024`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2360`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3572`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4400`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\480`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5276`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6248`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6808`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6892`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7452`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1272\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1272\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1272\CreationTime:  B5 21 DD 3A 1D 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1716\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1716\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1716\CreationTime:  8D 9B E7 1E 1E 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2024\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2024\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2024\CreationTime:  93 0A 9D EE 1C 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2360\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2360\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2360\CreationTime:  42 4A 99 8C 21 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3572\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3572\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3572\CreationTime:  44 83 B6 11 1D 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4400\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4400\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4400\CreationTime:  E4 5E BA 8F 1E 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\480\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\480\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\480\CreationTime:  D2 75 21 EE 1C 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5276\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5276\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5276\CreationTime:  D8 F3 52 90 1E 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6248\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6248\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6248\CreationTime:  5B 4B B9 B3 1D 6C DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6808\Terminator: "HAM"`
- … 8 more
