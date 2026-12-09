# Hardware Integration

Payment and printer hardware must implement the interfaces in `app/modules/*/hardware/interface.py`.

Vendor SDK imports and protocol assumptions belong only in concrete hardware implementations. Bluetooth and scanner implementations should be added behind their existing module service boundaries.

## Bluetooth file reception

The packaged Windows kiosk advertises an Object Push Profile (OPP) receiver while the app is running. Users can send a PDF from Android using **Share > Bluetooth** or from Windows using **Send to > Bluetooth device**. The app receives the file directly into its configured uploads folder, then displays it in the kiosk without opening the Windows Bluetooth File Transfer window.

Bluetooth must be enabled on the kiosk. Windows may require a one-time device pairing confirmation during setup. Only configured supported extensions (PDF by default) and files under the configured size limit are accepted. Received files are written atomically to the uploads folder, which is also used for USB documents.

The WinRT RFCOMM APIs require the MSIX Bluetooth capability declared in `deploy/windows/Package.appxmanifest`. The Windows build therefore produces an MSIX package rather than a standalone EXE. This does not support iPhone AirDrop or arbitrary iOS Bluetooth file sending; an iPhone workflow would need a separate local-network upload feature.
