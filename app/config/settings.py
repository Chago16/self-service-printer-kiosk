import os
import sys
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_data_directory(name: str, development_path: Path) -> Path:
    local_app_data = os.environ.get("LOCALAPPDATA")
    if getattr(sys, "frozen", False) and local_app_data:
        return Path(local_app_data) / "SelfServicePrinterKiosk" / name
    return development_path


class KioskSettings(BaseSettings):
    fullscreen: bool = True
    idle_timeout_seconds: int = 310
    temp_directory: Path = Field(
        default_factory=lambda: _default_data_directory("session_data", Path("session_data"))
    )
    transactions_directory: Path = Field(
        default_factory=lambda: _default_data_directory(
            "transactions",
            Path("transactions"),
        )
    )
    uploads_directory: Path = Field(
        default_factory=lambda: _default_data_directory(
            "uploads",
            Path("Python Kiosk Demo Price Analyzer") / "uploads",
        )
    )
    supported_extensions: tuple[str, ...] = (".pdf", ".doc", ".docx")
    max_document_bytes: int = 50 * 1024 * 1024
    render_dpi: int = 150
    min_color_saturation: int = 25
    min_color_value: int = 40
    payment_adapter: str = "esp32"
    coin_reader_port: str = "COM3"
    coin_reader_baudrate: int = 115200
    printer_adapter: str = "windows"
    printer_name: str | None = None

    model_config = SettingsConfigDict(
        env_prefix="KIOSK_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


def load_settings() -> KioskSettings:
    return KioskSettings()

