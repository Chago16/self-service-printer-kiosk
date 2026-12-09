from collections import defaultdict
from collections.abc import Callable

from app.core.events.models import KioskEvent


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Callable[[KioskEvent], None]]] = defaultdict(list)

    def subscribe(self, name: str, handler: Callable[[KioskEvent], None]) -> None:
        self._handlers[name].append(handler)

    def publish(self, event: KioskEvent) -> None:
        for handler in tuple(self._handlers[event.name]):
            handler(event)
