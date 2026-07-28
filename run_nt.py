#!/usr/bin/env python3
"""Windows-safe LuminaNT Ops entry (stdlib ``nt`` shadows ``python -m nt``).

Usage (same argv style as full engine)::

    python run_nt.py status
    python run_nt.py validate
    python run_nt.py refresh
    python run_nt.py learn
    python run_nt.py place-ack --ids id1,id2
    python run_nt.py abandon --ids id1 --reason not_placed
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from nt_bridge.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
