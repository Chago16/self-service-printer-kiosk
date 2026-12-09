import json
from pathlib import Path
from unittest.mock import patch

import pymupdf as fitz
import pytest

from app.config.settings import KioskSettings
from app.core.state_machine.states import KioskState
from app.modules.printing.models import PrintStatus
from app.modules.retrieval.usb.preview import PDFPreviewSession
from app.ui.web_bridge import KioskBridge


@pytest.fixture
def bridge(tmp_path: Path):
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start"),
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop"),
    ):
        instance = KioskBridge(
            KioskSettings(
                uploads_directory=tmp_path / "bluetooth_uploads",
                printer_adapter="mock",
            )
        )
        instance.settings.uploads_directory.mkdir()
        yield instance
        instance.stop()


def _create_pdf(path: Path) -> None:
    with fitz.open() as document:
        document.new_page()
        document.save(path)


def _set_printing_state(bridge: KioskBridge, document_path: Path) -> None:
    transaction = bridge.transactions.create()
    for state in (
        KioskState.RETRIEVAL,
        KioskState.PRICE_PROCESSING,
        KioskState.PAYMENT,
        KioskState.PRINTING,
    ):
        bridge.transactions.transition(state)
    transaction.document_path = document_path


def test_bluetooth_files_are_removed_after_successful_print_and_finish(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    upload_directory = bridge.settings.uploads_directory
    printed_file = upload_directory / "printed.pdf"
    other_file = upload_directory / "older-received-file.docx"
    pending_transfer = upload_directory / ".bluetooth-active.part"
    temporary_note = upload_directory / "temporary-note.tmp"
    _create_pdf(printed_file)
    other_file.write_bytes(b"received earlier")
    pending_transfer.write_bytes(b"incomplete transfer")
    temporary_note.write_bytes(b"temporary")

    bridge._summary_source = "bluetooth"
    bridge._preview_session = PDFPreviewSession(printed_file)
    _set_printing_state(bridge, printed_file)
    with patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(status="submitted", message="Print job sent."),
    ):
        printed = json.loads(bridge.printDocument())
        assert printed["completed"] is True
        assert printed_file.exists()

        finished = json.loads(bridge.finishTransaction())

    assert finished["finished"] is True
    assert not printed_file.exists()
    assert not other_file.exists()
    assert not temporary_note.exists()
    assert pending_transfer.exists()


def test_non_bluetooth_print_preserves_bluetooth_receive_files(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "received.pdf"
    uploaded_file.write_bytes(b"keep until a Bluetooth document is printed")
    document = tmp_path / "usb.pdf"
    _create_pdf(document)
    bridge._summary_source = "usb"
    _set_printing_state(bridge, document)

    with patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(status="submitted", message="Print job sent."),
    ):
        assert json.loads(bridge.printDocument())["completed"] is True
        assert json.loads(bridge.finishTransaction())["finished"] is True

    assert uploaded_file.exists()
