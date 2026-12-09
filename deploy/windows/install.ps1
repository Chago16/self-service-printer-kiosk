$ErrorActionPreference = "Stop"

$taskName = "SelfServicePrinterKiosk"
$exePath = Join-Path $PSScriptRoot "..\..\dist\Kiosk\Kiosk.exe"

Write-Host "Package the application, then register $exePath with Windows Task Scheduler."
