import os
import sys

from importlib import import_module
from pathlib import Path
from secrets import token_urlsafe
from threading import Lock

from ..atomic import prepended_to_sys_path
from .._builtins import builtins

from .badge import Badge

_lock = Lock()


def launch(path: str) -> None:
    with _lock:
        _launch(path)


def _launch(path: str) -> None:
    _path = Path(path)
    name = _path.name
    codepath = _path / "__init__.py"

    # Read code early so we know we have a valid path.
    code = codepath.read_text()

    # (Re)initialize the badge.
    builtins.badge = Badge()

    # Build the scope we'll execute the code with.
    scope = {
        "__name__": path,
        "__path__": path,
    }

    # CPython's importer uses `sys.modules[__name__]` to resolve
    # relative imports, so we do a little bait-and-switch with an
    # empty file to get a real module object with the name, path
    # and spec we require.
    with prepended_to_sys_path(_path.parent):
        renamed = codepath.rename(f"{codepath}.{token_urlsafe(6)}")
        try:
            codepath.write_text("")
            module = import_module(name)
        finally:
            renamed.rename(codepath)

    # The core of
    # https://github.com/pimoroni/tufty2350/
    # modules/common/badgeware/__init__.py:
    # :func:`launch`:
    #     os.chdir(path)
    #     sys.path.insert(0, path)
    #     __import__(path)

    os.chdir(path)
    with prepended_to_sys_path(path):
        sys.modules[path] = module
        try:
            # "...at the module level, globals and locals are the same
            # dictionary."
            #  —https://docs.python.org/3/builtins/functions.html#exec
            exec(code, scope, scope)
        finally:
            _ = sys.modules.pop(path)
