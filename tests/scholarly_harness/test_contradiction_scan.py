from aipostdoc.scholarly_harness.contradiction_scan import (
    exact_contradiction_candidates,
    missing_promise_payoffs,
    terminology_conflicts,
)


def test_exact_claim_strength_conflict_is_nominated_not_decided() -> None:
    findings = exact_contradiction_candidates([
        {"subject": "result-x", "predicate": "scope", "value": "model-dependent", "anchor": "p10"},
        {"subject": "result-x", "predicate": "scope", "value": "robust", "anchor": "p80"},
    ])
    assert len(findings) == 1
    assert findings[0]["authority"] == "exact_structured_candidate_only"


def test_missing_promise_payoff_is_detected() -> None:
    findings = missing_promise_payoffs([{"promise_id": "p1", "payoff_ids": ["x"]}], paid_ids=set())
    assert findings[0]["finding_type"] == "opening_promise_not_paid_off"


def test_term_definition_conflict_is_nominated() -> None:
    findings = terminology_conflicts([
        {"term": "sector", "definition": "industry", "anchor": "p2"},
        {"term": "sector", "definition": "price-setting type", "anchor": "p50"},
    ])
    assert findings[0]["finding_type"] == "candidate_terminology_conflict"

