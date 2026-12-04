<#
  stop_monitoring.ps1 - stop the monitoring tools after the 15-minute window
  and turn the Procmon capture into a CSV. Run as Administrator.

  Before running this, by hand:
    - Regshot: '2nd shot', then 'Compare' and save the report into the log folder
    - Autoruns: File > Save as after<Run>.arn
#>
param(
    [string]$ToolDir = "$env:USERPROFILE\Documents\Support",
    [string]$LogDir  = "$env:USERPROFILE\Documents\Support\logs",
    [string]$ProcmonExe = "$env:USERPROFILE\Documents\Support\svchelper.exe.exe",
    [string]$PcapDir    = "$env:USERPROFILE\Documents\Support",
    [Parameter(Mandatory = $true)] [int]$Run
)
$procmon = $ProcmonExe
$pml = Join-Path $LogDir ("run{0:D2}.pml" -f $Run)
$csv = Join-Path $LogDir ("run{0:D2}.csv" -f $Run)

# Procmon must be told to terminate cleanly, or the .pml file is left corrupt.
Start-Process -FilePath $procmon -ArgumentList "/Terminate" -Wait
Start-Sleep -Seconds 5

# Convert the capture to CSV (default columns: Time of Day, Process Name, PID,
# Operation, Path, Result, Detail - the format procmon_summary.py reads).
Start-Process -FilePath $procmon -ArgumentList "/AcceptEula /Quiet /OpenLog `"$pml`" /SaveAs `"$csv`"" -Wait

# FakeNet-NG has no window to press Ctrl+C in when hidden; stop it directly.
# Its packet capture (packets_<date>_<time>.pcap) is written next to netreport.exe.exe.
Get-Process netreport* -ErrorAction SilentlyContinue | Stop-Process -Force
Get-ChildItem $PcapDir -Recurse -Filter "packets_*.pcap" | Sort-Object LastWriteTime |
    Select-Object -Last 1 | Copy-Item -Destination $LogDir

# Hash every log so the copy on the analysis VM can be checked against it.
Get-ChildItem $LogDir -File | Where-Object Extension -ne ".pml" |
    Get-FileHash -Algorithm SHA256 |
    ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), (Split-Path $_.Path -Leaf) } |
    Set-Content (Join-Path $LogDir ("run{0:D2}_SHA256SUMS.txt" -f $Run))
Write-Host "Logs and SHA256SUMS in $LogDir. Shut down, copy them to the log USB, then re-image."
