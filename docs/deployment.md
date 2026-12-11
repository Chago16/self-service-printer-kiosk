# Windows Deployment

## Build and install

The Windows build is an MSIX-packaged desktop app so Windows can grant the OPP receiver its Bluetooth RFCOMM capability. Build on Windows with Python 3.11 or newer, PyInstaller, and the Windows SDK (including `MakeAppx.exe`):

```powershell
python -m pip install -e ".[build]"
python scripts/build_windows.py
```

The script creates `dist/Kiosk.msix` and an unsigned package stage. Before installing, sign the MSIX with a trusted code-signing certificate whose subject matches `KIOSK_MSIX_PUBLISHER` (default: `CN=Self-Service-Printer-Kiosk`). For a certificate already installed in the current user's certificate store:

```powershell
$env:KIOSK_MSIX_PUBLISHER = "CN=Your Kiosk Publisher"
python scripts/build_windows.py
signtool sign /fd SHA256 /sha1 <certificate-thumbprint> /s My dist\Kiosk.msix
.\deploy\windows\install.ps1
```

The signing certificate must be trusted by the kiosk account. Configure that account to start the installed kiosk app at sign-in. Packaged builds store logs, temporary files, and received uploads under the user's `%LOCALAPPDATA%\SelfServicePrinterKiosk` directory by default. Override paths with the corresponding `KIOSK_*_DIRECTORY` environment variables when needed.

## Hardware

Cash payment uses the ESP32 serial coin selector by default; configure its port and baud rate as described in [hardware integration](./hardware-integration.md). The printer uses the Windows adapter by default. Bluetooth OPP requires a working Bluetooth adapter and one-time pairing as described in [hardware integration](./hardware-integration.md).
