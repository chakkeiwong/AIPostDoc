from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable, Mapping
from typing import Any


def exact_contradiction_candidates(facts: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Find exact structured conflicts without making a semantic truth claim."""
    grouped: dict[tuple[str, str], list[Mapping[str, Any]]] = defaultdict(list)
    for fact in facts:
        subject = str(fact.get("subject", "")).strip()
        predicate = str(fact.get("predicate", "")).strip()
        if subject and predicate:
            grouped[(subject, predicate)].append(fact)
    findings: list[dict[str, Any]] = []
    for (subject, predicate), rows in grouped.items():
        values = {str(row.get("value", "")).strip() for row in rows}
        if len(values) <= 1:
            continue
        findings.append(
            {
                "finding_type": "candidate_contradiction",
                "subject": subject,
                "predicate": predicate,
                "values": sorted(values),
                "anchors": [str(row.get("anchor", "")) for row in rows],
                "authority": "exact_structured_candidate_only",
            }
        )
    return findings


def missing_promise_payoffs(promises: Iterable[Mapping[str, Any]], paid_ids: set[str]) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for promise in promises:
        promise_id = str(promise.get("promise_id", ""))
        payoff_ids = {str(value) for value in promise.get("payoff_ids", [])}
        if not payoff_ids & paid_ids:
            findings.append(
                {
                    "finding_type": "opening_promise_not_paid_off",
                    "promise_id": promise_id,
                    "expected_payoff_ids": sorted(payoff_ids),
                    "authority": "deterministic_missing_mapping",
                }
            )
    return findings


def terminology_conflicts(terms: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for term in terms:
        name = str(term.get("term", "")).strip().casefold()
        if name:
            grouped[name].append(term)
    findings: list[dict[str, Any]] = []
    for name, rows in grouped.items():
        definitions = {str(row.get("definition", "")).strip() for row in rows}
        if len(definitions) > 1:
            findings.append(
                {
                    "finding_type": "candidate_terminology_conflict",
                    "term": name,
                    "definitions": sorted(definitions),
                    "anchors": [str(row.get("anchor", "")) for row in rows],
                    "authority": "exact_structured_candidate_only",
                }
            )
    return findings

