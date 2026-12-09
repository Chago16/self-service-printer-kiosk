from pathlib import Path


def cleanup_stale_sessions(root: Path) -> int:
    if not root.exists():
        return 0
    from app.core.transaction.cleanup import cleanup_directory

    removed = 0
    for child in root.iterdir():
        if child.is_dir():
            cleanup_directory(child)
            removed += 1
    return removed
