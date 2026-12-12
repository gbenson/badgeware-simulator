from typing import Callable

from .. import picovector
from .. import st7789

from .._builtins import builtins

display = st7789.ST7789()


def _run(update: Callable[[], None]) -> None:
    # https://github.com/pimoroni/tufty2350/
    # modules/common/badgeware/__init__.py:
    # :method:`_run.__call__`
    badge = builtins.badge
    while True:
        badge.poll()
        badge.clear()
        update()
        display.update()


builtins.color = picovector.color
builtins.image = picovector.image
builtins.run = _run
builtins.vec2 = picovector.vec2
