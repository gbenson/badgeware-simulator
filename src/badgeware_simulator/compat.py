import builtins
import sys


if sys.version_info[:2] < (3, 12):
    from typing import Protocol

    class Buffer(Protocol):
        def __buffer__(self, flags: int, /) -> builtins.memoryview: ...

    def memoryview(b: Buffer) -> builtins.memoryview:  # pragma: no cover
        return b.__buffer__(0xdeadbeef)
else:  # pragma: no cover
    memoryview = builtins.memoryview
