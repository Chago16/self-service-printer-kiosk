class HardwareRegistry:
    def __init__(self) -> None:
        self._items: dict[str, object] = {}

    def register(self, name: str, implementation: object) -> None:
        self._items[name] = implementation

    def get(self, name: str) -> object:
        return self._items[name]
