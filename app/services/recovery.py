from pathlib import Path

from app.storage.session_storage import cleanup_stale_sessions


def recover_application(temp_directory: Path) -> int:
    return cleanup_stale_sessions(temp_directory)
