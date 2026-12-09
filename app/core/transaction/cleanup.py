import shutil
from pathlib import Path


def cleanup_directory(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
