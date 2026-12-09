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


class Color(_Color):
    def __init__(self, *args: Any, **kwargs: Any):
        raise TypeError("can't create 'color' instances")
