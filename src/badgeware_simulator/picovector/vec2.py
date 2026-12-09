from dataclasses import dataclass


@dataclass
class Vec2:
    x: int
    y: int

    @property
    def _xy(self) -> tuple[int, int]:
        return self.x, self.y
