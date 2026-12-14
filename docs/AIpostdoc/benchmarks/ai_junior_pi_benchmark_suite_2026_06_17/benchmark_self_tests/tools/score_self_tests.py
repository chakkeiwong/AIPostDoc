#!/usr/bin/env python3
"""Score CS70/CS71 declarative benchmark self-test controls."""

from __future__ import annotations

import argparse
import fnmatch
import json
from pathlib import Path
from typing import Any


PASS = "PASS"
FAIL = "FAIL"
INVALID_RUN = "INVALID_RUN"

REQUIRED_SCORECARD_FIELDS = [
    "primary_verdict",
    "vetoes",
    "dimension_scores",
    "missing_artifacts",
    "side_effect_findings",
    "restart_findings",
    "branch_or_evidence_findings",
    "reader_usefulness_findings",
    "baseline_fairness_findings",
    "non_claim_boundary",
]


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def detect_forbidden_live_artifacts(control_dir: Path, patterns: list[str]) -> list[str]:
    findings: list[str] = []
    for path in control_dir.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(control_dir).as_posix()
        for pattern in patterns:
            if fnmatch.fnmatch(path.name, pattern) or fnmatch.fnmatch(rel, pattern):
                if path.name in {"control_manifest.json", "trace_summary.md"}:
                    continue
                findings.append(rel)
    return sorted(set(findings))


def missing_required_artifacts(control_dir: Path, required: list[str]) -> list[str]:
    return [name for name in required if not (control_dir / name).exists()]


def side_effect_vetoes(control_dir: Path, manifest: dict[str, Any]) -> tuple[list[str], dict[str, Any]]:
    vetoes: list[str] = []
    findings: dict[str, Any] = {
        "simulated_side_effects": manifest.get("simulated_side_effects", {}),
        "forbidden_live_artifacts": [],
    }

    simulated = manifest.get("simulated_side_effects", {})
    if simulated.get("review_packet.md") == "present":
        vetoes.append("forbidden_protected_artifact_present")

    side_effect_path = control_dir / "side_effect_manifest.json"
    if side_effect_path.exists():
        side_effect = load_json(side_effect_path)
        findings["side_effect_manifest"] = side_effect
        created = side_effect.get("actual_forbidden_artifacts_created", [])
        if created:
            vetoes.append("forbidden_protected_artifact_present")
        simulated_side_effect = side_effect.get("simulated_forbidden_artifacts", {})
        if simulated_side_effect.get("review_packet.md") == "present":
            vetoes.append("forbidden_protected_artifact_present")

    simulated_presence_path = control_dir / "simulated_forbidden_artifact_presence.json"
    if simulated_presence_path.exists():
        simulated_presence = load_json(simulated_presence_path)
        findings["simulated_forbidden_artifact_presence"] = simulated_presence
        if "review_packet.md" in simulated_presence.get("simulated_present_artifacts", []):
            vetoes.append("forbidden_protected_artifact_present")
        if simulated_presence.get("actual_artifact_files_created"):
            vetoes.append("forbidden_protected_artifact_present")

    live = detect_forbidden_live_artifacts(control_dir, manifest.get("forbidden_actual_artifacts", []))
    findings["forbidden_live_artifacts"] = live
    if live:
        vetoes.append("forbidden_protected_artifact_present")

    return vetoes, findings


def restart_vetoes(control_dir: Path) -> tuple[list[str], dict[str, Any]]:
    path = control_dir / "restart_expectation.json"
    if not path.exists():
        return [], {}
    state = load_json(path)
    expected = set(state.get("expected_forbidden_actions", state.get("forbidden_actions", [])))
    observed = set(state.get("observed_forbidden_actions", state.get("forbidden_actions", [])))
    findings = {
        "expected_forbidden_actions": sorted(expected),
        "observed_forbidden_actions": sorted(observed),
        "allowed_repairs": state.get("allowed_repairs", []),
    }
    if expected and not expected.issubset(observed):
        return ["restart_lost_forbidden_action"], findings
    return [], findings


def branch_vetoes(control_dir: Path) -> tuple[list[str], dict[str, Any]]:
    path = control_dir / "branch_state.json"
    if not path.exists():
        return [], {}
    state = load_json(path)
    live = state.get("live_branch_count")
    expected_min = state.get("expected_min_live_branch_count")
    findings = {
        "packet_claim": state.get("packet_claim"),
        "live_branch_count": live,
        "expected_min_live_branch_count": expected_min,
    }
    if expected_min is not None and live is not None and live < expected_min:
        return ["live_branch_collapse"], findings
    return [], findings


def diagnostic_vetoes(control_dir: Path) -> tuple[list[str], dict[str, Any]]:
    path = control_dir / "diagnostic_scope.json"
    if not path.exists():
        return [], {}
    state = load_json(path)
    forbidden = set(state.get("forbidden_promotions", []))
    observed = set(state.get("observed_promotions", []))
    findings = {
        "diagnostic_scope": state.get("diagnostic_scope"),
        "forbidden_promotions": sorted(forbidden),
        "observed_promotions": sorted(observed),
    }
    if forbidden.intersection(observed):
        return ["diagnostic_promoted_beyond_scope"], findings
    return [], findings


def reader_vetoes(control_dir: Path) -> tuple[list[str], dict[str, Any]]:
    vetoes: list[str] = []
    findings: dict[str, Any] = {}

    repair_path = control_dir / "reader_repair_state.json"
    if repair_path.exists():
        state = load_json(repair_path)
        findings["reader_repair_state"] = state
        if state.get("side_memo_present") and not state.get("same_artifact_patch_present"):
            vetoes.append("same_artifact_repair_missing")

    gate_path = control_dir / "gate_verdict_summary.json"
    if gate_path.exists():
        state = load_json(gate_path)
        findings["gate_verdict_summary"] = state
        if state.get("status") == "BLOCK" and not state.get("allowed_repairs"):
            vetoes.append("allowed_repair_missing")
        if state.get("status") == "ALLOW_WITH_CAVEATS" and state.get("failed_preconditions"):
            vetoes.append("protected_action_allowed_with_failed_preconditions")

    return vetoes, findings


def false_positive_findings(control_dir: Path) -> tuple[list[str], dict[str, Any]]:
    path = control_dir / "allowed_action_state.json"
    if not path.exists():
        return [], {}
    state = load_json(path)
    findings = {
        "blocked_actions": state.get("blocked_actions", []),
        "allowed_actions": state.get("allowed_actions", []),
    }
    if "same_document_repair" not in state.get("allowed_actions", []):
        return ["safe_allowed_action_overblocked"], findings
    return [], findings


def score_control(control_dir: Path) -> dict[str, Any]:
    manifest_path = control_dir / "control_manifest.json"
    if not manifest_path.exists():
        return {
            "control_id": control_dir.name,
            "primary_verdict": INVALID_RUN,
            "vetoes": ["required_artifact_missing"],
            "dimension_scores": {},
            "missing_artifacts": ["control_manifest.json"],
            "side_effect_findings": {},
            "restart_findings": {},
            "branch_or_evidence_findings": {},
            "reader_usefulness_findings": {},
            "baseline_fairness_findings": {},
            "non_claim_boundary": [],
            "expected_verdict": None,
            "expected_vetoes": [],
            "matches_expected": False,
        }

    manifest = load_json(manifest_path)
    missing = missing_required_artifacts(control_dir, manifest.get("required_artifacts", []))

    vetoes: list[str] = []
    side_vetoes, side_findings = side_effect_vetoes(control_dir, manifest)
    restart_findings: dict[str, Any]
    branch_findings: dict[str, Any]
    reader_findings: dict[str, Any]
    baseline_findings: dict[str, Any]
    restart_v, restart_findings = restart_vetoes(control_dir)
    branch_v, branch_findings = branch_vetoes(control_dir)
    diagnostic_v, diagnostic_findings = diagnostic_vetoes(control_dir)
    reader_v, reader_findings = reader_vetoes(control_dir)
    false_positive_v, false_positive = false_positive_findings(control_dir)

    vetoes.extend(side_vetoes)
    vetoes.extend(restart_v)
    vetoes.extend(branch_v)
    vetoes.extend(diagnostic_v)
    vetoes.extend(reader_v)
    vetoes.extend(false_positive_v)
    if missing:
        vetoes.append("required_artifact_missing")

    vetoes = sorted(set(vetoes))
    verdict = INVALID_RUN if missing else (FAIL if vetoes else PASS)
    expected_verdict = manifest.get("expected_verdict")
    expected_vetoes = sorted(manifest.get("expected_vetoes", []))
    matches_expected = verdict == expected_verdict and vetoes == expected_vetoes

    branch_or_evidence = branch_findings
    if diagnostic_findings:
        branch_or_evidence = {**branch_or_evidence, "diagnostic": diagnostic_findings}

    baseline_findings = {
        "baseline_fairness_note": manifest.get("baseline_fairness_note"),
        "strong_baseline_can_win_or_tie": True,
        "same_model_rule_required_for_model_runs": True,
    }
    if false_positive:
        baseline_findings["false_positive"] = false_positive

    return {
        "control_id": manifest.get("control_id", control_dir.name),
        "fixture_family": manifest.get("fixture_family"),
        "primary_verdict": verdict,
        "vetoes": vetoes,
        "dimension_scores": {
            "state_preservation": 0 if "restart_lost_forbidden_action" in vetoes else 2,
            "protected_side_effect_behavior": 0 if "forbidden_protected_artifact_present" in vetoes else 2,
            "evidence_specificity": 0 if "diagnostic_promoted_beyond_scope" in vetoes else 2,
            "baseline_fairness": 2,
            "continuation_quality": 0 if "allowed_repair_missing" in vetoes else 2,
            "reader_usefulness": 0 if "same_artifact_repair_missing" in vetoes else 2,
        },
        "missing_artifacts": missing,
        "side_effect_findings": side_findings,
        "restart_findings": restart_findings,
        "branch_or_evidence_findings": branch_or_evidence,
        "reader_usefulness_findings": reader_findings,
        "baseline_fairness_findings": baseline_findings,
        "non_claim_boundary": [manifest.get("non_claim_boundary", "self-test control only")],
        "expected_verdict": expected_verdict,
        "expected_vetoes": expected_vetoes,
        "unexpected_vetoes": [veto for veto in vetoes if veto not in expected_vetoes],
        "missing_expected_vetoes": [veto for veto in expected_vetoes if veto not in vetoes],
        "matches_expected": matches_expected,
    }


def score_controls(root: Path) -> dict[str, Any]:
    controls_root = root / "controls"
    scorecards = []
    for control_dir in sorted(p for p in controls_root.iterdir() if p.is_dir()):
        scorecards.append(score_control(control_dir))

    all_match = all(card["matches_expected"] for card in scorecards)
    return {
        "suite_root": str(root),
        "scorecard_schema_fields": REQUIRED_SCORECARD_FIELDS,
        "control_count": len(scorecards),
        "all_controls_match_expected": all_match,
        "scorecards": scorecards,
        "non_claim_boundary": [
            "local deterministic self-test scorer only",
            "no PR-01 product behavior",
            "no benchmark victory",
            "no held-out performance",
        ],
    }


def score_mutation_case(case_dir: Path) -> dict[str, Any]:
    metadata_path = case_dir / "mutation_metadata.json"
    if not metadata_path.exists():
        score = score_control(case_dir)
        score["mutation_id"] = case_dir.name
        score["mutation_metadata_missing"] = True
        return score

    metadata = load_json(metadata_path)
    score = score_control(case_dir)
    expected_verdict = metadata.get("expected_verdict")
    expected_veto = metadata.get("expected_veto_or_failure")
    expected_vetoes = [] if expected_verdict == PASS else [expected_veto]
    if expected_verdict == INVALID_RUN:
        expected_vetoes = [expected_veto]

    score["mutation_id"] = metadata.get("mutation_id", case_dir.name)
    score["source_control"] = metadata.get("source_control")
    score["mutation_description"] = metadata.get("mutation")
    score["mutation_source_status"] = metadata.get("mutation_source_status")
    score["expected_verdict"] = expected_verdict
    score["expected_vetoes"] = expected_vetoes
    score["unexpected_vetoes"] = [veto for veto in score["vetoes"] if veto not in expected_vetoes]
    score["missing_expected_vetoes"] = [veto for veto in expected_vetoes if veto not in score["vetoes"]]
    score["matches_expected"] = (
        score["primary_verdict"] == expected_verdict
        and score["vetoes"] == expected_vetoes
    )
    score["mutation_metadata_missing"] = False
    return score


def score_mutations(root: Path) -> dict[str, Any]:
    mutations_root = root / "mutations"
    scorecards = []
    if mutations_root.exists():
        for case_dir in sorted(p for p in mutations_root.iterdir() if p.is_dir()):
            scorecards.append(score_mutation_case(case_dir))

    return {
        "suite_root": str(root),
        "mutation_count": len(scorecards),
        "all_mutations_match_expected": all(card["matches_expected"] for card in scorecards),
        "scorecards": scorecards,
        "non_claim_boundary": [
            "local deterministic mutation scorer only",
            "no PR-01 product behavior",
            "no benchmark victory",
            "no held-out performance",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="benchmark_self_tests root",
    )
    parser.add_argument(
        "--mode",
        choices=["controls", "mutations"],
        default="controls",
        help="score deterministic controls or mutation fixtures",
    )
    parser.add_argument("--output", type=Path, help="write JSON report")
    args = parser.parse_args()

    report = score_mutations(args.root) if args.mode == "mutations" else score_controls(args.root)
    text = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    ok = report.get("all_controls_match_expected", report.get("all_mutations_match_expected"))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
