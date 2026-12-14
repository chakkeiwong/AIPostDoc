from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
MATHDEV_ROOT = Path(
    os.environ.get("DYNAREMCP_MATHDEV_ROOT", str(PROJECT_ROOT.parent / "MathDevMCP"))
).expanduser()
if "DYNAREMCP_MATHDEV_ROOT" in os.environ and not MATHDEV_ROOT.is_dir():
    raise pytest.UsageError(f"DYNAREMCP_MATHDEV_ROOT is not a directory: {MATHDEV_ROOT}")

# Imported historical validators have exact directory inventories. Their import
# must not add bytecode files to the evidence being validated.
sys.dont_write_bytecode = True

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


@pytest.fixture(scope="session")
def mathdev_root(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Test the pinned dependency without modifying a developer's checkout."""
    if not MATHDEV_ROOT.is_dir():
        pytest.skip("local MathDevMCP checkout absent")
    from aipostdoc.audit.mathdev_sidecar import _PINNED_MATHDEV_COMMIT

    checkout = tmp_path_factory.mktemp("mathdev-pinned") / "checkout"
    subprocess.run(
        ["git", "clone", "--quiet", "--local", "--shared", "--no-checkout",
         str(MATHDEV_ROOT), str(checkout)],
        check=True, capture_output=True, text=True,
    )
    subprocess.run(
        ["git", "-C", str(checkout), "checkout", "--quiet", "--detach",
         _PINNED_MATHDEV_COMMIT],
        check=True, capture_output=True, text=True,
    )
    return checkout
