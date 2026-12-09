import logging


def log_exception(error: Exception) -> None:
    logging.getLogger("kiosk").exception("Unhandled kiosk error: %s", error)

