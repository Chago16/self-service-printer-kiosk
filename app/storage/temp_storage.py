from pathlib import Path
from uuid import UUID


def create_temp_directory(root: Path, session_id: UUID) -> Path:
    path = root / str(session_id)
    path.mkdir(parents=True, exist_ok=True)
    return path
