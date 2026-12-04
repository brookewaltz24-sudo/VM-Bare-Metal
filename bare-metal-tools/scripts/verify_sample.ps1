<#
  verify_sample.ps1 - check a sample's SHA-256 against the expected value
  immediately before a run. Stops with an error if it does not match.

  Usage (PowerShell as Administrator):
    .\verify_sample.ps1 -Path C:\Users\<user>\Downloads\<hash>\<hash>.exe -Expected <sha256>
  If -Expected is left out, the file name (without .exe) is used, because
  every sample was saved as <sha256>.exe.
#>
param(
    [Parameter(Mandatory = $true)] [string]$Path,
    [string]$Expected
)
if (-not $Expected) { $Expected = [IO.Path]::GetFileNameWithoutExtension($Path) }
$actual = (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
if ($actual -eq $Expected.ToLower()) {
    Write-Host "OK   $actual" -ForegroundColor Green
} else {
    Write-Host "FAIL expected $Expected" -ForegroundColor Red
    Write-Host "     got      $actual" -ForegroundColor Red
    exit 1
}
