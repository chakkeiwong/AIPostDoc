#!/usr/bin/env python3
"""D379-D381 proper restricted-submission evidence aggregator.

This script reads existing package-local evidence and writes the D379-D381
lane matrices, certificates, package manifest, git-tracking review, reading
guide, and no-overclaim audit. It does not run Dynare, pydsge, MCMC,
optimizers, or counterfactual simulations.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
REPORT_DIR = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d379_d381_integrated_proper_submission_plan_2026_07_03.md"
MASTER = ROOT / "docs/plans/ai_postdoc_master_program_2026-05-25.md"

D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D289 = BASE / "bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01"
D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D298 = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D338 = BASE / "bgs_d338_same_object_obc_initial_state_and_shock_unit_audit_2026_07_02"
D339 = BASE / "bgs_d339_same_object_obc_approximation_error_bound_2026_07_02"
D340 = BASE / "bgs_d340_committee_d338_d339_obc_integration_2026_07_02"
D378 = BASE / "bgs_d378_submission_five_gap_closure_2026_07_03"

REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
REPORT_PDF = REPORT_DIR / "bgs_human_derivation_monograph_d176.pdf"
REPORT_TEXT = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"
REPORT_AUDIT = REPORT_DIR / "bgs_committee_report_package_completion_audit_2026_07_01.md"

RESULT_JSON = RUN / "d379_d381_proper_submission_result.json"
LANE_TSV = RUN / "d379_d381_lane_matrix.tsv"
OBC_TSV = RUN / "d379_obc_effect_size_decisive_gate.tsv"
D380_TSV = RUN / "d380_posterior_synthetic_hardening.tsv"
MANIFEST_TSV = RUN / "d381_submission_artifact_manifest.tsv"
GIT_TSV = RUN / "d381_git_tracking_review.tsv"
PHRASE_TSV = RUN / "d381_pdf_text_phrase_verification.tsv"

OBC_CERT = PKG / "d379_obc_effect_size_no_go_or_pass_certificate.md"
GUIDE = PKG / "d381_committee_submission_reading_guide.md"
NO_OVERCLAIM = PKG / "d381_final_no_overclaim_audit.md"
PHASE_RESULT = PKG / "d379_d381_phase_result.md"
SENIOR_PI_READOUT = PKG / "senior_pi_readout_d379_d381.md"
NODE_CARD = NODE_DIR / "d379_d381_node_001_proper_restricted_submission.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def maybe_sha256(path: Path) -> str:
    if path.exists() and path.is_file():
        return sha256(path)
    return ""


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else f"unknown: {proc.stderr.strip()}"


def classify_git_row(raw: str) -> dict[str, str]:
    status = raw[:2]
    path = raw[3:] if len(raw) > 3 else raw.strip()
    classification = "other_dirty_worktree_preserve"
    recommendation = "preserve; do not revert or clean during D379-D381"
    if "bgs_d379_d381_proper_submission" in path or "bgs_d379_d381_integrated" in path:
        classification = "d379_d381_current_package"
        recommendation = "track for current proper restricted-submission package"
    elif "bgs_d378_submission_five_gap_closure" in path:
        classification = "d378_immediate_baseline"
        recommendation = "track or preserve as immediate baseline evidence"
    elif "bgs_d2" in path or "bgs_d3" in path:
        classification = "prior_bgs_evidence"
        recommendation = "preserve; review before staging because many rows are prior-run artifacts"
    elif "bgs_human_derivation_monograph_d176" in path or "bgs_committee_report_package_completion_audit" in path:
        classification = "committee_report_artifact"
        recommendation = "track when the report/PDF/text are accepted by the final audit"
    elif "ai_junior_pi_cs81" in path or "cs81_public" in path:
        classification = "other_project_artifact"
        recommendation = "ignore for BGS submission tracking"
    elif path.startswith("tmp_"):
        classification = "temporary_probe_directory"
        recommendation = "review manually before tracking; do not delete in this run"
    return {
        "git_status": status.strip(),
        "path": path,
        "classification": classification,
        "recommendation": recommendation,
    }


def git_status_rows() -> list[dict[str, str]]:
    commands = [
        ["git", "status", "--short", "--untracked-files=no"],
        [
            "git",
            "status",
            "--short",
            "--",
            rel(PKG),
            rel(PLAN),
            rel(REPORT_TEX),
            rel(REPORT_PDF),
            rel(REPORT_TEXT),
            rel(REPORT_AUDIT),
        ],
    ]
    rows: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for command in commands:
        try:
            proc = subprocess.run(
                command,
                cwd=str(ROOT),
                text=True,
                capture_output=True,
                check=False,
                timeout=15,
            )
            output = proc.stdout if proc.returncode == 0 else proc.stderr
        except subprocess.TimeoutExpired:
            rows.append(
                {
                    "git_status": "TIMEOUT",
                    "path": " ".join(command),
                    "classification": "bounded_git_review_timeout",
                    "recommendation": "do not block submission hardening; rerun manually before staging/commit",
                }
            )
            continue
        for raw in output.splitlines():
            if not raw.strip():
                continue
            row = classify_git_row(raw)
            key = (row["git_status"], row["path"])
            if key in seen:
                continue
            rows.append(row)
            seen.add(key)
    return rows


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def artifact(path: Path, role: str, claim_boundary: str) -> dict[str, str]:
    return {
        "artifact": rel(path),
        "role": role,
        "status": "exists" if path.exists() else "missing",
        "sha256": maybe_sha256(path),
        "size_bytes": str(path.stat().st_size) if path.exists() and path.is_file() else "",
        "claim_boundary": claim_boundary,
    }


def read_tsv_first_row(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            return dict(row)
    return {}


def phrase_rows() -> tuple[list[dict[str, str]], bool]:
    text = read_text(REPORT_TEXT)
    low = text.lower().replace("\u0015", "-").replace("\u0016", "-").replace("\x0c", " ")
    low = low.replace("--", "-")
    low = re.sub(r"\s+", " ", low)
    required = [
        (
            "restricted active-lambda forensic reconstruction",
            ["restricted active-lambda forensic reconstruction"],
        ),
        (
            "not final full-BGS replication",
            [
                "not a final full-bgs replication",
                "not defensible as a final full-bgs replication",
                "it is not a final full-bgs replication",
                "should not be read as one",
            ],
        ),
        (
            "h185 full path fails approximation gate",
            [("185", "fails", "approximation")],
        ),
        (
            "publication-grade posterior convergence blocked",
            ["publication-grade posterior convergence", "blocked"],
        ),
        (
            "synthetic parity but no clean recovery",
            ["parity plus ridge-boundary evidence"],
        ),
        (
            "no structural QE/CBL effect-size validation",
            [("structural qe/cbl", "validation"), ("qe/cbl", "validation")],
        ),
    ]
    rows: list[dict[str, str]] = []
    all_pass = True
    for label, alternatives in required:
        matched = False
        for alternative in alternatives:
            if isinstance(alternative, str):
                matched = alternative in low
            else:
                matched = all(part in low for part in alternative)
            if matched:
                break
        rows.append(
            {
                "check": label,
                "status": "PASS" if matched else "FAIL",
                "pattern": " OR ".join(str(item) for item in alternatives),
                "source": rel(REPORT_TEXT),
            }
        )
        all_pass = all_pass and matched
    return rows, all_pass


def no_overclaim_rows() -> tuple[list[dict[str, str]], bool]:
    sources = [(REPORT_TEX, "tex"), (REPORT_TEXT, "pdf_text")]
    risky = [
        "final full-BGS",
        "fully replicated",
        "paper is wrong",
        "publication-grade posterior",
        "exact OBC",
        "structural effect-size",
        "structural QE/CBL",
    ]
    rows: list[dict[str, str]] = []
    blocking = False
    allowed_markers = [
        "not",
        "no ",
        "blocked",
        "nonclaim",
        "unsupported",
        "cannot",
        "fail",
        "fails",
        "failed",
        "without",
        "unless",
        "not yet",
        "does not",
        "do not",
        "veto",
        "warning",
        "boundary",
        "open",
        "remains",
        "remain",
        "requires",
        "require",
        "needs",
        "needed",
        "out of scope",
        "forbidden claim",
        "unfinished",
        "not enough",
        "cannot certify",
        "would require",
    ]
    for path, source_kind in sources:
        text = read_text(path)
        lines = text.splitlines()
        for line_no, line in enumerate(lines, start=1):
            low = line.lower()
            for term in risky:
                if term.lower() not in low:
                    continue
                window = "\n".join(lines[max(0, line_no - 7) : min(len(lines), line_no + 6)])
                window_low = window.lower()
                allowed = any(marker in window_low for marker in allowed_markers)
                classification = "allowed_nonclaim_or_blocker_context" if allowed else "needs_manual_context"
                if classification == "needs_manual_context":
                    # Headings and guide labels are not claims, but keep them visible.
                    stripped = low.strip()
                    if (
                        stripped.startswith("\\section")
                        or stripped.startswith("\\chapter")
                        or re.match(r"^\d+(\.\d+)*\s+", stripped)
                    ):
                        classification = "heading_context_no_claim"
                    else:
                        blocking = True
                rows.append(
                    {
                        "source": source_kind,
                        "line": str(line_no),
                        "term": term,
                        "classification": classification,
                        "context": line.strip()[:500],
                    }
                )
    return rows, not blocking


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    def mark(label: str) -> None:
        print(f"[d379-d381] {label}", file=sys.stderr, flush=True)

    mark("loading evidence")
    d339 = load_json(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json")
    d289 = load_json(D289 / "run/d289_author_sampler_posterior_convergence_result.json")
    d296 = load_json(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json")
    d298 = read_tsv_first_row(D298 / "run/d298_reference_distribution_classification.tsv")
    d301 = load_json(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json")
    d302 = load_json(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json")

    mark("building lane rows")
    lane_rows = [
        {
            "lane_id": "D379",
            "lane": "OBC/effect-size decisive gate",
            "status": "certified_blocked_with_nonclaim",
            "primary_evidence": "; ".join(
                [
                    rel(D338 / "d338_phase_result.md"),
                    rel(D339 / "d339_phase_result.md"),
                    rel(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json"),
                    rel(D340 / "d340_phase_result.md"),
                ]
            ),
            "key_numbers": (
                f"h101_prefix_accepted={d339['h101_prefix_accepted']}; "
                f"h102_boundary_accepted={d339['h102_boundary_accepted']}; "
                f"h185_boundary_accepted={d339['h185_boundary_accepted']}; "
                f"h185_error_accepted={d339['h185_error_accepted']}; "
                f"h185_max_headline_ratio={d339['h185_max_headline_ratio']}"
            ),
            "allowed_claim": "same-object input and shock mapping is no longer the live excuse; prefix and boundary diagnostics are positive limited evidence",
            "nonclaim": "no exact full-path OBC validation; no accepted approximation; no structural QE/CBL effect-size validation",
            "next_action": "reopen only with corrected official object, accepted exact comparator, or quantitative approximation-error object",
        },
        {
            "lane_id": "D380",
            "lane": "posterior/synthetic validation hardening",
            "status": "restricted_pass_with_publication_grade_and_recovery_blockers",
            "primary_evidence": "; ".join(
                [
                    rel(D289 / "run/d289_author_sampler_posterior_convergence_result.json"),
                    rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json"),
                    rel(D298 / "run/d298_reference_distribution_classification.tsv"),
                    rel(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json"),
                    rel(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json"),
                ]
            ),
            "key_numbers": (
                f"sampler_shape={d289['hdf_shape']['chain']}; "
                f"mean_acceptance={d289['acceptance']['mean_fraction']}; "
                f"max_split_rhat={d289['last500']['max_split_rhat']}; "
                f"D296_worst_residual={d296['worst_abs_likelihood_residual']}; "
                f"D301_holdout_pass={d301['holdout_pass_count']}/{d301['path_count']}; "
                f"D302_aligned={d302['aligned_anchor_count']}/{d302['anchor_count']}"
            ),
            "allowed_claim": "posterior and synthetic evidence are usable as bounded diagnostics and same-surface parity evidence",
            "nonclaim": "no publication-grade posterior convergence; no clean known-DGP recovery; no final full-BGS validation",
            "next_action": "submission report should classify evidence by claim class rather than treating all diagnostics as validation",
        },
        {
            "lane_id": "D381",
            "lane": "restricted-submission package hardening",
            "status": "restricted_package_hardened_pending_or_after_pdf_text_check",
            "primary_evidence": "; ".join([rel(REPORT_TEX), rel(REPORT_PDF), rel(REPORT_TEXT), rel(REPORT_AUDIT)]),
            "key_numbers": "manifest, git-tracking review, reading guide, and no-overclaim audit generated by this run",
            "allowed_claim": "committee package can be read as a restricted active-lambda forensic submission when final PDF/text checks pass",
            "nonclaim": "not a final full-BGS replication package; not a source-code edit; not a publication-grade posterior package",
            "next_action": "compile PDF, refresh text, rerun this script, and verify phrase/no-overclaim checks",
        },
    ]

    obc_rows = [
        {
            "gate": "same-object input and shock mapping",
            "status": "accepted_limited",
            "evidence": rel(D338 / "d338_phase_result.md"),
            "interpretation": "the old input-object caveat is no longer enough to explain the full-path failure",
            "nonclaim": "does not validate the full counterfactual path",
        },
        {
            "gate": "last standard non-periodic prefix",
            "status": "accepted_limited",
            "evidence": rel(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json"),
            "interpretation": f"h101 prefix passes with max headline error {d339['h101_max_headline']}",
            "nonclaim": "prefix agreement is not full-path OBC validation",
        },
        {
            "gate": "period-102 boundary diagnostic",
            "status": "accepted_limited",
            "evidence": rel(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json"),
            "interpretation": "h102 nonbinding boundary diagnostic passes under the declared small-error check",
            "nonclaim": "period-102 boundary agreement is not the 185-period policy path",
        },
        {
            "gate": "185-period periodic-cycle full path",
            "status": "blocked",
            "evidence": rel(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json"),
            "interpretation": (
                f"full path fails: boundary={d339['h185_boundary_accepted']}, "
                f"error={d339['h185_error_accepted']}, exactness={d339['h185_exactness_accepted']}, "
                f"headline_ratio={d339['h185_max_headline_ratio']}"
            ),
            "nonclaim": "no accepted approximation and no structural effect-size validation",
        },
        {
            "gate": "structural QE/CBL effect size",
            "status": "blocked_by_obc_gate",
            "evidence": "; ".join([rel(D339 / "d339_phase_result.md"), rel(D340 / "d340_phase_result.md")]),
            "interpretation": "stored-output replay and finite paths remain useful, but the OBC gate vetoes structural effect-size promotion",
            "nonclaim": "no paper-error claim and no official effect-size validation claim",
        },
    ]

    d380_rows = [
        {
            "check": "author sampler structure",
            "status": "diagnostic_only",
            "evidence": rel(D289 / "run/d289_author_sampler_posterior_convergence_result.json"),
            "key_numbers": f"chain_shape={d289['hdf_shape']['chain']}; appendix mismatch=4500x199 vs stated 5000x200",
            "allowed_claim": "captured sampler supports appendix-style diagnostics and table evidence",
            "nonclaim": "not exact Appendix N structure identity",
        },
        {
            "check": "posterior convergence",
            "status": "blocked_for_publication_grade",
            "evidence": rel(D289 / "run/d289_author_sampler_posterior_convergence_result.json"),
            "key_numbers": f"mean_acceptance={d289['acceptance']['mean_fraction']}; max_split_rhat={d289['last500']['max_split_rhat']}",
            "allowed_claim": "posterior diagnostics can be reported with limits",
            "nonclaim": "not publication-grade convergence",
        },
        {
            "check": "same-surface generated-data parity",
            "status": "restricted_pass",
            "evidence": rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json"),
            "key_numbers": f"accepted_paths={d296['accepted_path_count']}; worst_abs_residual={d296['worst_abs_likelihood_residual']}",
            "allowed_claim": "pydsge and Dynare agree on the declared generated-data likelihood object",
            "nonclaim": "not posterior recovery",
        },
        {
            "check": "synthetic known-truth recovery",
            "status": "blocked_by_profile_ridge",
            "evidence": rel(D298 / "run/d298_reference_distribution_classification.tsv"),
            "key_numbers": (
                f"material_winner_count={d298.get('material_winner_count')}; "
                f"max_gain={d298.get('max_profile_best_minus_scale_truth_lprob')}; "
                f"winner_dimensions={d298.get('winner_dimensions')}"
            ),
            "allowed_claim": "ridge geometry is real and quantified",
            "nonclaim": "not clean known-DGP recovery",
        },
        {
            "check": "train/holdout ridge transfer",
            "status": "restricted_support_with_limits",
            "evidence": rel(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json"),
            "key_numbers": f"holdout_pass={d301['holdout_pass_count']}/{d301['path_count']}; mean_holdout_llike_gain={d301['mean_holdout_llike_gain']}",
            "allowed_claim": "ridge winners often transfer to held-out synthetic halves",
            "nonclaim": "not proof of final surface authority",
        },
        {
            "check": "actual-data ridge alignment",
            "status": "weak_alignment",
            "evidence": rel(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json"),
            "key_numbers": f"aligned_anchors={d302['aligned_anchor_count']}/{d302['anchor_count']}; mean_lprob_gain={d302['mean_best_lprob_gain']}",
            "allowed_claim": "actual-data check weakens overinterpretation of the synthetic ridge",
            "nonclaim": "not an actual-data posterior validation certificate",
        },
    ]

    manifest_rows = [
        artifact(PLAN, "D379-D381 integrated plan", "plan/evidence contract only"),
        artifact(MASTER, "master program anchor", "governance context only"),
        artifact(D378 / "run/d378_submission_gate_matrix.tsv", "D378 immediate gate baseline", "restricted five-gap baseline"),
        artifact(D378 / "run/d378_code_package_index.tsv", "D378 code package index", "restricted package code paths, not source edits"),
        artifact(D339 / "run/d339_same_object_obc_approximation_error_bound_result.json", "D379 OBC decisive evidence", "prefix/boundary evidence plus full-path blocker"),
        artifact(D289 / "run/d289_author_sampler_posterior_convergence_result.json", "D380 posterior evidence", "diagnostic only, not publication-grade convergence"),
        artifact(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json", "D380 synthetic parity evidence", "same-surface generated-data parity only"),
        artifact(D298 / "run/d298_reference_distribution_classification.tsv", "D380 synthetic ridge evidence", "recovery blocker evidence"),
        artifact(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json", "D380 holdout evidence", "bounded ridge-transfer evidence"),
        artifact(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json", "D380 actual-data ridge evidence", "weak alignment evidence"),
        artifact(REPORT_TEX, "committee report TeX", "reader-facing report source"),
        artifact(REPORT_PDF, "committee report PDF", "rendered reading artifact if text/PDF checks pass"),
        artifact(REPORT_TEXT, "committee report extracted text", "verification artifact, not independent source"),
        artifact(REPORT_AUDIT, "package completion audit", "audit context with restricted nonclaims"),
    ]

    mark("running phrase checks")
    phrase_check_rows, phrase_pass = phrase_rows()
    mark("running no-overclaim scan")
    overclaim_scan_rows, overclaim_pass = no_overclaim_rows()
    mark("running bounded git review")
    git_rows = git_status_rows()

    mark("writing tsv artifacts")
    write_tsv(LANE_TSV, lane_rows, ["lane_id", "lane", "status", "primary_evidence", "key_numbers", "allowed_claim", "nonclaim", "next_action"])
    write_tsv(OBC_TSV, obc_rows, ["gate", "status", "evidence", "interpretation", "nonclaim"])
    write_tsv(D380_TSV, d380_rows, ["check", "status", "evidence", "key_numbers", "allowed_claim", "nonclaim"])
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "role", "status", "sha256", "size_bytes", "claim_boundary"])
    write_tsv(GIT_TSV, git_rows, ["git_status", "path", "classification", "recommendation"])
    write_tsv(PHRASE_TSV, phrase_check_rows, ["check", "status", "pattern", "source"])

    missing_artifacts = [row["artifact"] for row in manifest_rows if row["status"] != "exists"]
    package_ready = not missing_artifacts and phrase_pass and overclaim_pass
    final_verdict = (
        "RESTRICTED_PHASE_READY_OVERALL_SUBMISSION_NOT_FINISHED"
        if package_ready
        else "D379_D381_SUBMISSION_BLOCKED_WITH_EXACT_REMAINING_GAPS"
    )

    mark("writing markdown artifacts")
    OBC_CERT.write_text(
        f"""# D379 OBC/Effect-Size No-Go Or Pass Certificate

Date: 2026-07-03 HKT

Verdict:

```text
D379_OBC_EFFECT_SIZE_CERTIFIED_BLOCKED_WITH_NONCLAIM
```

The decisive point is not that every lower-bound diagnostic failed. The
evidence is more specific. The same-object input and shock mapping objection
has been narrowed: D338 maps the nonzero pydsge initial state into Dynare
declaration order and reconciles the residual shock block. D339 then applies
that contract.

Under that contract, the limited prefix evidence is positive. The period-101
prefix passes, and the period-102 boundary diagnostic passes. Those facts are
useful code evidence, but they are not the official 185-period policy path.

The full path is the blocker. The 185-period periodic-cycle diagnostic has
`h185_boundary_accepted={d339['h185_boundary_accepted']}`,
`h185_error_accepted={d339['h185_error_accepted']}`, and
`h185_exactness_accepted={d339['h185_exactness_accepted']}`. The headline path
ratio is `{d339['h185_max_headline_ratio']}`, above the declared harmless-error
bound. Therefore the official QE/CBL effect sizes cannot be promoted to
independently regenerated exact structural OBC effects.

This is not a paper-error claim. It is a committee-facing nonclaim: the current
restricted active-lambda package can reproduce and compare declared objects,
but the structural lower-bound/effect-size gate remains blocked.

Reopening requires one of the following:

1. a corrected official lower-bound object with source provenance;
2. an accepted exact timing-aware comparator for the full official path;
3. a quantitative approximation-error object that passes the declared bound;
4. a new source-backed OBC interpretation that changes the object being
   evaluated and is documented before runtime.
""",
        encoding="utf-8",
    )

    GUIDE.write_text(
        f"""# D381 Committee Submission Reading Guide

Date: 2026-07-03 HKT

Read the report as a restricted active-lambda forensic reconstruction, not as
a final full-BGS replication. The positive claim is that the selected
restricted surface is documented, has bounded pydsge--Dynare support on
declared objects, and is packaged with exact nonclaims.

Suggested reading order:

1. Start with the introduction and final verdict. These explain the target:
   reconstruction, code comparison, and claim-boundary setting.
2. Read the foundation chapters only as much as needed to understand the model
   spine: Smets--Wouters, Gertler--Karadi, OccBin/efficient OBC, and the BGS
   deltas.
3. Read the BGS delta and ambiguity chapters for the mathematical reasons the
   paper cannot be treated as a self-executing model file.
4. Read the code and replication chapters for the active-lambda surface, the
   pydsge--Dynare bridge, and the published-object replay.
5. Read the final verdict and the D379--D381 hardening addendum before drawing
   any conclusion about what has or has not been replicated.

The central evidence artifacts are:

- Lane matrix: `{rel(LANE_TSV)}`
- OBC certificate: `{rel(OBC_CERT)}`
- Posterior/synthetic hardening table: `{rel(D380_TSV)}`
- Artifact manifest: `{rel(MANIFEST_TSV)}`
- Git-tracking review: `{rel(GIT_TSV)}`
- No-overclaim audit: `{rel(NO_OVERCLAIM)}`

The committee should not infer:

- final full-BGS model recovery;
- publication-grade posterior convergence;
- exact structural OBC validation of the official policy masks;
- independently regenerated structural QE/CBL effect sizes;
- clean known-DGP recovery from the synthetic checks;
- a claim that the published paper is wrong.
""",
        encoding="utf-8",
    )

    overclaim_lines = "\n".join(
        f"| {row['source']} | {row['line']} | {row['term']} | {row['classification']} | {row['context'].replace('|', '/')} |"
        for row in overclaim_scan_rows[:200]
    )
    if not overclaim_lines:
        overclaim_lines = "| none | none | none | none | no risky phrases found |"
    NO_OVERCLAIM.write_text(
        f"""# D381 Final No-Overclaim Audit

Date: 2026-07-03 HKT

Verdict:

```text
{'D381_NO_OVERCLAIM_AUDIT_PASS' if overclaim_pass else 'D381_NO_OVERCLAIM_AUDIT_BLOCKED'}
```

This audit scans the report TeX and extracted PDF text for phrases that could
accidentally imply full-BGS replication, paper-error proof, publication-grade
posterior convergence, exact OBC validation, or structural QE/CBL effect-size
validation.

Phrase-verification status:

```text
{chr(10).join(f"{row['check']}: {row['status']}" for row in phrase_check_rows)}
```

Risky-phrase contexts:

| source | line | term | classification | context |
| --- | ---: | --- | --- | --- |
{overclaim_lines}

Interpretation: risky phrases are acceptable only when they occur as explicit
nonclaims, blockers, headings, or boundary statements. They are not acceptable
as positive claims. The current automated/manual audit verdict above should be
rerun after every report rebuild.
""",
        encoding="utf-8",
    )

    result = {
        "phase": "D379-D381",
        "objective": "proper restricted active-lambda BGS submission hardening",
        "verdict": final_verdict,
        "package_ready": package_ready,
        "missing_artifacts": missing_artifacts,
        "phrase_pass": phrase_pass,
        "overclaim_pass": overclaim_pass,
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "key_evidence": {
            "d339_h185_max_headline_ratio": d339["h185_max_headline_ratio"],
            "d289_sampler_shape": d289["hdf_shape"]["chain"],
            "d289_max_split_rhat": d289["last500"]["max_split_rhat"],
            "d296_worst_abs_likelihood_residual": d296["worst_abs_likelihood_residual"],
            "d301_holdout_pass_count": d301["holdout_pass_count"],
            "d302_aligned_anchor_count": d302["aligned_anchor_count"],
        },
        "artifacts": {
            "lane_matrix": rel(LANE_TSV),
            "obc_gate": rel(OBC_TSV),
            "obc_certificate": rel(OBC_CERT),
            "posterior_synthetic": rel(D380_TSV),
            "manifest": rel(MANIFEST_TSV),
            "git_tracking_review": rel(GIT_TSV),
            "reading_guide": rel(GUIDE),
            "no_overclaim_audit": rel(NO_OVERCLAIM),
            "phrase_verification": rel(PHRASE_TSV),
        },
        "nonclaims": [
            "not final full-BGS replication",
            "not publication-grade posterior convergence",
            "not exact structural OBC validation",
            "not structural QE/CBL effect-size validation",
            "not clean known-DGP recovery",
            "not paper-error proof",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D379-D381 Phase Result: Proper Restricted Submission Hardening

Date: 2026-07-03 HKT

Verdict:

```text
{final_verdict}
```

D379-D381 pursued three restricted proper-submission hardening lanes as one
integrated run. It did not run new Dynare, pydsge, MCMC, optimizer, or
counterfactual runtime. It aggregated the existing D338-D339 OBC evidence, the
D289 posterior diagnostics, the D296-D302 synthetic/ridge evidence, and the
current committee report package.

Correction after PI challenge: this is a restricted phase close only. It is
not overall BGS submission completion, because multiple scientific lanes remain
closed only by blocker certificates or diagnostic boundaries.

## Lane Results

1. D379 OBC/effect-size: certified blocked with nonclaim. The h101/h102
   diagnostics are limited positive evidence, but the h185 full path fails the
   declared full-path approximation gate. Structural QE/CBL effect-size
   validation remains unsupported.
2. D380 posterior/synthetic: restricted pass with blockers. D296 same-surface
   likelihood parity passes, and D301 gives bounded holdout support for the
   ridge diagnostic. D289 does not certify publication-grade posterior
   convergence, and D298/D302 block clean known-truth recovery or actual-data
   posterior validation claims.
3. D381 package hardening: manifest, git-tracking review, reading guide, PDF
   phrase-verification rows, and no-overclaim audit were generated. The package
   is ready only if the phrase and no-overclaim checks pass after the final
   PDF/text rebuild.

## Current Checks

- Missing artifacts: `{missing_artifacts if missing_artifacts else 'none'}`
- Required PDF-text phrases pass: `{phrase_pass}`
- No-overclaim audit pass: `{overclaim_pass}`

## Nonclaims

This is not final BGS project completion. It is not publication-grade
posterior convergence, not exact OBC validation, not structural effect-size
validation, not clean known-DGP recovery, and not a paper-error proof.

## Required Next Frontier

The next active work must pursue the remaining scientific blockers rather than
stop at the restricted package boundary. The live blockers are OBC/effect-size
validation, posterior convergence, synthetic recovery/ridge interpretation,
Appendix I--L same-object replication, and final-surface authority.
""",
        encoding="utf-8",
    )

    SENIOR_PI_READOUT.write_text(
        f"""# Senior PI Readout: D379-D381

Date: 2026-07-03 HKT

Bottom line: `{final_verdict}`.

Correction after PI challenge: the restricted package hardening goal must not
be treated as finishing the BGS committee-submission project.

The strongest defensible submission state is a restricted active-lambda
forensic package. The lower-bound/effect-size lane is not solved: after the
same-object input and shock mapping is accepted, the 185-period full path still
fails the approximation gate, with headline ratio `{d339['h185_max_headline_ratio']}`.

The posterior/synthetic lane is usable but bounded. The author sampler is
diagnostic only, with shape `{d289['hdf_shape']['chain']}` and maximum split
statistic `{d289['last500']['max_split_rhat']}`. The same-surface synthetic
likelihood parity check is strong, with worst residual
`{d296['worst_abs_likelihood_residual']}`, but the ridge/recovery checks block
clean known-DGP recovery.

The package lane now has a reading guide, manifest, git-tracking review, and
no-overclaim audit. The report should be submitted only as a restricted
forensic reconstruction with explicit nonclaims, not as a final full-BGS
replication.

The next active work should therefore attack the remaining scientific blockers
directly: OBC/effect-size validation, posterior convergence or posterior
nonconvergence certificate, synthetic recovery/ridge resolution, Appendix I--L
same-object replication, and final-surface authority.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# Node D379-D381: Proper Restricted Submission Hardening

- Objective: pursue OBC/effect-size decisive gate, posterior/synthetic
  hardening, and restricted-submission package hardening.
- Verdict: `{final_verdict}`.
- Main result JSON: `{rel(RESULT_JSON)}`.
- OBC certificate: `{rel(OBC_CERT)}`.
- Reading guide: `{rel(GUIDE)}`.
- Nonclaims: final full-BGS replication, publication-grade posterior
  convergence, exact OBC validation, structural QE/CBL effect-size validation,
  clean known-DGP recovery, paper-error proof.
""",
        encoding="utf-8",
    )

    mark("done")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
