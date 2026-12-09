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

## Test

```powershell
pytest
```

Hardware implementations are interfaces until the installed device SDK/protocol is selected. Document analysis and pricing are functional using the demo's PDF analysis approach.

