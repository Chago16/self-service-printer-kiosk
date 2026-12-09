from dataclasses import dataclass


@dataclass(frozen=True)
class PrintOptions:
    page_numbers: tuple[int, ...] = ()
    orientation: str = "portrait"
    color_mode: str = "color"


@dataclass(frozen=True)
class PrintStatus:
    status: str
    progress: int = 0
    message: str = ""
