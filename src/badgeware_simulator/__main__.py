"""
Entry point for `python -m badgeware_simulator`.
"""
from .main import main

try:
    exit(main())
except KeyboardInterrupt:
    exit(1)
