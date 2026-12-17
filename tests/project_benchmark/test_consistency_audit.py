"""Exercise the decision screen without model weights, PDFs or a scorer cache."""

import json

import pytest

from consistency_audit import audit, save_result
from review_claim_pairs import RESULTS, grade_counts, read_reviews


def row(case, decision, grade="pass"):
    return dict(id=case, arm="select", slot="1", decision=decision, grade=grade,
                reason="reviewed", seconds="1.0", answer_sha256="0" * 64)


def test_both_orderings_use_individual_decisions_and_exclude_nonbinary_pairs():
    rows = [
        row("A/first", "supported"), row("AB/first", "supported", "fail"),
        row("A/second", "contradicted"), row("AB/second", "contradicted", "fail"),
        row("A/reader", "contradicted", "partial"), row("AB/reader", "supported"),
        row("B1/first", "supported"), row("B1B/first", "contradicted"),
        row("A/withheld", "unestablished", "abstain"), row("AB/withheld", "supported", "fail"),
    ]
    calls = []

    def scorer(values):
        calls.append(values)
        return dict(pairs=1, cases=4)

    result = audit(rows[::-1], scorer)
    assert len(calls) == 2
    assert calls[0] == {
        "A/first/select_a": True, "A/first/select_b": False,
        "A/second/select_a": False, "A/second/select_b": True,
        "A/reader/select_a": False, "A/reader/select_b": False,
        "B1/first/select_a": True, "B1/first/select_b": True,
    }
    assert calls[1] == {k: not v for k, v in calls[0].items()}
    assert result["checklist_drop_orderings"] == {
        "binary_pairs": 4, "supported_first": 1, "contradicted_first": 1}
    arm = result["by_arm"]["select"]
    assert arm["conflict_cases"] == ["A/first", "A/second"]
    assert arm["opposite_incomplete"] == arm["nonbinary_incomplete"] == 1
    assert arm["unflagged_with_fail_grade"] == 1
    with pytest.raises(ValueError, match="Scorer disagrees"):
        audit(rows, lambda values: dict(pairs=2, cases=4))


def test_no_binary_pair_has_no_upstream_denominator():
    result = audit([row("GUT01/reader", "unestablished", "abstain"),
                    row("GUT01B/reader", "unestablished", "abstain")],
                   lambda _: pytest.fail("No binary decisions to score"))
    arm = result["by_arm"]["select"]
    assert arm["nonbinary_pairs"] == arm["review_pass_pairs"] == 1
    assert arm["binary_pairs"] == arm["conflicts"] == arm["opposite_pairs"] == 0
    assert result["checklist_drop_orderings"] is None


def test_incomplete_or_duplicate_pairs_fail_closed():
    left, right = row("RANG02/first", "supported"), row("RANG02B/first", "contradicted")
    with pytest.raises(ValueError, match="incomplete"):
        audit([left])
    with pytest.raises(ValueError, match="duplicate"):
        audit([left, right, left])


def test_explicit_output_preserves_prior_run(tmp_path):
    output = tmp_path / "result.json"
    save_result(output, {"rows": 64})
    with pytest.raises(FileExistsError):
        save_result(output, {"rows": 112})
    assert json.loads(output.read_text()) == {"rows": 64}


def test_tracked_review_partitions_without_optional_scorers():
    result = audit(read_reviews(RESULTS / "pairs.tsv"))
    assert result["checklist_drop_orderings"] is None
    assert result["scope"] == {"rows": 112, "pairs": 56}
    assert len(result["nonbinary"]) == 15
    assert len(result["conflicts"]) == 16
    for arm in result["by_arm"].values():
        assert arm["opposite_pairs"] + arm["conflicts"] == arm["binary_pairs"]
        assert arm["binary_pairs"] + arm["nonbinary_pairs"] == arm["pairs"] == 28
        assert arm["conflicts_with_review_pass"] == 0
        assert (arm["review_pass_pairs"] + arm["conflicts"] + arm["opposite_incomplete"]
                + arm["nonbinary_incomplete"] == arm["pairs"])


def test_published_tables_match_reviewed_cases():
    rows = read_reviews(RESULTS / "pairs.tsv")
    report = (RESULTS.parent / "aipostdoc_reuse_closure_2026-12-17_result.md").read_text()
    arms = ("separate", "select")
    tables = {cells[0]: cells[1:] for line in report.splitlines() if line.startswith("| ")
              for cells in [[cell.strip().strip("*") for cell in line.strip("|").split("|")]]}
    diagnostic = [r for r in rows if r["id"].startswith(("RANG02", "PEARL01"))]
    transfer = [r for r in rows if r not in diagnostic]
    for i, label in enumerate(("Complete", "Partial", "Justified abstention", "Fail")):
        assert tables[label] == [str(grade_counts(r for r in diagnostic if r["arm"] == arm)[i])
                                 for arm in arms]
    groups = {"Transfer, 40 each": transfer, "Diagnostic and transfer, 56 each": rows}
    for label, prefix in (("Fader et al.", "FADER01"), ("Li et al.", "LI01"),
                          ("Gutierrez and Gérardy", "GUT01"), ("Kalman", "KAL01"),
                          ("McFadden and Train", "MCF01")):
        groups[label] = [r for r in transfer if r["id"].startswith(prefix)]
    for label, subset in groups.items():
        assert tables[label] == [" / ".join(map(str, grade_counts(r for r in subset if r["arm"] == arm)))
                                 for arm in arms]
    for arm, label in zip(arms, ("Separate fields", "Select passage")):
        counts = audit(rows)["by_arm"][arm]
        assert tables[label] == [str(counts[key]) for key in (
            "binary_pairs", "conflicts", "opposite_pairs", "nonbinary_pairs",
            "opposite_incomplete", "nonbinary_incomplete")]
