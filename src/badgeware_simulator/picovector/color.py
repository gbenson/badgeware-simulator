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
    blue: color
    brown: color
    cyan: color
    dark_grey: color
    grape: color
    green: color
    grey: color
    latte: color
    light_grey: color
    lime: color
    navy: color
    orange: color
    red: color
    smoke: color
    taupe: color
    transparent: color
    white: color
    yellow: color


color.black = color.rgb(20, 30, 40)
color.blue = color.rgb(89, 125, 206)
color.brown = color.rgb(133, 76, 48)
color.cyan = color.rgb(109, 194, 202)
color.dark_grey = color.rgb(64, 64, 64)
color.grape = color.rgb(68, 36, 52)
color.green = color.rgb(52, 101, 36)
color.grey = color.rgb(78, 74, 78)
color.latte = color.rgb(210, 170, 153)
color.light_grey = color.rgb(192, 192, 192)
color.lime = color.rgb(109, 170, 44)
color.navy = color.rgb(48, 52, 109)
color.orange = color.rgb(210, 125, 44)
color.red = color.rgb(208, 70, 72)
color.smoke = color.rgb(133, 149, 161)
color.taupe = color.rgb(117, 113, 97)
color.transparent = color.rgb(0, 0, 0, 0)
color.white = color.rgb(222, 238, 214)
color.yellow = color.rgb(218, 212, 94)
