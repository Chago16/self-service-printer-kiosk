from app.storage.session_storage import cleanup_stale_sessions
from app.config.settings import load_settings


def main() -> None:
    settings = load_settings()
    print(f"Removed {cleanup_stale_sessions(settings.temp_directory)} stale sessions")


if __name__ == "__main__":
    main()
