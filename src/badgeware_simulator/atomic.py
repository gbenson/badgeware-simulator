import sys

from contextlib import suppress
from pathlib import Path
from threading import Lock
from typing import Any

_sys_path_lock = Lock()


class SysPathPrepender:
    def __init__(self, item: str | Path):
        self._item = str(item)
        self._orig_index: int | None = None

    def __enter__(self) -> None:
        with _sys_path_lock:
            with suppress(ValueError):
                self._orig_index = sys.path.index(self._item)
            if self._orig_index == 0:
                return
            if self._orig_index is not None:
                removed = sys.path.pop(self._orig_index)
                assert removed == self._item
            sys.path.insert(0, self._item)

    def __exit__(self, *args: Any, **kwargs: Any) -> None:
        if self._orig_index == 0:
            return
        with _sys_path_lock:
            with suppress(ValueError):
                sys.path.remove(self._item)
            if self._orig_index is None:
                return
            sys.path.insert(self._orig_index, self._item)


prepended_to_sys_path = SysPathPrepender
