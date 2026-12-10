from .simulator import simulator

from . import compat


class ST7789:
    def fullres(self, fullres: bool) -> None:
        factor = 2 if fullres else 1
        simulator.display.set_size(160 * factor, 120 * factor)

    @property
    def WIDTH(self) -> int:
        return simulator.display.width

    @property
    def HEIGHT(self) -> int:
        return simulator.display.height

    def __buffer__(self, flags: int, /) -> memoryview:
        return compat.memoryview(simulator.display)

    def update(self) -> None:
        simulator.display.update()
