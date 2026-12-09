from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Self, cast


@dataclass
class _Color:
    r: int
    g: int
    b: int
    a: int

    @classmethod
    def rgb(cls, r: int, g: int, b: int, a: int = 255) -> Self:
        return cast(Self, _Color(r, g, b, a))

    @property
    def _rgba(self) -> tuple[int, int, int, int]:
        return self.r, self.g, self.b, self.a


class Color(_Color):
    black: Color

    def __init__(self, *args: Any, **kwargs: Any):
        raise TypeError("can't create 'color' instances")


Color.black = Color.rgb(0, 0, 0)
