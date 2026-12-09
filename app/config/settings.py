from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class KioskSettings(BaseSettings):
    fullscreen: bool = True
    idle_timeout_seconds: int = 180
    temp_directory: Path = Path("session_data")
    uploads_directory: Path = Path("Python Kiosk Demo Price Analyzer") / "uploads"
    supported_extensions: tuple[str, ...] = (".pdf",)
    max_document_bytes: int = 50 * 1024 * 1024
    render_dpi: int = 150
    min_color_saturation: int = 25
    min_color_value: int = 40

    model_config = SettingsConfigDict(
        env_prefix="KIOSK_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


def load_settings() -> KioskSettings:
    return KioskSettings()

