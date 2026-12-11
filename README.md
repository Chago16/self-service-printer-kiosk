# Self-Service Printer Kiosk

Kiosk architecture implemented with PySide6, Qt WebEngine, HTML/CSS/JavaScript, and a modular Python backend.

## Run

Create and activate a virtual environment from the project root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

If PowerShell reports that script execution is disabled, allow scripts for the
current session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Then start the kiosk:

```powershell
python -m app.main
```

## USB files

The USB option detects Windows removable drives and lets users browse folders.
It lists PDF, Word (`.doc`, `.docx`), OpenDocument (`.odt`), rich-text (`.rtf`),
and plain-text (`.txt`) files. Selecting a PDF, DOC, or DOCX opens the pricing
summary with per-page color detection and print estimates. PDFs are analyzed
directly; DOC/DOCX documents are converted using a local LibreOffice or
Microsoft Word installation. Bluetooth-received documents open the same
summary when they arrive.

## Scan a document

The Scan option uses Windows Image Acquisition (WIA) to capture a page from the
connected scanner, then opens the same per-page pricing summary used for USB
and Bluetooth documents. The scanned PDF is temporary and is removed when the
summary is closed. The Epson L3250 is supported when its Windows scanner driver
is installed.

## Print a document

After payment is confirmed, select **Print Document** to send the priced pages
to the configured Windows printer (the Windows default printer when
`KIOSK_PRINTER_NAME` is unset). Page range, orientation, and grayscale choices
from the pricing summary are applied to the print job. Set
`KIOSK_PRINTER_ADAPTER=mock` for development without physical printing.
After a Bluetooth print is submitted and the print screen is finished, completed
files in the Bluetooth receive folder are removed. In-progress `.part` transfers
are left untouched.

## Test

```powershell
pytest
```

Cash payment uses the ESP32 coin selector by default. The kiosk opens and monitors the serial reader automatically; no separate coin-reader script or MicroPython installation is needed on Windows. Configure `KIOSK_COIN_READER_PORT` and `KIOSK_COIN_READER_BAUDRATE` for the connected device. If the configured port is not present, the kiosk attempts to identify supported USB serial adapters and reconnects after disconnects. Automated tests use the mock payment adapter.
Document analysis and pricing use the demo's PDF analysis approach.

