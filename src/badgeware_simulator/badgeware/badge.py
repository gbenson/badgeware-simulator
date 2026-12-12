import sys

from typing import overload

from .._builtins import builtins, builtin
from ..picovector import image

from . import display

if sys.version_info[:2] < (3, 12):
    from ..compat import memoryview  # pragma: no cover


LORES = builtin(0b00)
HIRES = builtin(0b01)
VSYNC = builtin(0b10)


class Badge:
    def __init__(self) -> None:
        self.mode(LORES)

    @overload
    def mode(self, mode: None = None) -> int:
        ...

    @overload
    def mode(self, mode: int) -> None:
        ...

    def mode(self, mode: int | None = None) -> int | None:
        if mode is None:
            raise NotImplementedError  # pragma: no cover

        # https://github.com/pimoroni/tufty2350/
        # modules/common/badgeware/badge.py:
        # :method:`Badge.mode`
        display.fullres(bool(mode & HIRES))
        #display.set_vsync(bool(mode & VSYNC))
        #display.set_framerate(90)

        #prev_screen = getattr(builtins, "screen", None)
        #prev_font = getattr(prev_screen, "font", None)
        #prev_pen = getattr(prev_screen, "pen", None)

        screen = image(display.WIDTH, display.HEIGHT, memoryview(display))
        builtins.screen = screen
        #screen.font = prev_font if prev_font is not None else font.sins
        #screen.pen = prev_pen if prev_pen is not None else self.default_pen

        return None

    def clear(self) -> None:
        # https://github.com/pimoroni/tufty2350/
        # modules/common/badgeware/badge.py:
        # :method:`Badge.clear`
        pass

    def poll(self) -> None:
        # https://github.com/pimoroni/tufty2350/
        # modules/common/badgeware/badge.py:
        # :method:`Badge.poll`
        pass
