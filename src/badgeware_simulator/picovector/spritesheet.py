from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Self, TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from .image import image


@dataclass
class _Spritesheet:
    source: image
    rows: int
    cols: int


class spritesheet(_Spritesheet):
    def __init__(self, *args: Any, **kwargs: Any):
        try:
            super().__init__(*kwargs["_badgeware_simulator_only"])
        except Exception:
            raise TypeError("can't create 'spritesheet' instances")

        self.sprites = self.rows * self.cols
        self._size = (
            self.source.width // self.cols,
            self.source.height // self.rows,
        )

    @classmethod
    def _from_image(cls, source: image, rows: int, cols: int) -> Self:
        return cls(_badgeware_simulator_only=(source, rows, cols))

    def sprite(self, col: int, row: int | None = None) -> image:
        if row is None:
            row, col = divmod(col, self.cols)
        size = self._size
        rect = pygame.Rect((col * size[0], row * size[1]), size)
        return self.source._subsurface(rect)
