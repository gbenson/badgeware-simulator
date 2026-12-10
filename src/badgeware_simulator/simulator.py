from dataclasses import dataclass, field
from secrets import token_hex

from functools import cached_property

import pygame


@dataclass
class _DisplaySurface:
    width: int
    height: int
    depth: int

    def __post_init__(self) -> None:
        self.id = f"{type(self).__name__.lstrip('_')}-{token_hex(12)}".encode()

    @cached_property
    def _display(self) -> pygame.Surface:
        want_size = (self.width, self.height)
        if any(v < 1 for v in want_size):
            raise ValueError(want_size)

        if not pygame.get_init():
            pygame.init()

        display = pygame.display.set_mode(size=want_size, flags=pygame.SCALED)
        if (got_size := display.get_size()) != want_size:
            raise ValueError(got_size)

        return display

    @cached_property
    def _clip(self) -> pygame.Rect:
        return self._display.get_clip()

    @cached_property
    def surface(self) -> pygame.Surface:
        want_depth = self.depth
        kwargs = {} if want_depth < 1 else {"depth": want_depth}
        return pygame.Surface((self.width, self.height), **kwargs)

    def update(self) -> None:
        self._display.blit(self.surface, self._clip)
        pygame.display.flip()


class _NilSurface(_DisplaySurface):
    def __init__(self) -> None:
        super().__init__(0, 0, 0)


@dataclass
class Display:
    _surface: _DisplaySurface = field(default_factory=_NilSurface)

    def set_size(self, width: int, height: int) -> None:
        if width < 1 or height < 1:
            raise ValueError((width, height))
        if width == self.width and height == self.height:
            return
        self._surface = _DisplaySurface(width, height, self.depth)

    @property
    def width(self) -> int:
        return self._surface.width

    @property
    def height(self) -> int:
        return self._surface.height

    @property
    def depth(self) -> int:
        return self._surface.depth

    def __buffer__(self, flags: int, /) -> memoryview:
        return memoryview(self._surface.id)  # N.B. not a buffer!

    def surface_for(self, buffer: memoryview) -> pygame.Surface:
        ds = self._surface
        if ds.id == buffer:
            return ds.surface
        raise NotImplementedError  # pragma: no cover

    def update(self) -> None:
        self._surface.update()
        simulator._poll()


@dataclass(frozen=True)
class Simulator:
    display: Display = field(default_factory=Display)
    _events: list[pygame.event.Event] = field(default_factory=list)

    def _poll(self) -> None:
        while (event := pygame.event.poll()):
            if event.type == pygame.NOEVENT:
                break
            if event.type == pygame.QUIT:
                exit(0)
            self._events.append(event)


simulator = Simulator()
