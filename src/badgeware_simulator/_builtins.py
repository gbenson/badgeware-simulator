from __future__ import annotations

# Don't forget to update badgeware_simulator.builtins (the
# one WITHOUT the underscore) when adding/changing builtins.

import builtins as _builtins
import re

from functools import lru_cache
from inspect import currentframe
from pathlib import Path
from typing import Callable, TYPE_CHECKING, TypeAlias, TypeVar, cast

from .picovector import image, color, vec2

if TYPE_CHECKING:
    from .badgeware.badge import Badge

T = TypeVar("T")

BuiltinsRunT: TypeAlias = Callable[[Callable[[], None]], None]


class Builtins:
    __slots__ = ()  # crowbar non-property access

    # Constants

    @property
    def HIRES(self) -> int:
        return cast(int, getattr(_builtins, "HIRES"))

    @HIRES.setter
    def HIRES(self, value: int) -> None:
        setattr(_builtins, "HIRES", value)

    @property
    def LORES(self) -> int:
        return cast(int, getattr(_builtins, "LORES"))

    @LORES.setter
    def LORES(self, value: int) -> None:
        setattr(_builtins, "LORES", value)

    @property
    def VSYNC(self) -> int:
        return cast(int, getattr(_builtins, "VSYNC"))

    @VSYNC.setter
    def VSYNC(self, value: int) -> None:
        setattr(_builtins, "VSYNC", value)

    # Functions

    @property
    def run(self) -> BuiltinsRunT:
        return cast(BuiltinsRunT, getattr(_builtins, "run"))

    @run.setter
    def run(self, run: BuiltinsRunT) -> None:
        setattr(_builtins, "run", run)

    # Objects

    @property
    def badge(self) -> Badge:
        return getattr(_builtins, "badge")  # type: ignore[no-any-return]

    @badge.setter
    def badge(self, badge: Badge) -> None:
        setattr(_builtins, "badge", badge)

    @property
    def screen(self) -> image:
        return cast(image, getattr(_builtins, "screen"))

    @screen.setter
    def screen(self, screen: image) -> None:
        setattr(_builtins, "screen", screen)

    # Types

    @property
    def color(self) -> type[color]:
        return cast(type[color], getattr(_builtins, "color"))

    @color.setter
    def color(self, color: type[color]) -> None:
        setattr(_builtins, "color", color)

    @property
    def image(self) -> type[image]:
        return cast(type[image], getattr(_builtins, "image"))

    @image.setter
    def image(self, image: type[image]) -> None:
        setattr(_builtins, "image", image)

    @property
    def vec2(self) -> type[vec2]:
        return cast(type[vec2], getattr(_builtins, "vec2"))

    @vec2.setter
    def vec2(self, vec2: type[vec2]) -> None:
        setattr(_builtins, "vec2", vec2)


builtins = Builtins()


_BUILTIN_RE = re.compile(r"\s*(\w+)\s*=\s*builtin\(([^()]+)\)\s*(?:#.*)?")


def builtin(value: T) -> T:
    if (frame := currentframe()) is None:
        raise NotImplementedError  # pragma: no cover
    try:
        if (frame := frame.f_back) is None:
            raise RuntimeError  # pragma: no cover
        assert frame is not None
        filename = frame.f_code.co_filename
        lineno = frame.f_lineno
    finally:
        del frame
    if lineno < 0:
        raise ValueError(lineno)  # pragma: no cover
    line = _file_lines(filename)[lineno - 1]
    m = _BUILTIN_RE.fullmatch(line)
    if m is None:
        raise ValueError(line)  # pragma: no cover
    name, check_value = m.groups()
    if eval(check_value, {}, {}) != value:
        raise ValueError(line)  # pragma: no cover
    setattr(builtins, name, value)
    return value


@lru_cache
def _file_lines(path: str | Path) -> list[str]:
    return Path(path).read_text().splitlines()
