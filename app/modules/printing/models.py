from dataclasses import dataclass


@dataclass(frozen=True)
class PrintOptions:
    page_numbers: tuple[int, ...] = ()
    orientation: str = "portrait"
    color_mode: str = "color"
    job_token: str | None = None


@dataclass(frozen=True)
class PrintStatus:
    status: str
    progress: int = 0
    message: str = ""
    job_token: str | None = None
    issue_code: str | None = None
