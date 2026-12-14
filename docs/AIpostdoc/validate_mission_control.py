#!/usr/bin/env python3
"""Validate the AI Junior PI mission-control file and live state snapshot."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from aipostdoc.mission_control import validate_mission_control  # noqa: E402


def main() -> int:
    result = validate_mission_control()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
