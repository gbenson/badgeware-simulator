import sys

from argparse import ArgumentParser
from importlib import import_module
from pathlib import Path

from .atomic import prepended_to_sys_path

_SHIMDIR = Path(__file__).parent / "_shims"


def main() -> int | None:
    parser = ArgumentParser(
        description="Pygame simulator for Badgeware applications",
        epilog="From https://github.com/gbenson/badgeware-simulator",
    )
    parser.add_argument(
        "path",
        metavar="APPDIR",
        help="directory containing application to execute",
    )
    args = parser.parse_args()

    try:
        path = _resolve(args.path)
        _ = (path / "__init__.py").read_text()
    except OSError as e:
        print(f"error: {e.filename}: {e.strerror}", file=sys.stderr)
        return 1

    try:
        with open(path / "icon.png", "rb"):
            pass
    except OSError as e:
        print(f"warning: {e.filename}: {e.strerror}", file=sys.stderr)

    _launch(path)
    return None


def launch(path: Path | str) -> None:
    _launch(_resolve(path))


def _resolve(path: Path | str) -> Path:
    if not isinstance(path, Path):
        path = Path(path)

    path = path.resolve()

    if path.name == "__init__.py" and path.is_file():
        path = path.parent

    return path


def _launch(path: Path) -> None:
    with prepended_to_sys_path(_SHIMDIR):
        badgeware = import_module("badgeware")
        badgeware.launch(str(path))
