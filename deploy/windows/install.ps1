$ErrorActionPreference = "Stop"

$packagePath = Join-Path $PSScriptRoot "..\..\dist\Kiosk.msix"

if (-not (Test-Path $packagePath)) {
    throw "Kiosk.msix was not found. Run scripts/build_windows.py first."
}

Add-AppxPackage -Path $packagePath
Write-Host "Kiosk package installed. Configure kiosk-account startup to launch the app."
