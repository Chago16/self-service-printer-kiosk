import json
from decimal import Decimal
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
                temp_directory=tmp_path / "session_data",
                uploads_directory=tmp_path / "bluetooth_uploads",
                payment_adapter="mock",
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
    transaction.document_name = document_path.name
    transaction.original_printing_cost = Decimal("10.25")
    transaction.rounding_adjustment = Decimal("0.25")
    transaction.amount_due = Decimal("10.50")
    transaction.amount_received = Decimal("10.50")
    bridge._selected_print_pages = (1,)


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
        bridge.usb,
        "list_devices",
        return_value=[Path("E:\\")],
    ), patch.object(
        bridge.printing,
        "print_document",
        return_value=PrintStatus(status="submitted", message="Print job sent."),
    ):
        printed = json.loads(bridge.printDocument())
        assert printed["completed"] is True
        assert printed_file.exists()

        finished = json.loads(bridge.finishTransaction())

    assert finished["finished"] is True
    assert finished["usb_removal_required"] is True
    assert not printed_file.exists()
    assert not other_file.exists()
    assert not temporary_note.exists()
    assert pending_transfer.exists()
    records = [
        json.loads(line)
        for line in (bridge.settings.temp_directory / "transactions.jsonl").read_text(
            encoding="utf-8"
        ).splitlines()
    ]
    assert len(records) == 1
    assert records[0]["event"] == "print_sale"
    assert records[0]["original_printing_cost"] == "10.25"
    assert records[0]["rounding_adjustment"] == "0.25"
    assert records[0]["final_payable_amount"] == "10.50"
    assert records[0]["amount_received"] == "10.50"


def test_any_successful_print_removes_bluetooth_receive_files(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "stale-received.pdf"
    uploaded_file.write_bytes(b"remove after the session ends")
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

    assert not uploaded_file.exists()


def test_cancelling_payment_cleans_bluetooth_files_and_requests_usb_removal(
    bridge: KioskBridge,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "received.pdf"
    uploaded_file.write_bytes(b"received document")
    transaction = bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)
    bridge.transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.amount_due = Decimal("5.00")
    bridge.payment.start()

    with patch.object(bridge.usb, "list_devices", return_value=[Path("F:\\")]):
        cancelled = json.loads(bridge.cancelPaymentTransaction())

    assert cancelled["cancelled"] is True
    assert cancelled["usb_removal_required"] is True
    assert not uploaded_file.exists()
    assert bridge.transactions.current is None


def test_inactivity_cleans_bluetooth_files_and_checks_for_usb_removal(
    bridge: KioskBridge,
) -> None:
    uploaded_file = bridge.settings.uploads_directory / "received.pdf"
    uploaded_file.write_bytes(b"received document")
    bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)

    with patch.object(bridge.usb, "list_devices", return_value=[]):
        expired = json.loads(bridge.expireInactiveSession())

    assert expired["expired"] is True
    assert expired["usb_removal_required"] is False
    assert not uploaded_file.exists()


def test_post_session_cleanup_waits_until_usb_drive_is_removed(
    bridge: KioskBridge,
) -> None:
    with patch.object(
        bridge.usb,
        "list_devices",
        side_effect=[[Path("F:\\")], []],
    ):
        waiting = json.loads(bridge.checkPostSessionCleanup())
        ready = json.loads(bridge.checkPostSessionCleanup())

    assert waiting["ready"] is False
    assert waiting["usb_removal_required"] is True
    assert ready["ready"] is True
    assert ready["usb_removal_required"] is False


def test_inactivity_expiry_returns_cash_and_resets_active_payment(
    bridge: KioskBridge,
) -> None:
    transaction = bridge.transactions.create()
    bridge.transactions.transition(KioskState.RETRIEVAL)
    bridge.transactions.transition(KioskState.PRICE_PROCESSING)
    transaction.amount_due = Decimal("5.00")
    bridge.payment.start()
    transaction.amount_received = Decimal("3.00")
    bridge.payment_idle_monitor.start()

    with patch.object(bridge.usb, "list_devices", return_value=[]):
        expired = json.loads(bridge.expireInactiveSession())

    assert expired["expired"] is True
    assert expired["returned_amount"] == "3.00"
    assert expired["usb_removal_required"] is False
    assert bridge.transactions.current is None
    assert not bridge.payment_idle_monitor.timer.isActive()


def test_inactivity_expiry_does_not_discard_a_paid_print_job(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)

    expired = json.loads(bridge.expireInactiveSession())

    assert "must be submitted" in expired["error"]
    assert bridge.transactions.current is not None
    assert bridge.transactions.current.state is KioskState.PRINTING


def test_failed_sale_recording_keeps_completed_transaction_for_retry(
    bridge: KioskBridge,
    tmp_path: Path,
) -> None:
    document = tmp_path / "paid.pdf"
    _create_pdf(document)
    _set_printing_state(bridge, document)
    bridge.transactions.transition(KioskState.COMPLETION)

    with patch("app.ui.web_bridge.append_audit_event", side_effect=OSError("disk full")):
        result = json.loads(bridge.finishTransaction())

    assert "could not be recorded" in result["error"]
    assert bridge.transactions.current is not None
    assert bridge.transactions.current.state is KioskState.COMPLETION
    assert not bridge.transactions.current.sale_recorded
