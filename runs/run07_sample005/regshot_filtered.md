# Regshot comparison, filtered

| | Bare metal |
|---|---|
| Regshot build | 1.9.0 x64 Unicode |
| Shots taken | 2026/11/10 20:48:37 to 2026/11/10 21:08:54 |
| Total changes | 1,584 |
| Execution evidence: BAM | 18 |
| Persistence: Run / RunOnce | 0 |
| Persistence: services / drivers | 62 |
| Persistence: scheduled tasks | 12 |
| Persistence: Winlogon / IFEO / AppInit | 2 |
| Execution evidence: Compatibility Assistant | 4 |
| Execution evidence: UserAssist / MUICache | 715 |
| Security: Windows Defender | 6 |
| Security: Internet zones / proxy | 0 |
| Network: interfaces / DHCP | 0 |
| Error reporting | 36 |
| Input devices (DirectInput) | 0 |
| Noise | 694 |
| Other | 298 |

"Noise" is Windows' own background activity and is not listed. "Other" is listed only where it mentions the sample.


## Bare metal

### Lines that mention the sample (1)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea\22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 E2 07 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 73 20 00 00 50 BB 64 ED  …`

### Execution evidence: BAM (18)

- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  4D D8 60 1D 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  79 D1 D9 35 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  B8 39 A0 69 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Users\<user>\Documents\Support\svchelper.exe.exe:  4D D8 60 1D 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\rundll32.exe:  79 D1 D9 35 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Program Files\7-Zip\7zG.exe:  B8 39 A0 69 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000024`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  17 24 01 E6 50 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  37 58 AF 57 55 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  D0 48 47 86 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000020`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\SequenceNumber: 0x00000024`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  17 24 01 E6 50 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\Microsoft.Windows.Search_cw5n1h2txyewy:  37 58 AF 57 55 71 DD 01 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  5A A5 D1 83 09 56 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`
- [Values modified] `HKLM\SYSTEM\CurrentControlSet\Services\bam\State\UserSettings\S-1-5-21-<sid>-1001\\Device\HarddiskVolume2\Windows\System32\WindowsPowerShell\v1.0\powershell.exe:  D0 48 47 86 55 71 DD 01 00 00 00 00 00 00 00 00 00 00 00 00 02 00 00 00`

### Persistence: services / drivers (62)

- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters`
- [Keys added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Parameters\Wdf`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{C9726014-4FA4-4E8F-8547-6587FD3E3EFD}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{814EBC1D-F6A4-4253-8C33-5D3B31B3A6D6}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI16322\pydivert\windivert_dll\WinDivert64.sys"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DisplayName: "WinDivert1.3"`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\DeleteFlag: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMajorVersion: 0x00000001`
- [Values added] `HKLM\SYSTEM\ControlSet001\Services\WinDivert1.3\Parameters\Wdf\WdfMinorVersion: 0x00000009`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\TCP Query User{C9726014-4FA4-4E8F-8547-6587FD3E3EFD}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=6|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules\UDP Query User{814EBC1D-F6A4-4253-8C33-5D3B31B3A6D6}C:\users\<user>\documents\support\netreport.exe.exe: "v2.10|Action=Allow|Active=TRUE|Dir=In|Protocol=17|Profile=Private|Profile=Public|App=C:\users\<user>\documents\support\netreport.exe.exe|Name=netreport.exe.exe|Desc=netreport.exe.exe|Defer=User|"`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Type: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\Start: 0x00000004`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ErrorControl: 0x00000001`
- [Values added] `HKLM\SYSTEM\CurrentControlSet\Services\WinDivert1.3\ImagePath: "\??\C:\Users\<user>\AppData\Local\Temp\_MEI16322\pydivert\windivert_dll\WinDivert64.sys"`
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
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF37C7D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\LeaseObtainedTime: 0x6AF383B7`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF576BD`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T1: 0x6AF57DF7`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF6F26D`
- [Values modified] `HKLM\SYSTEM\ControlSet001\Services\Tcpip\Parameters\Interfaces\{ba40fd37-882d-45d5-a8f7-1946c1e2c409}\T2: 0x6AF6F9A7`
- … 22 more

### Persistence: scheduled tasks (12)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 FE 87 63 59 52 71 DD 01 00 00 00 00 00 00 00 00 1D 11 29 D4 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{29903646-8B95-441C-AE59-CC43C0C76FF5}\DynamicInfo:  03 00 00 00 C8 F3 1B 68 94 4C DD 01 E6 51 A9 8B 57 71 DD 01 00 00 00 00 E0 10 07 80 1D 11 29 D4 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 EA 56 7A FF FE 55 DD 01 00 00 00 00 00 00 00 00 F2 1B 7F FF FE 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{36A78C3E-A142-4F86-903E-AE26291F646C}\DynamicInfo:  03 00 00 00 DD 54 EC 3B 82 50 DD 01 AC 57 EC 89 56 71 DD 01 00 00 00 00 00 00 00 00 9C 7E F3 89 56 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 00 61 5C 59 52 71 DD 01 00 00 00 00 00 00 00 00 AA 25 61 59 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6440C5E0-A168-4A5F-B84E-F7C8C0A6E933}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 AC 57 EC 89 56 71 DD 01 00 00 00 00 00 00 00 00 9C 7E F3 89 56 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 56 EA 65 59 52 71 DD 01 00 00 00 00 00 00 00 00 36 A9 46 71 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{6AA2E298-C47C-45AE-BF6F-E2D9A555345C}\DynamicInfo:  03 00 00 00 60 FE 78 3C 82 50 DD 01 E6 51 A9 8B 57 71 DD 01 00 00 00 00 E0 10 07 80 36 A9 46 71 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 45 02 C1 58 52 71 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{78E96733-DDEF-4FB9-AD45-FC553EFC4CFD}\DynamicInfo:  03 00 00 00 56 4C 87 3C 82 50 DD 01 E6 51 A9 8B 57 71 DD 01 00 00 00 00 E0 10 07 80 00 00 00 00 00 00 00 00`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 47 F2 49 FD 52 71 DD 01 00 00 00 00 00 00 00 00 3D 81 97 FD 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Schedule\TaskCache\Tasks\{7A7B60AA-BA42-409F-BC97-7BCFEFAD6308}\DynamicInfo:  03 00 00 00 DA F0 08 3C 82 50 DD 01 E6 51 A9 8B 57 71 DD 01 00 00 00 00 00 00 00 00 65 AD 27 8C 57 71 DD 01`

### Persistence: Winlogon / IFEO / AppInit (2)

- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 07 00 09 00 88 0C 00 00 D2 0C 00 00 D2 0C 00 00 D2 00 00 00 01 00 0A 00 33 F3 3F 03 7F D9 00 00 C7 3E 00 00 33 07 00 00 EB 06 00 00 66 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 42 15 00 00 4C 01 00 00 12 00 00 00 89 34 2F C1 1D 56 DD 01 88 0C 00 00 00 00 00 00 01 00 00 00 88 0C 00 00 65 4A 00 00 AC 00  …`
- [Values modified] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\PUUActive:  23 E8 6B 57 01 00 01 00 08 00 0A 00 12 0E 00 00 5C 0E 00 00 5C 0E 00 00 D2 00 00 00 01 00 0B 00 33 F3 3F 03 ED E0 00 00 35 46 00 00 C7 07 00 00 63 07 00 00 8D 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 B2 18 00 00 6F 01 00 00 14 00 00 00 00 8D CC 50 55 71 DD 01 12 0E 00 00 00 00 00 00 01 00 00 00 12 0E 00 00 65 4A 00 00 00 00  …`

### Execution evidence: Compatibility Assistant (4)

- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\svchelper.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 40 9D 1B 00 F3 3A 1C 00 01 00 00 00 00 00 00 00 00 00 00 0A 71 20 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00 02 00 00 00 28 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  …`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Documents\Support\netreport.exe.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 48 DC 7C 00 66 17 7D 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\AppData\Local\Temp\sysreport.exe64.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 18 23 22 00 24 BD 22 00 01 00 00 00 00 00 00 00 00 00 00 0A 00 21 00 00 50 BB 64 ED DD AC D5 01 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store\C:\Users\<user>\Downloads\22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea\22c9c1e2f9d52fee918155e777686ba2f0c6fbd90e581832278af5d4de746dea.exe:  53 41 43 50 01 00 00 00 00 00 00 00 07 00 00 00 28 00 00 00 00 E2 07 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 0A 73 20 00 00 50 BB 64 ED  …`

### Execution evidence: UserAssist / MUICache (715)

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
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbphzragf\Fhccbeg\fipurycre.rkr.rkr:  00 00 00 00 01 00 00 00 01 00 00 00 BE 11 01 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 99 50 F3 54 71 DD 01 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\{6Q809377-6NS0-444O-8957-N3773S02200R}\7-Mvc\7mT.rkr:  00 00 00 00 00 00 00 00 01 00 00 00 6D 0D 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF FF FF FF FF 00 00 00 00 00 00 00 00 00 00 00 00`
- [Values added] `HKU\S-1-5-21-<sid>-1001\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\UserAssist\{CEBFF5CD-ACE2-4F4F-9178-9926F41749EA}\Count\P:\Hfref\Wreel\Qbjaybnqf\22p9p1r2s9q52srr918155r777686on2s0p6soq90r581832278ns5q4qr746qrn\22p9p1r2s9q52srr918155r777686on2s0p6soq90r581832278ns5q4qr746qrn.rkr:  00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 BF 00 00 80 …`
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
- … 675 more

### Security: Windows Defender (6)

- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  55 97 4F 86 E4 55 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\LastAggressiveCheck:  6E 34 02 16 55 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  4E 49 D0 4A 52 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Signature Updates\LastFallbackTime:  34 B4 12 16 55 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  03 39 E2 E0 53 71 DD 01`
- [Values modified] `HKLM\SOFTWARE\Microsoft\Windows Defender\Spynet\LastMAPSFailureTime:  C4 61 AD 57 55 71 DD 01`

### Error reporting (36)

- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1084`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1268`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2160`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3332`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3604`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5508`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5528`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\584`
- [Keys added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\976`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1084\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1084\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1084\CreationTime:  26 24 1D 15 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1268\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1268\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\1268\CreationTime:  31 AE 6C E6 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2160\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2160\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\2160\CreationTime:  E6 98 4B 81 56 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3332\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3332\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3332\CreationTime:  37 58 AF 57 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3604\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3604\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\3604\CreationTime:  B6 D5 C9 51 56 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5508\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5508\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5508\CreationTime:  19 E2 9D 15 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5528\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5528\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\5528\CreationTime:  D0 A0 AE 38 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\584\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\584\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\584\CreationTime:  26 23 82 E6 55 71 DD 01`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\976\Terminator: "HAM"`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\976\Reason: 0x00000004`
- [Values added] `HKLM\SOFTWARE\Microsoft\Windows\Windows Error Reporting\TermReason\976\CreationTime:  B9 60 B4 51 56 71 DD 01`
