from dataclasses import dataclass, field


class Display:
    @property
    def width(self) -> int:
        raise NotImplementedError

    @property
    def height(self) -> int:
        raise NotImplementedError


@dataclass(frozen=True)
class Simulator:
    display: Display = field(default_factory=Display)


simulator = Simulator()
