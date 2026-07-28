"""Allow ``python -m nt_bridge`` (prefer ``run_nt.py`` from Lumina)."""
from __future__ import annotations

from nt_bridge.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
