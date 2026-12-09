from .. import picovector
from .. import st7789

from ..builtins import builtins


display = st7789.ST7789()

builtins.color = picovector.color
