import pygame

from ..simulator import simulator

from .color import Color as color
from .vec2 import Vec2 as vec2


class Image:
    def __init__(self, width: int, height: int, buffer: memoryview):
        self.width = width
        self.height = height
        self._surface = simulator.display.surface_for(buffer)
        self.pen = color.black

    def triangle(self, p0: vec2, p1: vec2, p2: vec2) -> None:
        # XXX N.B. this overdraws 1px w.r.t. real picovector
        pygame.draw.polygon(
            self._surface,
            self.pen._rgba,
            ((p0._xy), (p1._xy), (p2._xy)),
        )
