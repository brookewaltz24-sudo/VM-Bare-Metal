# Procmon summary: Run 6, sample 006, Bare metal (OptiPlex)

- Rows read: 3,540,004 (log 12:42:34.1956374 PM to 12:57:34.3063321 PM); window: 15 min after first launch
- Sample processes followed: 3

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 12:42:34.1956443 PM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | 1472 | 4816 |
| 12:42:51.2321665 PM | cmd.exe | 6980 | 1472 |
| 12:42:51.2626498 PM | Conhost.exe | 1080 | 6980 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 12:42:51.2321603 PM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | `C:\Windows\SysWOW64\cmd.exe` | `cmd.exe /c deldll.bat` |
| 12:42:51.2626413 PM | cmd.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 12:42:51.2551526 PM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | 1472 | 0 (success) |
| 12:42:51.3460605 PM | cmd.exe | 6980 | 1 (0x00000001) |
| 12:42:51.3482754 PM | Conhost.exe | 1080 | 0 (success) |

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
| 12:42:40.9446495 PM | MicrosoftEdgeUpdate.exe | 492 | `<host>.nam.int.local:53662 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:41.2213273 PM | MicrosoftEdgeUpdate.exe | 1900 | `<host>.nam.int.local:53663 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:42.2072025 PM | wermgr.exe | 596 | `<host>.nam.int.local:53664 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:42.2780102 PM | wermgr.exe | 596 | `<host>.nam.int.local:53665 -> 192.0.2.123:http` | within 60 s of launch |
| 12:42:42.3634787 PM | MicrosoftEdgeUpdate.exe | 492 | `<host>.nam.int.local:53666 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:42.6468118 PM | wermgr.exe | 4788 | `<host>.nam.int.local:53667 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:42.7181427 PM | wermgr.exe | 4788 | `<host>.nam.int.local:53668 -> 192.0.2.123:http` | within 60 s of launch |
| 12:42:43.7694809 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53671 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:44.2842442 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53672 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:44.8313529 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53673 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:45.3786616 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53674 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:45.9245492 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53675 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:46.4714981 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53676 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:46.9857699 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53677 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:47.5029400 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53678 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:48.0647415 PM | wermgr.exe | 5196 | `<host>.nam.int.local:53679 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:48.8425458 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53680 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:48.9391258 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53681 -> 192.0.2.123:http` | within 60 s of launch |
| 12:42:49.4925013 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53682 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:50.0357930 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53683 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:50.5967225 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53684 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:51.1372730 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53685 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:51.7619180 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53686 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:52.3389310 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53687 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:52.8858976 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53688 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:53.0216100 PM | svchost.exe | 3484 | `<host>.nam.int.local:53689 -> 192.0.2.123:http` | within 60 s of launch |
| 12:42:53.0469691 PM | svchost.exe | 3484 | `<host>.nam.int.local:53690 -> 192.0.2.123:http` | within 60 s of launch |
| 12:42:53.4242981 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53691 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:53.9726925 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53692 -> 192.0.2.123:https` | within 60 s of launch |
| 12:42:54.5255959 PM | wermgr.exe | 4976 | `<host>.nam.int.local:53693 -> 192.0.2.123:https` | within 60 s of launch |

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteert.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\gentee88\guig.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\gentee88\unppmd.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\gentee88\setup_temp.gea`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\gentee88\3disk-logo.bmp`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\actionscript.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\autoit.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\BaanC.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\batch.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\c.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\cmake.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\cobol.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\coffee.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\cpp.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\cs.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\css.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\gdscript.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\go.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\html.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\java.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\javascript.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\lisp.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\lua.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\nsis.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\perl.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\php.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\powershell.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\python.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\raku.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\rc.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\sas.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\sql.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\tex.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\typescript.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\vb.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\vhdl.xml`
- WriteFile: `C:\Notepad++_3.2.3\autoCompletion\xml.xml`
- WriteFile: `C:\Notepad++_3.2.3\contextMenu\NppShell.dll`
- WriteFile: `C:\Notepad++_3.2.3\functionList\ada.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\asm.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\autoit.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\baanc.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\bash.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\batch.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\c.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\cobol-free.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\cobol.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\cpp.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\cs.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\fortran.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\fortran77.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\gdscript.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\haskell.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\hollywood.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\ini.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\inno.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\java.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\javascript.js.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\krl.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\latex.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\lua.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\nppexec.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\nsis.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\overrideMap.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\pascal.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\perl.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\php.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\powershell.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\python.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\raku.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\ruby.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\rust.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\sas.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\sinumerik.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\sql.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\tex.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\toml.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\typescript.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\universe_basic.xml`
- WriteFile: `C:\Notepad++_3.2.3\functionList\vb.xml`

## Registry writes (unique keys/values)

- RegCreateKey: `HKLM\Software\WOW6432Node\tmp` Desired Access: Read/Write, Disposition: REG_CREATED_NEW_KEY
- RegDeleteKey: `HKLM\SOFTWARE\WOW6432Node\tmp` 
- RegCreateKey: `HKCU\Software\Notepad++` Desired Access: Write, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Notepad++\InstLang` Type: REG_SZ, Length: 16, Data: english

## Notable DLLs loaded

ws2_32.dll

## Operation counts (sample process tree)

- RegQueryKey: 3,272
- RegQueryValue: 2,618
- RegOpenKey: 2,416
- RegCloseKey: 1,147
- CreateFile: 1,084
- CloseFile: 984
- RegSetInfoKey: 820
- RegEnumValue: 279
- QueryBasicInformationFile: 274
- SetBasicInformationFile: 261
- QueryDirectory: 239
- WriteFile: 150
- CreateFileMapping: 136
- QuerySecurityFile: 133
- QueryNameInformationFile: 120
