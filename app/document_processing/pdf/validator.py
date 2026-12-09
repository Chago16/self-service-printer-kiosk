from pathlib import Path


def validate_pdf_path(path: Path, max_bytes: int, allowed_extensions: tuple[str, ...]) -> None:
    if not path.is_file():
        raise ValueError("Selected document does not exist.")
    if path.suffix.lower() not in allowed_extensions:
        raise ValueError("Selected document type is not supported.")
    if path.stat().st_size > max_bytes:
        raise ValueError("Selected document is too large.")
