from typing import overload

from ..builtins import builtin

#LORES = builtin(0b00)
HIRES = builtin(0b01)
VSYNC = builtin(0b10)


class Badge:
    @overload
    def mode(self, mode: None = None) -> int:
        ...

    @overload
    def mode(self, mode: int) -> None:
        ...

    def mode(self, mode: int | None = None) -> int | None:
        raise NotImplementedError
