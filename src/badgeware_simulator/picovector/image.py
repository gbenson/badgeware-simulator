from typing import Self, overload

import pygame

from ..simulator import simulator

from .color import color
from .spritesheet import spritesheet
from .vec2 import vec2


class image:
    @overload
    def __init__(
            self,
            width: int,
            height: int,
            buffer: memoryview | None = None,
            /,
    ):
        ...

    @overload
    def __init__(self, *, _badgeware_simulator_only: pygame.Surface):
        ...

    def __init__(
            self,
            width: int | None = None,
            height: int | None = None,
            buffer: memoryview | None = None,
            *,
            _badgeware_simulator_only: pygame.Surface | None = None,
    ):
        if (surface := _badgeware_simulator_only) is not None:
            width, height = surface.get_size()
        elif buffer is None:
            raise NotImplementedError
        else:
            surface = simulator.display.surface_for(buffer)
            assert width == surface.get_width()
            assert height == surface.get_height()

        self.width = width
        self.height = height
        self._surface = surface
        self.pen: color | None = None

    @classmethod
    def load(cls, filename: str, /) -> Self:
        return cls(_badgeware_simulator_only=pygame.image.load(filename))

    def _subsurface(self, rect: pygame.Rect) -> Self:
        cls = type(self)
        return cls(_badgeware_simulator_only=self._surface.subsurface(rect))

    @property
    def _pen(self) -> tuple[int, int, int, int]:
        pen = self.pen
        assert pen is not None
        return pen._rgba

    def blit(self, source: Self, dest: vec2) -> None:
        self._surface.blit(source._surface, dest._xy)

    def clear(self) -> None:
        self._surface.fill(self._pen)

    def spritesheet(self, cols: int = 1, rows: int = 1, /) -> spritesheet:
        return spritesheet._from_image(self, rows, cols)

    def triangle(self, p0: vec2, p1: vec2, p2: vec2) -> None:
        # XXX N.B. this overdraws 1px w.r.t. real picovector
        pygame.draw.polygon(
            self._surface,
            self._pen,
            ((p0._xy), (p1._xy), (p2._xy)),
        )
