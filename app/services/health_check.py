import logging


def log_startup_health() -> None:
    logging.getLogger("kiosk").info("Kiosk startup health check completed")
