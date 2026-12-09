from app.application import create_application


def main() -> int:
    application = create_application()
    return application.exec()


if __name__ == "__main__":
    raise SystemExit(main())

