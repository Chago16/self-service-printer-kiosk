import asyncio
from unittest.mock import patch

import pytest

from app.config import settings as settings_module
from app.config.settings import KioskSettings
from app.modules.retrieval.bluetooth import obex as obex_module
from app.modules.retrieval.bluetooth.obex import OBEXObjectPushSession
from app.modules.retrieval.bluetooth.service import (
    BLUETOOTH_ASSISTANCE_STATUS,
    BLUETOOTH_STOPPED_STATUS,
    NO_BLUETOOTH_STATUS,
    BluetoothRetrievalService,
)
from app.ui.web_bridge import KioskBridge


def _packet(opcode: int, payload: bytes = b"") -> bytes:
    length = len(payload) + 3
    return bytes((opcode,)) + length.to_bytes(2, "big") + payload


def _name_header(filename: str) -> bytes:
    value = (filename + "\x00").encode("utf-16-be")
    return b"\x01" + (len(value) + 3).to_bytes(2, "big") + value


def _length_header(length: int) -> bytes:
    return b"\xC3" + length.to_bytes(4, "big")


def _body_header(identifier: int, content: bytes) -> bytes:
    return bytes((identifier,)) + (len(content) + 3).to_bytes(2, "big") + content


def _connect(session: OBEXObjectPushSession) -> None:
    response, saved_path, disconnected = session.process_packet(
        _packet(0x80, b"\x10\x00\x10\x00")
    )
    assert response[0] == 0xA0
    assert saved_path is None
    assert not disconnected


def test_receives_segmented_pdf_and_saves_it_atomically(tmp_path) -> None:
    content = b"%PDF-1.7 kiosk test"
    settings = KioskSettings(uploads_directory=tmp_path)
    session = OBEXObjectPushSession(settings)
    _connect(session)

    response, saved_path, disconnected = session.process_packet(
        _packet(
            0x02,
            _name_header("receipt.pdf")
            + _length_header(len(content))
            + _body_header(0x48, content[:8]),
        )
    )
    assert response[0] == 0x90
    assert saved_path is None
    assert not disconnected
    assert not list(tmp_path.glob("*.pdf"))

    response, saved_path, disconnected = session.process_packet(
        _packet(0x82, _body_header(0x49, content[8:]))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / "receipt.pdf"
    assert saved_path.read_bytes() == content
    assert not disconnected
    assert not list(tmp_path.glob("*.part"))


@pytest.mark.parametrize("filename", ["document.doc", "document.docx"])
def test_receives_word_documents(tmp_path, filename: str) -> None:
    content = b"word document"
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, disconnected = session.process_packet(
        _packet(0x82, _name_header(filename) + _body_header(0x49, content))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / filename
    assert saved_path.read_bytes() == content
    assert not disconnected


def test_sanitizes_incoming_path_and_preserves_existing_file(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"existing")
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header(r"..\..\receipt.pdf") + _body_header(0x49, b"%PDF"))
    )

    assert response[0] == 0xA0
    assert saved_path == tmp_path / "receipt (1).pdf"
    assert (tmp_path / "receipt.pdf").read_bytes() == b"existing"
    assert saved_path.read_bytes() == b"%PDF"


def test_rejects_non_pdf_and_cleans_partial_file(tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("image.jpg") + _body_header(0x49, b"image"))
    )

    assert response[0] == 0xCF
    assert saved_path is None
    assert session.last_error == "Only supported document types can be received."
    assert list(tmp_path.iterdir()) == []


def test_rejects_file_over_size_limit(tmp_path) -> None:
    session = OBEXObjectPushSession(
        KioskSettings(uploads_directory=tmp_path, max_document_bytes=4)
    )
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("large.pdf") + _length_header(5))
    )

    assert response[0] == 0xCD
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_rejects_mismatched_transfer_length_and_removes_partial(tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)
    session.process_packet(
        _packet(0x02, _name_header("receipt.pdf") + _length_header(20) + _body_header(0x48, b"data"))
    )

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _body_header(0x49, b"more"))
    )

    assert response[0] == 0xC0
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_rejects_oversized_body_without_length_header(tmp_path) -> None:
    session = OBEXObjectPushSession(
        KioskSettings(uploads_directory=tmp_path, max_document_bytes=4)
    )
    _connect(session)

    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("large.pdf") + _body_header(0x49, b"12345"))
    )

    assert response[0] == 0xCD
    assert saved_path is None
    assert list(tmp_path.iterdir()) == []


def test_cleans_partial_file_when_atomic_publish_fails(monkeypatch, tmp_path) -> None:
    session = OBEXObjectPushSession(KioskSettings(uploads_directory=tmp_path))
    _connect(session)

    def fail_link(source, destination) -> None:
        raise PermissionError("test publish failure")

    monkeypatch.setattr(obex_module.os, "link", fail_link)
    response, saved_path, _ = session.process_packet(
        _packet(0x82, _name_header("receipt.pdf") + _body_header(0x49, b"%PDF"))
    )

    assert response[0] == 0xD0
    assert saved_path is None
    assert session.last_error == "Unable to save the incoming Bluetooth file."
    assert list(tmp_path.iterdir()) == []


def test_lists_only_supported_documents(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"pdf")
    (tmp_path / "report.doc").write_bytes(b"doc")
    (tmp_path / "report.docx").write_bytes(b"docx")
    (tmp_path / "photo.jpg").write_bytes(b"image")

    documents = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path)).list_documents()

    assert [path.name for path in documents] == ["receipt.pdf", "report.doc", "report.docx"]


def test_only_configured_file_types_can_be_published(tmp_path) -> None:
    (tmp_path / "receipt.pdf").write_bytes(b"pdf")
    (tmp_path / "photo.jpg").write_bytes(b"image")
    settings = KioskSettings(
        uploads_directory=tmp_path,
        supported_extensions=(".jpg",),
    )

    assert [path.name for path in BluetoothRetrievalService(settings).list_documents()] == [
        "photo.jpg"
    ]


def test_packaged_paths_use_local_app_data(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(settings_module.sys, "frozen", True, raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    monkeypatch.delenv("KIOSK_UPLOADS_DIRECTORY", raising=False)
    monkeypatch.delenv("KIOSK_TEMP_DIRECTORY", raising=False)
    monkeypatch.delenv("KIOSK_TRANSACTIONS_DIRECTORY", raising=False)

    settings = KioskSettings(_env_file=None)

    assert settings.uploads_directory == tmp_path / "SelfServicePrinterKiosk" / "uploads"
    assert settings.temp_directory == tmp_path / "SelfServicePrinterKiosk" / "session_data"
    assert settings.transactions_directory == (
        tmp_path / "SelfServicePrinterKiosk" / "transactions"
    )


def test_non_windows_receiver_reports_no_bluetooth(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr("app.modules.retrieval.bluetooth.service.sys.platform", "linux")
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    service.start()

    assert service.status == NO_BLUETOOTH_STATUS


def test_receiver_starts_off_and_returns_to_off_when_stopped(tmp_path) -> None:
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    assert service.status == BLUETOOTH_STOPPED_STATUS

    service.stop()

    assert service.status == BLUETOOTH_STOPPED_STATUS


def test_bridge_starts_bluetooth_receiver_on_demand(tmp_path) -> None:
    settings = KioskSettings(
        temp_directory=tmp_path / "session_data",
        uploads_directory=tmp_path / "uploads",
        payment_adapter="mock",
        printer_adapter="mock",
    )
    with (
        patch("app.ui.web_bridge.BluetoothRetrievalService.start") as start,
        patch("app.ui.web_bridge.BluetoothRetrievalService.stop") as stop,
    ):
        bridge = KioskBridge(settings)
        start.assert_not_called()

        bridge.startBluetoothReceiver()
        start.assert_called_once()

        bridge.stopBluetoothReceiver()
        stop.assert_called_once()


def test_missing_bluetooth_radio_reports_friendly_status(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr("app.modules.retrieval.bluetooth.service.sys.platform", "win32")
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))
    monkeypatch.setattr(service, "_has_bluetooth_radio", lambda: False)

    service.start()

    assert service.status == "No bluetooth detected"
    assert service._thread is None


def test_bluetooth_receiver_start_failure_reports_assistance(monkeypatch, tmp_path) -> None:
    service = BluetoothRetrievalService(KioskSettings(uploads_directory=tmp_path))

    def fail_to_run(coroutine):
        coroutine.close()
        raise RuntimeError("WinRT failure")

    with patch.object(asyncio, "run", side_effect=fail_to_run):
        service._run_server()

    assert service.status == BLUETOOTH_ASSISTANCE_STATUS
