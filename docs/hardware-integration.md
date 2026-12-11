# Hardware Integration

Payment and printer hardware must implement the interfaces in `app/modules/*/hardware/interface.py`.

Vendor SDK imports and protocol assumptions belong only in concrete hardware implementations. Bluetooth and scanner implementations should be added behind their existing module service boundaries.

## ESP32 coin selector

The default payment adapter reads the physical coin selector from the ESP32 over a serial port. Configure the port with `KIOSK_COIN_READER_PORT` (default `COM3`) and the baud rate with `KIOSK_COIN_READER_BAUDRATE` (default `115200`). The ESP32 should send one line per accepted coin in the form `COIN:<integer>`; for example, `COIN:5` represents ₱5. Other serial lines are logged and ignored. The provided protocol reports accepted coins only; it has no refund command, so the kiosk warns users that accepted coins cannot be returned if they cancel or time out. The serial port opens when a payment session starts, so the kiosk can launch while the ESP32 is disconnected, but payment cannot start until it is available.

## Bluetooth file reception

The packaged Windows kiosk advertises an Object Push Profile (OPP) receiver while the app is running. Users can send a PDF from Android using **Share > Bluetooth** or from Windows using **Send to > Bluetooth device**. The app receives the file directly into its configured uploads folder, then displays it in the kiosk without opening the Windows Bluetooth File Transfer window.

Bluetooth must be enabled on the kiosk. Windows may require a one-time device pairing confirmation during setup. Only configured supported extensions (PDF by default) and files under the configured size limit are accepted. Received files are written atomically to the uploads folder, which is also used for USB documents.

The WinRT RFCOMM APIs require the MSIX Bluetooth capability declared in `deploy/windows/Package.appxmanifest`. The Windows build therefore produces an MSIX package rather than a standalone EXE. This does not support iPhone AirDrop or arbitrary iOS Bluetooth file sending; an iPhone workflow would need a separate local-network upload feature.

## Windows printer status and recovery

The Windows printer adapter reads the Windows spooler printer status (`PRINTER_INFO_6`) and print-job status (`JOB_INFO_1`). It reports paper out, paper jam, offline/unavailable, cover open, low/empty toner, and generic spooler or job errors only when Windows reports those flags. Ink/toner and paper details depend on the installed printer driver; a missing status flag is not treated as proof that the hardware is error-free.

A submitted job remains pending until Windows reports `JOB_STATUS_PRINTED`. A queue submission alone is not treated as successful printing. If the printer status cannot be read, a job reports an error, or its completion cannot be verified, the paid transaction stays locked and the kiosk displays a non-dismissible attendant warning. It does not resubmit the job or reset the transaction. The attendant should use the transaction ID and job details in `logs/kiosk.log`, inspect the Windows queue and physical output for partial pages, resolve the device issue, and reconcile the payment before restarting the kiosk or authorizing another print.
