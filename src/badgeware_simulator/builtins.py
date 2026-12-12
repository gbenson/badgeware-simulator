"""
Typed versions of every builtin added by Badgeware Simulator.

For importing into apps (guarded by `if TYPE_CHECKING:`) so
you can run flake8/mypy on them without them complaining about
all the missing symbols.
"""
from ._builtins import BuiltinsRunT
from .badgeware.badge import Badge, HIRES, LORES, VSYNC
from .picovector import color, image, vec2

badge: Badge
run: BuiltinsRunT

screen: image


__all__ = [
    "HIRES",
    "LORES",
    "VSYNC",
    "badge",
    "color",
    "image",
    "run",
    "screen",
    "vec2",
]
