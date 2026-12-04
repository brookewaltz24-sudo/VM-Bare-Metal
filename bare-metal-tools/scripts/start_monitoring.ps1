<#
  start_monitoring.ps1 - start the bare-metal monitoring tools for one run.
  Run in PowerShell as Administrator, from the tools folder.

  What it does, in this order:
    1. starts FakeNet-NG (renamed netreport.exe) hidden, with its default config,
       so the sample sees a simulated internet and every packet is saved to a .pcap
    2. starts Process Monitor (renamed svchelper.exe) hidden, capturing to a backing file
    3. reminds you to take Regshot shot 1 and the Autoruns baseline (both are GUI tools)

  The tool names below are the renamed copies used in this project
  (see ../README.md). Change them if yours differ.
#>
param(
    [string]$ToolDir = "$env:USERPROFILE\Documents\Support",
    [string]$LogDir  = "$env:USERPROFILE\Documents\Support\logs",
    [string]$FakeNetExe    = "$env:USERPROFILE\Documents\Support\netreport.exe.exe",
    [string]$FakeNetConfig = "$env:USERPROFILE\Documents\Support\configs\default.ini",
    [string]$ProcmonExe    = "$env:USERPROFILE\Documents\Support\svchelper.exe.exe",
    [Parameter(Mandatory = $true)] [int]$Run
)
# Note the double ".exe.exe": the tools were renamed in File Explorer with file
# extensions hidden, so "svchelper.exe" became "svchelper.exe.exe" on disk
# (visible in the Regshot BAM entries). Check with: Get-ChildItem $ToolDir
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$pml = Join-Path $LogDir ("run{0:D2}.pml" -f $Run)

# 1. FakeNet-NG. It must start before the sample and needs admin rights.
#    A leftover copy holds port 38926 (WinError 10048) - stop it first.
Get-Process netreport* -ErrorAction SilentlyContinue | Stop-Process -Force
if (-not (Test-Path $FakeNetConfig)) { throw "Config not found: $FakeNetConfig (it lives in FakeNet's configs\ folder)" }
Start-Process -FilePath $FakeNetExe -ArgumentList "-c `"$FakeNetConfig`"" `
    -WorkingDirectory (Split-Path $FakeNetExe) -WindowStyle Hidden
Start-Sleep -Seconds 10
if (-not (Get-Process netreport* -ErrorAction SilentlyContinue)) {
    throw "FakeNet-NG (netreport.exe) is not running - start it in a visible window to see the error."
}
Write-Host "FakeNet-NG running. Test: Resolve-DnsName example.com should return 192.0.2.123"

# 2. Process Monitor, hidden, writing to a backing file instead of memory.
Start-Process -FilePath $ProcmonExe `
    -ArgumentList "/AcceptEula /Quiet /Minimized /BackingFile `"$pml`"" -WindowStyle Hidden
Start-Sleep -Seconds 5
Write-Host "Procmon capturing to $pml (check that the file grows)"

# 3. GUI tools.
Write-Host ""
Write-Host "Now, by hand:"
Write-Host "  - Regshot (sysutil.exe.exe): '1st shot' (registry; same Regshot build on both machines)"
Write-Host "  - Autoruns (sysreport.exe.exe): File > Save as $LogDir\before$Run.arn"
Write-Host "  - verify_sample.ps1, run the sample, note the time, wait 15 minutes"
