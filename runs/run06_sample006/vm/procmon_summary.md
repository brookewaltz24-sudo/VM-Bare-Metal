# Procmon summary: Run 6, sample 006, VM

- Rows read: 6,359,310 (log 6:57:07.0334082 AM to 7:12:06.9691798 AM); window: 15 min after first launch
- Sample processes followed: 3

## Process starts

| Time | Process | PID | Parent PID |
|---|---|---|---|
| 6:57:07.0334265 AM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | 2932 | 6068 |
| 6:57:34.4853474 AM | cmd.exe | 4940 | 2932 |
| 6:57:34.7036910 AM | Conhost.exe | 7420 | 4940 |

## Processes created by the sample

| Time | Parent | Image | Command line |
|---|---|---|---|
| 6:57:34.4836597 AM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | `C:\Windows\SysWOW64\cmd.exe` | `cmd.exe /c deldll.bat` |
| 6:57:34.7036723 AM | cmd.exe | `C:\Windows\System32\Conhost.exe` | `\??\C:\Windows\system32\conhost.exe 0xffffffff -ForceV1` |

## Exits

| Time | Process | PID | Exit status |
|---|---|---|---|
| 6:57:34.5648334 AM | cdf92c4151397f89ca1ffec4e938c78059d9197f29895d1a9b6157013ab1ecc7.exe | 2932 | 0 (success) |
| 6:57:35.3818654 AM | cmd.exe | 4940 | 1 (0x00000001) |
| 6:57:35.3902191 AM | Conhost.exe | 7420 | 0 (success) |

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
| 6:57:47.6876517 AM | gup.exe | 8588 | `<host>:62561 -> <host>:62560` | within 60 s of launch |

## Files written (unique paths)

- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteert.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteeDE\guig.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteeDE\unppmd.dll`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteeDE\setup_temp.gea`
- WriteFile: `C:\Users\<user>\AppData\Local\Temp\genteeDE\3disk-logo.bmp`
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

- RegCreateKey: `HKCU\Software\Notepad++` Desired Access: Write, Disposition: REG_CREATED_NEW_KEY
- RegSetValue: `HKCU\SOFTWARE\Notepad++\InstLang` Type: REG_SZ, Length: 16, Data: english

## Notable DLLs loaded

ws2_32.dll

## Operation counts (sample process tree)

- RegQueryKey: 4,491
- RegOpenKey: 3,054
- RegQueryValue: 2,552
- RegCloseKey: 1,161
- CreateFile: 1,093
- CloseFile: 976
- RegSetInfoKey: 827
- RegEnumValue: 283
- QueryBasicInformationFile: 264
- SetBasicInformationFile: 261
- QueryDirectory: 239
- ReadFile: 194
- WriteFile: 149
- QuerySecurityFile: 145
- CreateFileMapping: 144
