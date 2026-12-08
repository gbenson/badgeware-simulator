from dataclasses import dataclass, field
from secrets import token_hex


@dataclass
class _DisplaySurface:
    width: int
    height: int

    def __post_init__(self) -> None:
        self.id = f"{type(self).__name__.lstrip('_')}-{token_hex(12)}".encode()


class _NilSurface(_DisplaySurface):
    def __init__(self) -> None:
        super().__init__(0, 0)


@dataclass
class Display:
    _surface: _DisplaySurface = field(default_factory=_NilSurface)

    def set_size(self, width: int, height: int) -> None:
        if width == self.width and height == self.height:
            return
        self._surface = _DisplaySurface(width, height)
        assert self.width == width
        assert self.height == height

    @property
    def width(self) -> int:
        return self._surface.width

    @property
    def height(self) -> int:
        return self._surface.height

    def __buffer__(self, flags: int, /) -> memoryview:
        return memoryview(self._surface.id)  # N.B. not a buffer!


@dataclass(frozen=True)
class Simulator:
    display: Display = field(default_factory=Display)


simulator = Simulator()
