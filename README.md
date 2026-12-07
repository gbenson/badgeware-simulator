# Badgeware Simulator

Simulator for [Badgeware](https://badgewa.re/) application development.

## Alternatives

Pimoroni already has two Badgeware simulators:

 - https://try.badgewa.re/ is an IDE and simulator that runs in your
   browser.
 - https://github.com/pimoroni/badgeware-simulator is a desktop app
   that runs MicroPython and the Badgeware libraries directly on your
   computer.

This simulator runs Badgeware code using regular CPython and, as such,
is considerably less accurate and less good than Pimoroni's
simulators.  You should use those instead, you'll love them, this one
isn't what you need unless you're me.


## Installation

```sh
git clone https://github.com/gbenson/badgeware-simulator.git
cd badgeware-simulator
python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -e .[dev]
make check
bws /path/to/apps/app
```
