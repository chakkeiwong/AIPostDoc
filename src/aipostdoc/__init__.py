"""Research autonomy, paper replication and scholarly authoring tools."""

from pathlib import Path


# Research documents are versioned with the checkout, outside the wheel.
REPO_ROOT = Path(__file__).resolve().parents[2]
if not (REPO_ROOT / "docs/AIpostdoc/mission_control.md").is_file():
    REPO_ROOT = Path.cwd()
