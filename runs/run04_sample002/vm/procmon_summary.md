# Procmon summary: Run 4, sample 002, VM

- Rows read: 4,399,099 (log 7:43:52.3407767 PM to 7:57:52.3480492 PM); window: 15 min after first launch
- Sample processes followed: 3

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 7:43:52.3408067 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | 2272 | 6068 |
| 7:43:56.5474373 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | 8504 | 6068 |
| 7:43:56.8003196 PM | Conhost.exe | 7416 | 8504 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 7:43:56.8001033 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 7:43:52.3443652 PM | 68377a15f72e65bae234933695f920776ae9438a166c628af62e32452ad7ab74.exe | 2272 | 0xC000042C (elevation required) |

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
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration\0` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\Calibration\0\GUID` Type: REG_BINARY, Length: 16, Data: 30 32 B6 BF 3E D2 F1 11 80 01 44 45 53 54 00 00
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0007\DeviceInstances` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0\GUID` Type: REG_BINARY, Length: 16, Data: 30 A3 B8 BF 3E D2 F1 11 80 02 44 45 53 54 00 00
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\DeviceInstances` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\DeviceInstances\8&13336F26&0&0001` Type: REG_BINARY, Length: 1, Data: 02
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration\0` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\Calibration\0\GUID` Type: REG_BINARY, Length: 16, Data: 20 5E BD BF 3E D2 F1 11 80 03 44 45 53 54 00 00
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_0003\DeviceInstances` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\Software\Microsoft\DirectInput` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\Name` Type: REG_SZ, Length: 138, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600\UsesMapper` Type: REG_BINARY, Length: 4, Data: 00 00 00 00
- RegCreateKey: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Name` Type: REG_SZ, Length: 138, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Id` Type: REG_SZ, Length: 170, Data: 68377A15F72E65BAE234933695F920776AE9438A166C628AF62E32452AD7AB74.EXE000000000236F600
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\Version` Type: REG_BINARY, Length: 4, Data: 00 08 00 00
- RegSetValue: `HKCU\SOFTWARE\Microsoft\DirectInput\MostRecentApplication\MostRecentStart` Type: REG_BINARY, Length: 8, Data: C4 E9 76 2E 86 66 DD 01
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput\VID_0E0F&PID_000A\Calibration\0\Type` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick\OEM` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\Joystick\OEM\VID_0E0F&PID_000A` Desired Access: Read/Write, Create Link, Delete, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings` Desired Access: Maximum Allowed, Granted Access: None 0x0, Disposition: REG_CREATED_NEW_KEY
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\sldworks` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\sldworks\extension:GL_NV_primitive_restart` Type: REG_EXPAND_SZ, Length: 16, Data: disable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven\extension:GL_EXT_framebuffer_multisample` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven\AllowGLSLExtensionDirectiveMidShader` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven64` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven64\extension:GL_EXT_framebuffer_multisample` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\heaven64\AllowGLSLExtensionDirectiveMidShader` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\unigine` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\unigine\extension:GL_EXT_framebuffer_multisample` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\unigine\AllowGLSLExtensionDirectiveMidShader` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\valley` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\valley\extension:GL_EXT_framebuffer_multisample` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\valley\AllowGLSLExtensionDirectiveMidShader` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\jk2sp` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\jk2sp\ExtensionMaxYear` Type: REG_DWORD, Length: 4, Data: 2008
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\CoDSP` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\CoDSP\ExtensionMaxYear` Type: REG_DWORD, Length: 4, Data: 2008
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\CoDSP_nocd` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\CoDSP_nocd\ExtensionMaxYear` Type: REG_DWORD, Length: 4, Data: 2008
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\viewperf` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\viewperf\GLSLVersion` Type: REG_DWORD, Length: 4, Data: 120
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\GpuTest` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegDeleteValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\GpuTest\GLSLVersion` 
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\GpuTestGUI` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegDeleteValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\GpuTestGUI\GLSLVersion` 
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\NobelClinicianViewer` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\NobelClinicianViewer\extension:GL_ARB_texture_rg` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\photoshop` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\photoshop\AllowGLSLExtensionDirectiveMidShader` Type: REG_EXPAND_SZ, Length: 14, Data: enable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\recap` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\recap\OpenGLProfile` Type: REG_EXPAND_SZ, Length: 14, Data: Compat
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\recap\OpenGLVersion` Type: REG_DWORD, Length: 4, Data: 32
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\recap\GLSLVersion` Type: REG_DWORD, Length: 4, Data: 130
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\shadertoymark` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\shadertoymark\OpenGLVersion` Type: REG_DWORD, Length: 4, Data: 30
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\swkotor` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\swkotor\extension:GL_ATI_fragment_shader` Type: REG_EXPAND_SZ, Length: 16, Data: disable
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\spazio3d` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\spazio3d\use_software_xor_copypixels` Type: REG_DWORD, Length: 4, Data: 1
- RegCreateKey: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\global_mapper` Desired Access: Set Value, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\global_mapper\OpenGLProfile` Type: REG_EXPAND_SZ, Length: 14, Data: Compat
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\global_mapper\OpenGLVersion` Type: REG_DWORD, Length: 4, Data: 33
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\global_mapper\GLSLVersion` Type: REG_DWORD, Length: 4, Data: 330
- RegSetValue: `HKCU\SOFTWARE\VMware, Inc.\GuestGLDriver\Application Settings\settings.version` Type: REG_DWORD, Length: 4, Data: 107

## Notable DLLs loaded

crypt32.dll, setupapi.dll, vm3dgl64.dll, vm3dglhelper64.dll, wintrust.dll, ws2_32.dll

## Operation counts (sample process tree)

- ReadFile: 5,916
- CreateFile: 958
- CloseFile: 912
- RegOpenKey: 621
- RegQueryValue: 517
- RegCloseKey: 375
- QueryEAFile: 346
- QueryNetworkOpenInformationFile: 344
- RegQueryKey: 342
- CreateFileMapping: 160
- RegEnumValue: 142
- WriteFile: 140
- QuerySecurityFile: 109
- Load Image: 93
- QueryBasicInformationFile: 74
