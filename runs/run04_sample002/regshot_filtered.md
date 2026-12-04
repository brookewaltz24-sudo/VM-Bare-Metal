# Regshot comparison, filtered

| | VM | Bare metal |
|---|---|---|
| Regshot build | 1.9.0 x64 ANSI | 1.9.0 x64 Unicode |
| Shots taken | 2026/11/3 20:16:18 to 2026/11/3 20:32:27 | 2026/11/9 20:05:53 to 2026/11/9 20:48:35 |
| Total changes | 169,851 | 45,854 |
| Execution evidence: BAM | 28 | 48 |
| Persistence: Run / RunOnce | 0 | 0 |
| Persistence: services / drivers | 972 | 62 |
| Persistence: scheduled tasks | 144 | 12 |
| Persistence: Winlogon / IFEO / AppInit | 32 | 0 |
| Execution evidence: Compatibility Assistant | 1 | 6 |
| Execution evidence: UserAssist / MUICache | 630 | 684 |
| Security: Windows Defender | 16 | 5 |
| Security: Internet zones / proxy | 0 | 0 |
| Network: interfaces / DHCP | 8 | 0 |
| Error reporting | 62 | 16 |
| Input devices (DirectInput) | 25 | 26 |
| Noise | 9,598 | 942 |
| Other | 171,764 | 44,382 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## VM

### Lines that mention the sample (14)

- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  09 61 58 6F D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-03 20:32:24 UTC)
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  09 61 58 6F D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-03 20:32:24 UTC)
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\FeatureUsage\AppSwitched\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe: 0x00000003`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\FeatureUsage\ShowJumpView\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe: 0x00000001`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F6 36 02 24 95 37 02 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper:  00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe.FriendlyAppName: "EnableLoopback"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe.ApplicationCompany: "Progress Software Corporation"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe.FriendlyAppName: "EnableLoopback"`
- [Values added] `HKU\S-1-5-21-<sid>-1001_Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe.ApplicationCompany: "Progress Software Corporation"`

### Execution evidence: BAM (28)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  4A 51 9B 65 D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  09 61 58 6F D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  4A 51 9B 65 D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  09 61 58 6F D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000039`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003B`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  E1 A8 99 9F 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  12 70 4F 52 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  B0 48 FC 21 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  F0 03 52 BD D1 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  B2 E9 19 A0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  BA AF 49 63 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  F7 30 0B 2A D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  8A 77 18 4C D1 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  48 A8 99 28 D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  AD 08 0C 56 D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000039`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000003B`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  E1 A8 99 9F 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy:  12 70 4F 52 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  B0 48 FC 21 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  F0 03 52 BD D1 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  B2 E9 19 A0 55 66 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.MicrosoftOfficeHub_8wekyb3d8bbwe:  BA AF 49 63 D0 6B DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  F7 30 0B 2A D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\dllhost.exe:  8A 77 18 4C D1 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  48 A8 99 28 D0 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  AD 08 0C 56 D2 6B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (972)

- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters`
- [Keys deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\USBSTOR\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WpdUpFltr\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WUDFWpdFs\Enum`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl820ef83e`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl820ef83e\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\MpKsl820ef83e\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\USBSTOR\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WpdUpFltr\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WUDFWpdFs\Enum`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl820ef83e`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl820ef83e\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl820ef83e\Parameters\Wdf`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Type: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Start: 0x00000003`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\ErrorControl: 0x00000000`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\ImagePath: "\??\C:\ProgramData\Microsoft\Windows Defender\Definition Updates\{18A947FB-A29A-45C8-8D88-1A105B6153B3}\MpKslDrv.sys"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Version: "1.1.26080.64012"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\DeviceName: "MpKsl70a4ffdf"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\AllowedProcessName: "\Device\HarddiskVolume2\Program Files\Windows Defender\MsMpEng.exe"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMinorVersion: 0x0000000F`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\RestrictedServices\Configurable\System\f1b7f3fa-9542-4e41-99b8-fa09c2776bac: "v2.30|Action=Block|Active=TRUE|Dir=In|App=%ProgramFiles%\Windows Defender\MsMpEng.exe|Svc=WinDefend|Name=Inbound service restriction rule for WinDefend|Desc=Block all inbound traffic to service WinDefend|"`
- [Values deleted] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\RestrictedServices\Configurable\System\{310E762C-EDE7-40EB-8502-BE410CBAAE2B}: "v2.30|Action=Allow|Active=TRUE|Dir=Out|Protocol=6|App=%ProgramFiles%\Windows Defender\MsMpEng.exe|Svc=WinDefend|Name=WinDefend Outbound for TCP|"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Type: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Start: 0x00000003`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\ErrorControl: 0x00000000`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\ImagePath: "\??\C:\ProgramData\Microsoft\Windows Defender\Definition Updates\{18A947FB-A29A-45C8-8D88-1A105B6153B3}\MpKslDrv.sys"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Version: "1.1.26080.64012"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\DeviceName: "MpKsl70a4ffdf"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\AllowedProcessName: "\Device\HarddiskVolume2\Program Files\Windows Defender\MsMpEng.exe"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\MpKsl70a4ffdf\Parameters\Wdf\WdfMinorVersion: 0x0000000F`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\RestrictedServices\Configurable\System\f1b7f3fa-9542-4e41-99b8-fa09c2776bac: "v2.30|Action=Block|Active=TRUE|Dir=In|App=%ProgramFiles%\Windows Defender\MsMpEng.exe|Svc=WinDefend|Name=Inbound service restriction rule for WinDefend|Desc=Block all inbound traffic to service WinDefend|"`
- [Values deleted] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\RestrictedServices\Configurable\System\{310E762C-EDE7-40EB-8502-BE410CBAAE2B}: "v2.30|Action=Allow|Active=TRUE|Dir=Out|Protocol=6|App=%ProgramFiles%\Windows Defender\MsMpEng.exe|Svc=WinDefend|Name=WinDefend Outbound for TCP|"`
- … 932 more

### Persistence: scheduled tasks (144)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{00446CF1-8668-472D-BEDD-D0BB88DBA009}\DynamicInfo:  03 00 00 00 83 E8 7E AD 68 4C DD 01 EE AB A8 02 D1 6B DD 01 00 00 00 00 00 00 00 00 57 56 8F 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{02E4B231-AAA2-4E31-8ADA-DE8A5292D789}\DynamicInfo:  03 00 00 00 77 AB CF D1 75 4F DD 01 CC 42 63 49 4A 66 DD 01 00 00 00 00 00 00 00 00 CE 8A 82 72 4A 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{02E4B231-AAA2-4E31-8ADA-DE8A5292D789}\DynamicInfo:  03 00 00 00 77 AB CF D1 75 4F DD 01 42 0E AB 02 D1 6B DD 01 00 00 00 00 00 00 00 00 0E AA 83 27 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{051DF697-AF10-4DB6-9B93-E1A4E35F00F7}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 29 25 C4 30 D2 6B DD 01 00 00 00 00 00 00 00 00 2A BC 1E 31 D2 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 8D 38 D8 2A D0 6B DD 01 00 00 00 00 CF 04 07 80 EC 0C 0F 2B D0 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{05DA2F2A-3ABF-4B27-B38B-743243C50856}\DynamicInfo:  03 00 00 00 04 AF F7 C5 F3 50 DD 01 57 56 8F 03 D1 6B DD 01 00 00 00 00 CF 04 07 80 53 86 33 05 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{077333D6-06BA-4EA4-BDF4-1CD1439558F2}\DynamicInfo:  03 00 00 00 83 28 15 83 9F 4B DD 01 42 0E AB 02 D1 6B DD 01 00 00 00 00 00 00 00 10 88 CB A4 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{082F4875-D88C-40EA-8706-87480962C446}\DynamicInfo:  03 00 00 00 83 A8 41 2E 0D 4A DD 01 42 0E AB 02 D1 6B DD 01 00 00 00 00 00 00 00 00 B2 BE BB 02 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 29 F4 D1 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0DF4E8BE-6ED5-462C-9A1F-030F2F215505}\DynamicInfo:  03 00 00 00 26 F4 FA 56 8D 4F DD 01 EE AB A8 02 D1 6B DD 01 00 00 00 00 00 00 00 00 2B 67 C1 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0EDEA23A-3DEC-41C3-B03E-BC7A3356D6BC}\DynamicInfo:  03 00 00 00 E9 4D 09 57 8D 4F DD 01 23 58 22 21 D0 6B DD 01 00 00 00 00 00 00 00 00 F4 43 45 22 D0 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{0EDEA23A-3DEC-41C3-B03E-BC7A3356D6BC}\DynamicInfo:  03 00 00 00 E9 4D 09 57 8D 4F DD 01 76 A4 28 5F D1 6B DD 01 00 00 00 00 00 00 00 00 2F CB 2F 5F D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 41 20 7C EC 2F 54 DD 01 00 00 00 00 00 00 00 00 D5 E4 80 EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{117E2D01-1275-4560-90E9-A34BB4EE69A3}\DynamicInfo:  03 00 00 00 E7 3F 28 57 8D 4F DD 01 F6 5F 9A 02 D1 6B DD 01 00 00 00 00 00 00 00 00 C8 22 9F 02 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{12DF3F8A-9612-48CA-AE38-2818FA70CA73}\DynamicInfo:  03 00 00 00 81 A6 83 AD 68 4C DD 01 6E 35 B2 02 D1 6B DD 01 00 00 00 00 03 40 00 80 2B 67 C1 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 00 00 00 00 9C 67 06 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{1FDAEDB1-C8AA-43FA-B046-3CDDDA12661E}\DynamicInfo:  03 00 00 00 25 06 2D 57 8D 4F DD 01 F6 5F 9A 02 D1 6B DD 01 00 00 00 00 00 00 00 00 E5 C9 C3 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 08 E8 AA ED 2F 54 DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{20546688-8F7B-4B82-8429-7E7E4F537E96}\DynamicInfo:  03 00 00 00 DC 6A 2F 57 8D 4F DD 01 CE B6 B9 31 D2 6B DD 01 00 00 00 00 00 00 00 00 7C 95 33 46 D2 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{26AED281-6E3E-4882-AC08-246451AB5A1F}\DynamicInfo:  03 00 00 00 E8 F9 B9 82 9C 4B DD 01 10 A3 D0 46 D2 6B DD 01 00 00 00 00 2B 04 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  EC 3B 8E 01 0A 2D 4C 27 5A A5 5B 07 C7 79 0C 0F 84 5C 1E 57 72 10 57 9C 64 B6 58 8E 16 3C 16 AE`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Hash:  60 CE 02 6B 6E 2A EC DC 6D E0 3D AD 47 57 C0 38 BD DB 00 5A EB 42 35 F9 6C A7 AC 5A 98 EF 67 B5`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0A 00 00 00 1C 00 00 E8 64 25 1F 67 DD 01 00 07 0A 00 00 00 1C 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 A1 E6 72 7D 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2DFC28A5-3035-4555-A9E6-CE6D44EB1DB3}\Triggers:  17 00 00 00 00 00 00 00 00 07 0B 00 00 00 04 00 80 C4 78 30 99 6C DD 01 00 07 0B 00 00 00 04 00 FF FF FF FF FF FF FF FF 48 21 C2 02 48 48 48 48 13 F2 F7 54 48 48 48 48 1E 00 00 00 48 48 48 48 4E 00 65 00 74 00 77 00 6F 00 72 00 6B 00 53 00 65 00 72 00 76 00 69 00 63 00 65 00 00 00 48 48 00 00 0 …`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 C2 80 9D EC 2F 54 DD 01 00 00 00 00 00 00 00 00 DF 1C BA EC 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{2EE7F450-D2B6-4D5E-AFE0-A8699149E79E}\DynamicInfo:  03 00 00 00 75 38 CF 2C C4 4E DD 01 6E 35 B2 02 D1 6B DD 01 00 00 00 00 00 00 00 00 5E 1D FC 02 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 D5 E4 80 EC 2F 54 DD 01 00 00 00 00 2B 04 07 80 C1 03 92 BE 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{372742E7-C000-404D-95A4-5538D1E60728}\DynamicInfo:  03 00 00 00 6A 17 D3 D1 75 4F DD 01 61 C9 05 5E D1 6B DD 01 00 00 00 00 00 00 00 00 39 A0 34 76 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3B775E6A-8B77-4F99-BD90-67CA41034D6E}\DynamicInfo:  03 00 00 00 0E 26 BC DD F3 50 DD 01 91 F5 1F 21 D0 6B DD 01 00 00 00 00 09 20 09 80 5A 03 A2 23 D0 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3B775E6A-8B77-4F99-BD90-67CA41034D6E}\DynamicInfo:  03 00 00 00 0E 26 BC DD F3 50 DD 01 A7 ED 3F 0A D2 6B DD 01 00 00 00 00 09 20 09 80 44 8F 4C 0A D2 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 18 E3 9F EC 2F 54 DD 01 00 00 00 00 00 00 00 00 CB A2 01 ED 2F 54 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{3D363385-64B8-4207-AC46-3EE180DD87F2}\DynamicInfo:  03 00 00 00 6D 2A 53 57 8D 4F DD 01 79 97 B4 02 D1 6B DD 01 00 00 00 00 00 00 00 00 E8 A6 05 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 18 EE E5 EB 2F 54 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{45C46B38-40B2-49A0-BA76-B68964180ACD}\DynamicInfo:  03 00 00 00 A1 2E FF CA F3 50 DD 01 7E F0 2D 30 D2 6B DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- … 104 more

### Persistence: Winlogon / IFEO / AppInit (32)

- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs`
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
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@handler:  72 00 65 00 67 00 6B 00 65 00 79 00 28 00 27 00 48 00 4B 00 45 00 59 00 5F 00 4C 00 4F 00 43 00 41 00 4C 00 5F 00 4D 00 41 00 43 00 48 00 49 00 4E 00 45 00 5C 00 53 00 4F 00 46 00 54 00 57 00 4 …`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@legacyType:  52 00 45 00 47 00 5F 00 44 00 57 00 4F 00 52 00 44 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@scope:  61 00 6C 00 6C 00 55 00 73 00 65 00 72 00 73 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.5915&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@subScope:  6D 00 61 00 63 00 68 00 69 00 6E 00 65 00 49 00 6E 00 64 00 65 00 70 00 65 00 6E 00 64 00 65 00 6E 00 74 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@xsd:type:  78 00 73 00 64 00 3A 00 73 00 74 00 72 00 69 00 6E 00 67 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@_type:  0C 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@default:  00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@handler:  72 00 65 00 67 00 6B 00 65 00 79 00 28 00 27 00 48 00 4B 00 45 00 59 00 5F 00 4C 00 4F 00 43 00 41 00 4C 00 5F 00 4D 00 41 00 43 00 48 00 49 00 4E 00 45 00 5C 00 53 00 4F 00 46 00 54 00 57 00 41 00 …`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@legacyType:  52 00 45 00 47 00 5F 00 53 00 5A 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@scope:  61 00 6C 00 6C 00 55 00 73 00 65 00 72 00 73 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\AppInit_DLLs\@subScope:  6D 00 61 00 63 00 68 00 69 00 6E 00 65 00 49 00 6E 00 64 00 65 00 70 00 65 00 6E 00 64 00 65 00 6E 00 74 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@xsd:type:  78 00 73 00 64 00 3A 00 75 00 6E 00 73 00 69 00 67 00 6E 00 65 00 64 00 49 00 6E 00 74 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@_type:  05 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@default:  00 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@handler:  72 00 65 00 67 00 6B 00 65 00 79 00 28 00 27 00 48 00 4B 00 45 00 59 00 5F 00 4C 00 4F 00 43 00 41 00 4C 00 5F 00 4D 00 41 00 43 00 48 00 49 00 4E 00 45 00 5C 00 53 00 4F 00 46 00 54 00 57 00 4 …`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@legacyType:  52 00 45 00 47 00 5F 00 44 00 57 00 4F 00 52 00 44 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@scope:  61 00 6C 00 6C 00 55 00 73 00 65 00 72 00 73 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-Kernel32?version=10.0.19041.6456&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\elements\LoadAppInit_DLLs\@subScope:  6D 00 61 00 63 00 68 00 69 00 6E 00 65 00 49 00 6E 00 64 00 65 00 70 00 65 00 6E 00 64 00 65 00 6E 00 74 00 00 00`

### Execution evidence: Compatibility Assistant (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F6 36 02 24 95 37 02 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 4E 14 78 9E  …`

### Execution evidence: UserAssist / MUICache (630)

- [Keys deleted] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\a`
- [Keys deleted] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\a\52C64B7E`
- [Keys added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\c`
- [Keys added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\c\52C64B7E`
- [Values deleted] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\a\52C64B7E\@\Windows\System32\DusmSvc.dll,-301: "Mobile hotspot"`
- [Values deleted] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\a\52C64B7E\@\Windows\System32\DusmSvc.dll,-302: "Lexicon update"`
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
- … 590 more

### Security: Windows Defender (16)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastRtpAndScanConfigsCollectedInHeartbeatTime:  60 22 BB 7B 8D 4F DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastRtpAndScanConfigsCollectedInHeartbeatTime:  47 17 1B 04 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastHeartbeatReportTime:  B8 36 F8 1D 4A 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastHeartbeatReportTime:  E2 85 E7 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\ScansSinceLastRecap: 0x00000000`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\ScansSinceLastRecap: 0x00000001`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastScanRun:  5B 5F 36 77 58 50 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastScanRun:  A6 69 29 03 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanID: "{3010286B-7F96-4C98-A102-2D144DAAA3BD}"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanID: "{FD0FC26A-61D3-46C4-A1D9-40750E57F68C}"`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanResourceCount:  0B 7A 05 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastQuickScanResourceCount:  BA 10 07 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  89 71 B9 BC 54 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  9A 6D B0 86 D1 6B DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  A6 FA 9C 6E 85 66 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  22 21 3C 7D D1 6B DD 01`

### Network: interfaces / DHCP (8)

- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled`
- [Keys added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:type:  78 00 73 00 64 00 3A 00 62 00 6F 00 6F 00 6C 00 65 00 61 00 6E 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@_type:  0B 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=amd64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:minOccurs:  00 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:type:  78 00 73 00 64 00 3A 00 62 00 6F 00 6F 00 6C 00 65 00 61 00 6E 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@_type:  0B 00 00 00`
- [Values added] `HKLM\Schema\wcm://Microsoft-Windows-TCPIP?version=10.0.19041.3636&language=neutral&processorArchitecture=wow64&publicKeyToken=31bf3856ad364e35&versionScope=nonSxS&scope=allUsers\metadata\complexTypes\IpSettingsType\DhcpEnabled\@xsd:minOccurs:  00 00 00 00`

### Error reporting (62)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10144`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10608`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1076`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2128`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2844`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3500`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4296`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4696`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4780`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5724`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6420`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6784`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6800`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7248`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8040`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10144\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10144\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10144\CreationTime:  D0 C7 1D 6D D1 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10608\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10608\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\10608\CreationTime:  1F BA C8 4F D0 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1076\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1076\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1076\CreationTime:  95 65 73 49 D1 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2128\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2128\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2128\CreationTime:  BC B0 52 06 D2 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2844\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2844\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2844\CreationTime:  4D A5 53 57 D1 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3500\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3500\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3500\CreationTime:  EF B8 D4 47 D0 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4296\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4296\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4296\CreationTime:  30 9F 6B 83 D1 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4696\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4696\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4696\CreationTime:  C0 CD F9 48 D1 6B DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\4780\Terminator: "HAM"`
- … 22 more

### Input devices (DirectInput) (25)

- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration\0`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\DeviceInstances`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration\0`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\DeviceInstances`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0\Type`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\DeviceInstances`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper:  00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Version:  00 08 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\MostRecentStart:  7D B8 D3 6C D0 6B DD 01`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration\0\GUID:  10 5A 53 9C 80 D7 F1 11 80 01 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration\0\GUID:  00 86 5A 9C 80 D7 F1 11 80 03 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0\GUID:  10 CB 55 9C 80 D7 F1 11 80 02 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\DeviceInstances\7&327DA504&0&0001:  02`

## Bare metal

### Lines that mention the sample (9)

- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  7B 7F F8 81 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-09 20:32:58 UTC)
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  7B 7F F8 81 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00` (last run 2026-11-09 20:32:58 UTC)
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\FeatureUsage\AppSwitched\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe: 0x00000001`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F6 36 02 24 95 37 02 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper:  00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600"`

### Execution evidence: BAM (48)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  90 CB 1A FF 85 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  B2 C1 08 24 86 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  6B FB 51 24 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\PickerHost.exe:  81 CF D8 D3 86 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  AE DF A2 95 88 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\notepad.exe:  22 55 89 36 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  1F 29 0C 74 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  7B 7F F8 81 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  90 CB 1A FF 85 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  B2 C1 08 24 86 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\Taskmgr.exe:  6B FB 51 24 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\PickerHost.exe:  81 CF D8 D3 86 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\netreport\netreport.exe:  AE DF A2 95 88 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\notepad.exe:  22 55 89 36 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  1F 29 0C 74 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  7B 7F F8 81 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000002E`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000049`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  63 45 1C D3 0F 6F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  FA D7 33 39 86 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  2B A1 81 DF 0F 6F DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  C0 C0 47 5D 87 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  FB 2C A1 52 5A 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  DF AE C1 FF 85 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  8D 71 AD DE 0F 6F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\windows.immersivecontrolpanel_cw5n1h2txyewy:  17 28 ED 5C 87 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  DD 30 1B B8 08 56 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy:  5A D8 79 ED 86 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  4F 93 03 7C 89 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\ApplicationFrameHost.exe:  9A FC 97 DE 0F 6F DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\ApplicationFrameHost.exe:  C1 9E E3 5C 87 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x0000002E`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000049`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  63 45 1C D3 0F 6F DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  FA D7 33 39 86 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  2B A1 81 DF 0F 6F DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  C0 C0 47 5D 87 70 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  FB 2C A1 52 5A 6E DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\MicrosoftWindows.Client.CBS_cw5n1h2txyewy:  DF AE C1 FF 85 70 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- … 8 more

### Persistence: services / drivers (62)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{7AA88C52-D239-4B6C-9521-9740A96CD4AE}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{0154414A-33BA-40AB-9C9C-1B84C4D706E3}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI45442\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{7AA88C52-D239-4B6C-9521-9740A96CD4AE}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{0154414A-33BA-40AB-9C9C-1B84C4D706E3}C:\users\<user>\documents\support\netreport\netreport.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport\netreport.exe|Name=netreport.exe|Desc=netreport.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI45442\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000002`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\BITS\Start: 0x00000003`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000E4`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch\Epoch: 0x000000EC`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x0000000F`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Epoch2\Epoch: 0x00000010`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: ""`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\NameServer: "10.151.4.2"`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF1AE97`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF22BB5`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF3A8D7`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF425F5`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF52487`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF5A1A5`
- … 22 more

### Persistence: scheduled tasks (12)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 54 BC 8E 5A 11 6F DD 01 00 00 00 00 E0 10 07 80 E3 01 56 B9 58 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 6F AC 20 7E 8B 70 DD 01 00 00 00 00 E0 10 07 80 E3 01 56 B9 58 6E DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 44 80 70 A0 40 70 DD 01 00 00 00 00 E7 2E 07 80 BF 0B 4C A5 40 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{4F2030CE-BA8E-4122-B9A8-29AA5858973E}\DynamicInfo:  03 00 00 00 BB 9D 57 3C 82 50 DD 01 49 22 0D C8 86 70 DD 01 00 00 00 00 8F 2F 07 80 34 81 4D C8 86 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 2C 39 6D F1 F9 6F DD 01 00 00 00 00 00 00 00 00 5B 6B 11 F5 F9 6F DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 6F AC 20 7E 8B 70 DD 01 00 00 00 00 E0 10 07 80 5B 6B 11 F5 F9 6F DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 54 BC 8E 5A 11 6F DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 6F AC 20 7E 8B 70 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 EF 04 13 A8 EC 6F DD 01 00 00 00 00 00 00 00 00 B0 88 61 A8 EC 6F DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 3F 31 21 7E 8B 70 DD 01 00 00 00 00 00 00 00 00 5A E7 9F 7E 8B 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 29 13 CC 0F 80 70 DD 01 00 00 00 00 00 00 00 00 60 3A D3 0F 80 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{8CF8F9B4-2A3F-4864-B888-37A4B26836F6}\DynamicInfo:  03 00 00 00 16 DE 5D 3D 82 50 DD 01 68 D1 90 71 88 70 DD 01 00 00 00 00 00 00 00 00 4F F8 97 71 88 70 DD 01`

### Execution evidence: Compatibility Assistant (6)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\svchelper.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 40 9D 1B 00 F3 3A 1C 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 20 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport\netreport.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 05 00 00 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74\68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 F6 36 02 24 95 37 02 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 90 87 32 00 30 C1 32 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 10 00 00 00 00 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 90 87 32 00 30 C1 32 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 50 00 00 00 00 00 00 00 00 00 00 10 00 00 00 00 00  …`

### Execution evidence: UserAssist / MUICache (684)

- [Keys added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1`
- [Keys added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\ci.dll,-100: "Isolated User Mode (IUM)"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\ci.dll,-101: "Enclave"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\dnsapi.dll,-103: "Domain Name System (DNS) Server Trust"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\fveui.dll,-843: "BitLocker Drive Encryption"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\fveui.dll,-844: "BitLocker Data Recovery Agent"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\wuaueng.dll,-400: "Windows Update"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\WindowsPowerShell\v1.0\powershell.exe,-124: "Document Encryption"`
- [Values added] `HKU\S-1-5-19\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\NgcRecovery.dll,-100: "Windows Hello Recovery Key Encryption"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\fipurycre.rkr.rkr:  00 00 00 00 01 00 00 00 02 00 00 00 CE D0 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 20 A7 91 DB 85 70 DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\argercbeg\argercbeg.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 8B 44 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{6Q809377-6NS0-444O-8957-N3773S02200R}\7-Mvc\7mT.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 EB 0D 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\68377n15s72r65onr234933695s920776nr9438n166p628ns62r32452nq7no74\68377n15s72r65onr234933695s920776nr9438n166p628ns62r32452nq7no74.rkr:  00 00 00 00 01 00 00 00 01 00 00 00 C9 10 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%windir%\system32\bisrv.dll,-101: "Windows infrastructure service that controls which background tasks can run on the system."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\browser.dll,-101: "Maintains an updated list of computers on the network and supplies this list to computers designated as browsers. If this service is stopped, this list will not be updated or maintained. If this service is disabled, any services that explicitly depend on it will fail to start."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\BTAGService.dll,-102: "Service supporting the audio gateway role of the Bluetooth Handsfree Profile."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\system32\BthAvctpSvc.dll,-102: "This is Audio Video Control Transport Protocol service"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-101: "Identifies an application and enforces software restriction policies."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%SystemRoot%\System32\bthserv.dll,-102: "The Bluetooth service supports discovery and association of remote Bluetooth devices.  Stopping or disabling this service may cause already installed Bluetooth devices to fail to operate properly and prevent new devices from being discovered or associated."`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Classes\Local Settings\MuiCache\1\52C64B7E\@%systemroot%\system32\srpapi.dll,-103: "Identifies files created by authorized installers."`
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
- … 644 more

### Security: Windows Defender (5)

- [Values added] `HKLM\SOFTWARE\Microsoft\Windows Defender\Exclusions\Paths\C:\Users\<user>\Documents: 0x00000000`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastExclusionsHeartbeatReportTime:  51 5F 18 9F 08 56 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\LastExclusionsHeartbeatReportTime:  8A 15 3E D4 86 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  02 55 4A 9A 85 70 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  3F 3E 0C BE 88 70 DD 01`

### Error reporting (16)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6328`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6560`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7068`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8124`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6328\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6328\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6328\CreationTime:  3D 2D A0 D5 86 70 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6560\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6560\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\6560\CreationTime:  5C B8 EB FF 85 70 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7068\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7068\Reason: 0x00000000`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\7068\CreationTime:  91 EC 99 D4 86 70 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8124\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8124\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\8124\CreationTime:  FA D7 33 39 86 70 DD 01`

### Input devices (DirectInput) (26)

- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0\Type`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\DeviceInstances`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0\Type`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1\Type`
- [Keys added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper:  00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id: "68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600"`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Version:  00 08 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\MostRecentStart:  33 F4 0E 82 89 70 DD 01`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0\GUID:  F0 66 93 B1 39 DC F1 11 80 03 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\DeviceInstances\7&23E0EFD8&0&0001:  02`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0\GUID:  F0 66 93 B1 39 DC F1 11 80 01 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1\GUID:  F0 66 93 B1 39 DC F1 11 80 02 44 45 53 54 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances\8&48224FE&0&0000:  02`
- [Values added] `HKU\S-1-5-21-<sid>-1001\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances\8&48224FE&0&0001:  02`
