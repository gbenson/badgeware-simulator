from .simulator import simulator


class ST7789:
    def fullres(self, fullres: bool) -> None:
        raise NotImplementedError

    @property
    def WIDTH(self) -> int:
        return simulator.display.width

    @property
    def HEIGHT(self) -> int:
        return simulator.display.height

    def __buffer__(self, flags: int, /) -> memoryview:
        raise NotImplementedError
