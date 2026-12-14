import importlib.util
import os
from pathlib import Path

import pytest


SCRIPT_OVERRIDE = os.environ.get("DYNAREMCP_SURFACE_AUDIT_SCRIPT")
SCRIPT = Path(SCRIPT_OVERRIDE).expanduser() if SCRIPT_OVERRIDE else (
    Path.home()
    / ".codex"
    / "skills"
    / "repair-scholarly-readability"
    / "scripts"
    / "scholarly_surface_audit.py"
)
if not SCRIPT.is_file() and not SCRIPT_OVERRIDE:
    pytest.skip(
        "optional repair-scholarly-readability skill is not installed; "
        "set DYNAREMCP_SURFACE_AUDIT_SCRIPT to its scholarly_surface_audit.py",
        allow_module_level=True,
    )
SPEC = importlib.util.spec_from_file_location("scholarly_surface_audit", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_bracket_display_inventory_ignores_title_line_break_spacing() -> None:
    text = r"""
\title{Document\\[0.35em] Subtitle}
\begin{equation}
x=y
\label{eq:key}
\end{equation}
\[
z=w
\]
"""
    rows = MODULE.equation_inventory(text)
    assert [(row["environment"], row["start_line"]) for row in rows] == [
        ("equation", 3),
        ("display", 7),
    ]
