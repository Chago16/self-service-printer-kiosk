import os
import tempfile
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import BinaryIO

from app.config.settings import KioskSettings

_OBEX_SUCCESS = 0xA0
_OBEX_CONTINUE = 0x90
_OBEX_BAD_REQUEST = 0xC0
_OBEX_REQUEST_TOO_LARGE = 0xCD
_OBEX_UNSUPPORTED_MEDIA = 0xCF
_OBEX_NOT_IMPLEMENTED = 0xD1


class _RejectedRequest(Exception):
    def __init__(self, response_code: int, message: str) -> None:
        self.response_code = response_code
        self.message = message


@dataclass
class _PendingFile:
    name: str
    temporary_path: Path
    stream: BinaryIO
    expected_length: int | None
    received_length: int = 0


class OBEXObjectPushSession:
    def __init__(self, settings: KioskSettings) -> None:
        self.settings = settings
        self._connected = False
        self._pending: _PendingFile | None = None
        self.last_error = ""

    def process_packet(self, packet: bytes) -> tuple[bytes, Path | None, bool]:
        if len(packet) < 3 or int.from_bytes(packet[1:3], "big") != len(packet):
            return self._response(_OBEX_BAD_REQUEST), None, False

        opcode = packet[0]
        payload = packet[3:]
        if opcode == 0x80:
            return self._connect(payload), None, False
        if opcode == 0x81:
            self.close()
            return self._response(_OBEX_SUCCESS), None, True
        if opcode == 0xFF:
            self.close()
            return self._response(_OBEX_SUCCESS), None, False
        if opcode in (0x02, 0x82):
            try:
                saved_path = self._put(payload, final=opcode == 0x82)
            except _RejectedRequest as error:
                self.close()
                self.last_error = error.message
                return self._response(error.response_code), None, False
            except OSError:
                self.close()
                self.last_error = "Unable to save the incoming Bluetooth file."
                return self._response(0xD0), None, False
            return (
                self._response(_OBEX_SUCCESS if opcode == 0x82 else _OBEX_CONTINUE),
                saved_path,
                False,
            )
        return self._response(_OBEX_NOT_IMPLEMENTED), None, False

    def close(self) -> None:
        pending = self._pending
        self._pending = None
        if pending is None:
            return
        pending.stream.close()
        pending.temporary_path.unlink(missing_ok=True)

    def _connect(self, payload: bytes) -> bytes:
        if len(payload) < 4:
            return self._response(_OBEX_BAD_REQUEST)
        self._connected = True
        connect_response = b"\x10\x00\xff\xff"
        return self._response(_OBEX_SUCCESS, connect_response)

    def _put(self, payload: bytes, final: bool) -> Path | None:
        if not self._connected:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer was not initialized.")
        headers = self._parse_headers(payload)
        name_header = next((value for identifier, value in headers if identifier == 0x01), None)

        if self._pending is None:
            if name_header is None:
                raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no file name.")
            name = self._sanitize_name(name_header)
            if Path(name).suffix.lower() not in {
                extension.lower() for extension in self.settings.supported_extensions
            }:
                raise _RejectedRequest(
                    _OBEX_UNSUPPORTED_MEDIA,
                    "Only supported document types can be received.",
                )
            expected_length = self._header_length(headers)
            if expected_length is not None and expected_length > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            self._pending = self._create_pending_file(name, expected_length)
        elif name_header is not None and self._sanitize_name(name_header) != self._pending.name:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file name changed mid-transfer.")

        pending = self._pending
        if pending is None:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no active file.")

        packet_length = self._header_length(headers)
        if packet_length is not None:
            if pending.expected_length is not None and packet_length != pending.expected_length:
                raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file length changed mid-transfer.")
            if packet_length > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            pending.expected_length = packet_length

        for identifier, value in headers:
            if identifier not in (0x48, 0x49):
                continue
            if pending.received_length + len(value) > self.settings.max_document_bytes:
                raise _RejectedRequest(
                    _OBEX_REQUEST_TOO_LARGE,
                    "The Bluetooth file exceeds the kiosk size limit.",
                )
            pending.stream.write(value)
            pending.received_length += len(value)

        if not final:
            return None
        if pending.received_length == 0 or (
            pending.expected_length is not None
            and pending.received_length != pending.expected_length
        ):
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file length is invalid.")
        return self._finish_pending_file()

    def _parse_headers(self, payload: bytes) -> list[tuple[int, bytes]]:
        headers: list[tuple[int, bytes]] = []
        offset = 0
        while offset < len(payload):
            identifier = payload[offset]
            kind = identifier & 0xC0
            if kind in (0x00, 0x40):
                if offset + 3 > len(payload):
                    raise _RejectedRequest(
                        _OBEX_BAD_REQUEST,
                        "Bluetooth OBEX header is truncated.",
                    )
                header_length = int.from_bytes(payload[offset + 1 : offset + 3], "big")
                if header_length < 3 or offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 3 : offset + header_length]
            elif kind == 0x80:
                header_length = 2
                if offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 1 : offset + 2]
            else:
                header_length = 5
                if offset + header_length > len(payload):
                    raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth OBEX header is malformed.")
                value = payload[offset + 1 : offset + 5]
            headers.append((identifier, value))
            offset += header_length
        return headers

    def _header_length(self, headers: list[tuple[int, bytes]]) -> int | None:
        value = next((value for identifier, value in headers if identifier == 0xC3), None)
        return int.from_bytes(value, "big") if value is not None else None

    def _sanitize_name(self, value: bytes) -> str:
        try:
            received_name = value.decode("utf-16-be").rstrip("\x00")
        except UnicodeDecodeError as error:
            raise _RejectedRequest(
                _OBEX_BAD_REQUEST,
                "Bluetooth file name is not valid Unicode.",
            ) from error
        received_name = PureWindowsPath(received_name.replace("/", "\\")).name
        filename = "".join(
            "_" if character in '<>:"/\\|?*' or ord(character) < 32 else character
            for character in received_name
        ).strip(" .")
        if not filename or filename in {".", ".."}:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth file name is invalid.")
        if len(filename) > 180:
            suffix = Path(filename).suffix
            filename = f"{Path(filename).stem[: 180 - len(suffix)]}{suffix}"
        if Path(filename).stem.upper() in {
            "CON",
            "PRN",
            "AUX",
            "NUL",
            *(f"COM{index}" for index in range(1, 10)),
            *(f"LPT{index}" for index in range(1, 10)),
        }:
            filename = f"_{filename}"
        return filename

    def _create_pending_file(self, name: str, expected_length: int | None) -> _PendingFile:
        directory = self.settings.uploads_directory
        directory.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=".bluetooth-",
            suffix=".part",
            dir=directory,
        )
        try:
            stream = os.fdopen(descriptor, "wb")
        except OSError:
            os.close(descriptor)
            Path(temporary_name).unlink(missing_ok=True)
            raise
        return _PendingFile(name, Path(temporary_name), stream, expected_length)

    def _finish_pending_file(self) -> Path:
        pending = self._pending
        if pending is None:
            raise _RejectedRequest(_OBEX_BAD_REQUEST, "Bluetooth transfer has no active file.")
        pending.stream.flush()
        os.fsync(pending.stream.fileno())
        pending.stream.close()
        destination = self._unique_destination(pending)
        pending.temporary_path.unlink()
        self._pending = None
        return destination

    def _unique_destination(self, pending: _PendingFile) -> Path:
        directory = self.settings.uploads_directory
        path = directory / pending.name
        index = 0
        while True:
            try:
                os.link(pending.temporary_path, path)
            except FileExistsError:
                index += 1
                path = directory / (
                    f"{Path(pending.name).stem} ({index}){Path(pending.name).suffix}"
                )
                continue
            return path

    def _response(self, code: int, payload: bytes = b"") -> bytes:
        packet_length = len(payload) + 3
        return bytes((code,)) + packet_length.to_bytes(2, "big") + payload
