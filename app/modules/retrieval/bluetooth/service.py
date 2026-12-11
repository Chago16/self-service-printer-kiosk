import asyncio
import ctypes
import logging
import sys
import threading
from pathlib import Path
from typing import Any

from app.config.settings import KioskSettings
from app.core.errors.exceptions import HardwareError
from app.modules.retrieval.bluetooth.obex import OBEXObjectPushSession

logger = logging.getLogger(__name__)

NO_BLUETOOTH_STATUS = "No bluetooth detected"
BLUETOOTH_ASSISTANCE_STATUS = "Bluetooth not turned on, ask for assistance."
BLUETOOTH_STOPPED_STATUS = "Bluetooth receiver is off."


class BluetoothRetrievalService:
    def __init__(self, settings: KioskSettings) -> None:
        self.settings = settings
        self._status = BLUETOOTH_STOPPED_STATUS
        self._status_lock = threading.Lock()
        self._thread: threading.Thread | None = None
        self._loop: asyncio.AbstractEventLoop | None = None
        self._shutdown: asyncio.Event | None = None
        self._stop_requested = threading.Event()

    @property
    def status(self) -> str:
        with self._status_lock:
            return self._status

    def start(self) -> None:
        if sys.platform != "win32":
            self._set_status(NO_BLUETOOTH_STATUS)
            return

        if self._thread and self._thread.is_alive():
            return

        try:
            if not self._has_bluetooth_radio():
                self._set_status(NO_BLUETOOTH_STATUS)
                return
        except OSError:
            logger.exception("Could not detect a Windows Bluetooth radio")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return

        try:
            self.settings.uploads_directory.mkdir(parents=True, exist_ok=True)
        except OSError:
            logger.exception("Could not access the Bluetooth receive folder")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return

        self._stop_requested.clear()
        self._set_status("Bluetooth receiver is starting.")
        self._thread = threading.Thread(
            target=self._run_server, name="Bluetooth OPP receiver", daemon=True
        )
        self._thread.start()

    def restart(self) -> None:
        self.stop()
        if self._thread and self._thread.is_alive():
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            raise HardwareError("Bluetooth receiver is still stopping; try again shortly.")
        self.start()

    def stop(self) -> None:
        self._stop_requested.set()
        loop = self._loop
        shutdown = self._shutdown
        if loop and shutdown:
            loop.call_soon_threadsafe(shutdown.set)
        thread = self._thread
        if thread and thread is not threading.current_thread():
            thread.join(timeout=3)
        if thread and thread.is_alive():
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
            return
        self._thread = None
        self._set_status(BLUETOOTH_STOPPED_STATUS)

    def _run_server(self) -> None:
        try:
            asyncio.run(self._serve())
        except Exception:
            logger.exception("Bluetooth OPP receiver stopped unexpectedly")
            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
        finally:
            self._loop = None
            self._shutdown = None

    async def _serve(self) -> None:
        from winrt.windows.devices.bluetooth.rfcomm import (
            RfcommServiceId,
            RfcommServiceProvider,
        )
        from winrt.windows.networking.sockets import (
            SocketProtectionLevel,
            StreamSocketListener,
        )

        loop = asyncio.get_running_loop()
        shutdown = asyncio.Event()
        self._loop = loop
        self._shutdown = shutdown
        provider = await RfcommServiceProvider.create_async(RfcommServiceId.obex_object_push)
        listener = StreamSocketListener()
        active = False
        tasks: set[asyncio.Task[None]] = set()

        def schedule_connection(sender: Any, event: Any) -> None:
            client = event.socket

            def accept() -> None:
                nonlocal active
                if active or shutdown.is_set():
                    client.close()
                    return

                active = True
                provider.stop_advertising()
                task = asyncio.create_task(self._receive_connection(client))
                tasks.add(task)

                def complete(finished: asyncio.Task[None]) -> None:
                    nonlocal active
                    tasks.discard(finished)
                    active = False
                    if not shutdown.is_set():
                        try:
                            provider.start_advertising(listener, True)
                        except Exception:
                            logger.exception("Unable to resume Bluetooth OPP advertising")
                            self._set_status(BLUETOOTH_ASSISTANCE_STATUS)
                        else:
                            if not self.status.startswith(
                                (
                                    "Received ",
                                    "Transfer rejected:",
                                    "Bluetooth transfer failed:",
                                    "Bluetooth transfer interrupted:",
                                )
                            ):
                                self._set_status("Ready to receive a Bluetooth file.")

                task.add_done_callback(complete)

            loop.call_soon_threadsafe(accept)

        event_token = listener.add_connection_received(schedule_connection)
        try:
            await listener.bind_service_name_async(
                provider.service_id.as_string(),
                SocketProtectionLevel.BLUETOOTH_ENCRYPTION_ALLOW_NULL_AUTHENTICATION,
            )
            provider.start_advertising(listener, True)
            self._set_status("Ready to receive a Bluetooth file.")
            if self._stop_requested.is_set():
                shutdown.set()
            await shutdown.wait()
        finally:
            provider.stop_advertising()
            listener.remove_connection_received(event_token)
            listener.close()
            for task in tasks:
                task.cancel()
            if tasks:
                await asyncio.gather(*tasks, return_exceptions=True)

    async def _receive_connection(self, client: Any) -> None:
        from winrt.windows.storage.streams import DataReader, DataWriter

        session = OBEXObjectPushSession(self.settings)
        reader = DataReader(client.input_stream)
        writer = DataWriter(client.output_stream)
        last_saved_path: Path | None = None
        try:
            self._set_status("Receiving a Bluetooth transfer...")
            while True:
                packet = await self._read_packet(reader)
                response, saved_path, disconnected = session.process_packet(packet)
                await self._write_packet(writer, response)
                if session.last_error:
                    self._set_status(f"Transfer rejected: {session.last_error}")
                    return
                if saved_path:
                    last_saved_path = saved_path
                    self._set_status(f"Received {saved_path.name}. Ready for another file.")
                if disconnected:
                    return
        except (ConnectionError, OSError) as error:
            if last_saved_path is not None:
                self._set_status(f"Received {last_saved_path.name}. Ready for another file.")
            else:
                self._set_status(f"Bluetooth transfer interrupted: {error}")
        except Exception as error:
            logger.exception("Bluetooth OPP transfer failed")
            self._set_status(f"Bluetooth transfer failed: {error}")
        finally:
            session.close()
            reader.close()
            writer.close()
            client.close()

    async def _read_packet(self, reader: Any) -> bytes:
        header = await self._read_exact(reader, 3)
        packet_length = int.from_bytes(header[1:3], "big")
        if packet_length < 3 or packet_length > 65535:
            raise ConnectionError("Invalid Bluetooth OBEX packet length.")
        return header + await self._read_exact(reader, packet_length - 3)

    async def _read_exact(self, reader: Any, size: int) -> bytes:
        if size == 0:
            return b""
        loaded = await reader.load_async(size)
        if loaded != size:
            raise ConnectionError("Bluetooth device closed the transfer.")
        buffer = bytearray(size)
        reader.read_bytes(buffer)
        return bytes(buffer)

    async def _write_packet(self, writer: Any, packet: bytes) -> None:
        writer.write_bytes(packet)
        await writer.store_async()
        await writer.flush_async()

    def _set_status(self, status: str) -> None:
        with self._status_lock:
            self._status = status

    @staticmethod
    def _has_bluetooth_radio() -> bool:
        class FindRadioParams(ctypes.Structure):
            _fields_ = [("size", ctypes.c_ulong)]

        bluetooth_api = ctypes.WinDLL("bthprops.cpl", use_last_error=True)
        find_first_radio = bluetooth_api.BluetoothFindFirstRadio
        find_first_radio.argtypes = [
            ctypes.POINTER(FindRadioParams),
            ctypes.POINTER(ctypes.c_void_p),
        ]
        find_first_radio.restype = ctypes.c_void_p
        close_radio_search = bluetooth_api.BluetoothFindRadioClose
        close_radio_search.argtypes = [ctypes.c_void_p]
        close_radio_search.restype = ctypes.c_bool

        params = FindRadioParams(ctypes.sizeof(FindRadioParams))
        radio = ctypes.c_void_p()
        search_handle = find_first_radio(ctypes.byref(params), ctypes.byref(radio))
        if not search_handle:
            return False
        try:
            return radio.value is not None
        finally:
            close_radio_search(search_handle)

    def list_documents(self) -> list[Path]:
        directory = self.settings.uploads_directory
        if not directory.exists():
            return []
        return sorted(
            (
                path
                for path in directory.iterdir()
                if path.is_file() and path.suffix.lower() in self.settings.supported_extensions
            ),
            key=lambda path: path.name.casefold(),
        )
