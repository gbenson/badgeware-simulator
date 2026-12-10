from pathlib import Path

import pytest

from badgeware_simulator import launch


# https://github.com/gbenson/micropython-lander
def test_lander() -> None:
    testdir = Path(__file__).parent
    topdir = testdir.parent
    appdir = topdir.parent / "lander/src/lander"
    try:
        with pytest.raises(SystemExit):
            launch(appdir)
    except FileNotFoundError as e:
        assert e.filename == str(appdir / "__init__.py")
        pytest.skip(reason="test app not present")
