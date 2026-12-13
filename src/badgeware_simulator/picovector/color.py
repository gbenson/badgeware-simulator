from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Self


@dataclass
class _Color:
    r: int
    g: int
    b: int
    a: int


class color(_Color):
    def __init__(self, *args: Any, **kwargs: Any):
        try:
            super().__init__(*kwargs["_badgeware_simulator_only"])
        except Exception:
            raise TypeError("can't create 'color' instances")

    @classmethod
    def rgb(cls, r: int, g: int, b: int, a: int = 255) -> Self:
        return cls(_badgeware_simulator_only=(r, g, b, a))

    @property
    def _rgba(self) -> tuple[int, int, int, int]:
        return self.r, self.g, self.b, self.a

    black: color


color.black = color.rgb(0, 0, 0)
