import logging
import os
import sys
from pathlib import Path


def configure_logging(directory: Path | None = None) -> None:
    if directory is None:
        local_app_data = os.environ.get("LOCALAPPDATA")
        if getattr(sys, "frozen", False) and local_app_data:
            directory = Path(local_app_data) / "SelfServicePrinterKiosk" / "logs"
        else:
            directory = Path("logs")
    directory.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        handlers=[
            logging.FileHandler(directory / "kiosk.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
