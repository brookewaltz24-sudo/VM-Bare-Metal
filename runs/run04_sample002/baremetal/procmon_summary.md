# Procmon summary: Run 4, sample 002, Bare metal (OptiPlex)

- Rows read: 201,105 (log 12:32:58.2212238 PM to 12:47:58.8266509 PM); window: 15 min after first launch
- Sample processes followed: 2

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 12:32:58.2212858 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | 7276 | 2080 |
| 12:32:58.3307356 PM | Conhost.exe | 2144 | 7276 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 12:32:58.3307269 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|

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

- WriteFile: `C:\Users\<user>\AppData\Local\font_index_v5.cache`

## Registry writes (unique keys/values)

- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0\GUID` Type: REG_BINARY, Length: 16, Data: F0 66 93 B1 39 DC F1 11 80 01 44 45 53 54 00 00
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances\8&48224FE&0&0000` Type: REG_BINARY, Length: 1, Data: 02
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1\GUID` Type: REG_BINARY, Length: 16, Data: F0 66 93 B1 39 DC F1 11 80 02 44 45 53 54 00 00
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\DeviceInstances\8&48224FE&0&0001` Type: REG_BINARY, Length: 1, Data: 02
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0\GUID` Type: REG_BINARY, Length: 16, Data: F0 66 93 B1 39 DC F1 11 80 03 44 45 53 54 00 00
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\DeviceInstances` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\DeviceInstances\7&23E0EFD8&0&0001` Type: REG_BINARY, Length: 1, Data: 02
- RegCreateKey: `HKCU\Software\Microsoft\DirectInput` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name` Type: REG_SZ, Length: 138, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper` Type: REG_BINARY, Length: 4, Data: 00 00 00 00
- RegCreateKey: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name` Type: REG_SZ, Length: 138, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id` Type: REG_SZ, Length: 170, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Version` Type: REG_BINARY, Length: 4, Data: 00 08 00 00
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\MostRecentStart` Type: REG_BINARY, Length: 8, Data: 33 F4 0E 82 89 70 DD 01
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\0\Type` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick\OEM` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick\OEM\VID_17EF&PID_6100` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_17EF&PID_6100\Calibration\1\Type` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_046D&PID_C542\Calibration\0\Type` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick\OEM\VID_046D&PID_C542` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY

## Notable DLLs loaded

crypt32.dll, setupapi.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- ReadFile: 6,267
- CreateFile: 941
- CloseFile: 898
- RegOpenKey: 661
- RegQueryValue: 615
- RegQueryKey: 383
- RegCloseKey: 382
- QueryNetworkOpenInformationFile: 343
- QueryEAFile: 330
- RegEnumValue: 275
- CreateFileMapping: 150
- WriteFile: 139
- QuerySecurityFile: 103
- Load Image: 84
- QueryBasicInformationFile: 69
