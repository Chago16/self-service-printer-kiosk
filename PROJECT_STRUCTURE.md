# Project Structure

This guide explains where to find the main parts of the Self-Service Printer Kiosk project.

## Top-Level Folder

```text
Self Service Printer Kiosk/
├── app/                         Python application source
├── deploy/                      Windows deployment configuration
├── docs/                        Architecture and operation documentation
├── scripts/                     Maintenance and build scripts
├── tests/                       Automated tests
├── Python Kiosk Demo Price Analyzer/
│                                Original PDF price analyzer demo
├── pyproject.toml               Project dependencies and Python settings
├── README.md                    Quick project overview
└── PROJECT_STRUCTURE.md         This navigation guide
```

## Application Entry Point

| Path | Purpose |
|---|---|
| `app/main.py` | Starts the application. |
| `app/application.py` | Creates the Qt application and main kiosk window. |
| `app/ui/main_window.py` | Displays the Qt desktop window and embedded web interface. |
| `app/ui/web_bridge.py` | Connects JavaScript with Python backend objects. |

## Main Application Files

```text
app/
├── main.py
├── application.py
├── config/                      Settings and hardware configuration
├── core/                        State, transaction, events, and errors
├── document_processing/         PDF and image document analysis
├── hardware/                    Shared hardware interfaces
├── modules/                     Main kiosk feature modules
├── services/                    Logging, recovery, idle, and health services
├── storage/                     Temporary files and session cleanup
└── ui/                          Desktop window and web interface
```

## Configuration

The `app/config/` folder contains application settings.

| File | Purpose |
|---|---|
| `app/config/settings.py` | Loads environment and application settings. |
| `app/config/kiosk.yaml` | Fullscreen, timeout, and document rules. |
| `app/config/pricing.yaml` | Printing and color-price configuration. |
| `app/config/hardware.yaml` | Enables devices and selects hardware adapters. |

## Core Application Logic

The `app/core/` folder contains behavior shared by every kiosk module.

| Folder | Purpose |
|---|---|
| `app/core/state_machine/` | Controls allowed kiosk workflow transitions. |
| `app/core/transaction/` | Stores the active customer's session data. |
| `app/core/events/` | Provides application event communication. |
| `app/core/errors/` | Defines and handles application errors. |

Typical workflow:

```text
Selection
  -> Document Retrieval
  -> Price Processing
  -> Payment
  -> Printing
  -> Completion
```

## Document Processing

The `app/document_processing/` folder contains file-analysis code.

- `pdf/analyzer.py` validates and analyzes PDF pages.
- `pdf/validator.py` checks file type, existence, and maximum size.
- `models.py` defines the data returned for each analyzed page.
- `image/` is reserved for future image processing features.

This folder is used by the pricing module and should not contain kiosk screen or hardware code.

## Feature Modules

The `app/modules/` folder contains the main product features.

### Selection

`app/modules/selection/`

Handles the initial USB, Bluetooth, and scan choices.

### Retrieval

`app/modules/retrieval/`

Contains document retrieval implementations:

| Folder | Purpose |
|---|---|
| `usb/` | Lists and retrieves files from USB storage. |
| `bluetooth/` | Windows Bluetooth OPP receiver, OBEX handling, and kiosk UI. |
| `scan/` | Placeholder for scanner communication. |

`models.py` defines a retrieved document. `service.py` contains shared retrieval behavior.

### Pricing

`app/modules/pricing/`

Contains:

- `rules.py` - B&W and color page pricing rules
- `calculator.py` - Calculates the final document price
- `models.py` - Pricing result data
- `controller.py` - Connects document analysis to transaction data
- `ui/` - Price summary and detailed breakdown resources

The demo pricing and PDF code patterns are implemented here and under `app/document_processing/`.

### Payment

`app/modules/payment/`

Contains:

- `controller.py` - Updates payment transaction state
- `service.py` - Processes payment business rules
- `models.py` - Payment event data
- `hardware/interface.py` - Required payment-device methods
- `hardware/mock.py` - Safe placeholder payment implementation
- `hardware/factory.py` - Creates the selected payment implementation
- `ui/` - Payment screen resources

Real payment device protocol code should be added through a concrete implementation of the hardware interface.

### Printing

`app/modules/printing/`

Contains:

- `controller.py` - Updates print status in the transaction
- `service.py` - Submits print jobs
- `models.py` - Print status data
- `hardware/interface.py` - Required printer methods
- `hardware/mock.py` - Safe placeholder printer implementation
- `hardware/factory.py` - Creates the selected printer implementation
- `ui/` - Preview, queue, and thank-you screen resources

Real printer SDK or protocol code should be added behind the printer interface.

## Hardware Abstraction

The `app/hardware/` folder contains common hardware contracts:

| Folder | Purpose |
|---|---|
| `usb/interface.py` | USB hardware contract |
| `bluetooth/interface.py` | Bluetooth hardware contract |
| `scanner/interface.py` | Scanner hardware contract |
| `payment/interface.py` | Payment hardware contract |
| `printer/interface.py` | Printer hardware contract |
| `registry.py` | Stores registered hardware implementations |

Concrete vendor implementations should remain isolated from UI and business modules.

## Frontend Files

The `app/ui/` folder contains the embedded kiosk interface.

```text
app/ui/
├── main_window.py
├── web_bridge.py
├── navigation.py
├── templates/
│   └── index.html
└── assets/
    ├── css/
    │   ├── base.css
    │   ├── components.css
    │   └── kiosk.css
    └── js/
        ├── common.js
        ├── webchannel.js
        └── router.js
```

- `templates/index.html` is the main kiosk web page.
- `assets/css/` controls layout and touch-friendly kiosk styling.
- `assets/js/` controls frontend navigation and Qt WebChannel communication.

## Storage and Services

| Folder | Purpose |
|---|---|
| `app/storage/` | Creates and cleans transaction temporary directories and audit files. |
| `app/services/logging.py` | Configures application logs. |
| `app/services/idle_monitor.py` | Tracks kiosk inactivity. |
| `app/services/recovery.py` | Cleans stale session data during recovery. |
| `app/services/health_check.py` | Performs startup health reporting. |

Logs are normally written under `logs/kiosk.log`.

## Tests

The `tests/` folder separates test types.

| Folder | Purpose |
|---|---|
| `tests/unit/` | Tests individual functions and classes. |
| `tests/integration/` | Tests document, payment, and printing workflows. |
| `tests/hardware/` | Reserved for real or simulated device tests. |
| `tests/fixtures/` | Reserved for PDF, image, and hardware test data. |

Run tests after installing development dependencies:

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Scripts

The `scripts/` folder contains maintenance utilities.

| File | Purpose |
|---|---|
| `build_windows.py` | Builds a Windows executable with PyInstaller. |
| `diagnose_kiosk.py` | Prints basic runtime information. |
| `collect_diagnostics.py` | Records a startup health event. |
| `reset_kiosk.py` | Removes stale session directories. |

## Deployment

The `deploy/` folder contains Windows deployment files.

- `scripts/build_windows.py` builds the PyInstaller desktop app and packages it as an MSIX with Bluetooth RFCOMM capability.
- `deploy/windows/Package.appxmanifest` declares the MSIX identity, full-trust desktop process, and Bluetooth OPP capability.
- `deploy/windows/install.ps1` installs a signed MSIX package.
- `deploy/windows/kiosk_task.xml` is a starting Windows Task Scheduler template.
- `deploy/environment/kiosk.env.example` shows environment setting examples.

## Documentation

The `docs/` folder contains operational documentation:

- `architecture.md` - Application architecture summary
- `hardware-integration.md` - Hardware adapter guidance
- `transaction-lifecycle.md` - Transaction workflow
- `deployment.md` - Windows deployment guidance
- `troubleshooting.md` - Common troubleshooting steps

## Original Demo

`Python Kiosk Demo Price Analyzer/` is the original reference project. It contains:

- `main.py` - Original demo menu and flow
- `pdf_analyzer.py` - Original PDF page analysis
- `pricing.py` - Original B&W and color pricing rules
- `requirements.txt` - Demo-only dependencies
- `uploads/` - Sample PDF documents

The demo is a reference source; the modular implementation should be maintained in `app/`.
