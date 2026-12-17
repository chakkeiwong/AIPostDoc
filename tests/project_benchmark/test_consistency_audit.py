import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from consistency_audit import audit  # noqa: E402


def row(case, decision, grade="pass"):
    return dict(id=case, arm="select", slot="1", decision=decision, grade=grade,
                reason="reviewed", seconds="1.0", answer_sha256="0" * 64)


def test_same_binary_decision_is_flagged_and_scorers_agree():
    result = audit([row("RANG01/first", "supported"), row("RANG01B/first", "supported")])
    assert result["by_arm"]["select"]["conflicts"] == 1
    assert result["checklist_drop_pair_score"]["pairs"] == 0
    assert result["checklist_drop_pair_score"]["cases"] == 0


def test_opposite_decisions_pass_the_structural_screen():
    result = audit([row("RANG01/first", "supported"), row("RANG01B/first", "contradicted")])
    assert result["by_arm"]["select"]["conflicts"] == 0
    assert result["checklist_drop_pair_score"]["pairs"] == 1


def test_nonbinary_pair_is_not_called_a_conflict():
    result = audit([row("GUT01/reader", "unestablished", "abstain"),
                    row("GUT01B/reader", "unestablished", "abstain")])
    assert result["by_arm"]["select"]["binary_pairs"] == 0
    assert result["by_arm"]["select"]["conflicts"] == 0


def test_incomplete_pair_fails_closed():
    with pytest.raises(ValueError, match="incomplete"):
        audit([row("RANG01/first", "supported")])
