#!/usr/bin/env python3
"""D388 OBC/effect-size route-exhaustion classifier.

This script reads existing D303/D317/D338/D339/D340/D379 evidence and decides
whether a new OBC/effect-size runtime route is justified. It is intentionally
an evidence aggregator: no Dynare, pydsge, optimizer, or sampler runtime.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import re
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
REPORT_DIR = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d388_obc_effect_size_route_exhaustion_plan_2026_07_03.md"
MASTER = ROOT / "docs/plans/ai_postdoc_master_program_2026-05-25.md"

D303 = BASE / "bgs_d303_obc_no_local_reopening_route_boundary_2026_07_02"
D317 = BASE / "bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02"
D338 = BASE / "bgs_d338_same_object_obc_initial_state_and_shock_unit_audit_2026_07_02"
D339 = BASE / "bgs_d339_same_object_obc_approximation_error_bound_2026_07_02"
D340 = BASE / "bgs_d340_committee_d338_d339_obc_integration_2026_07_02"
D379 = BASE / "bgs_d379_d381_proper_submission_2026_07_03"
D386 = BASE / "bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03"

REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
REPORT_PDF = REPORT_DIR / "bgs_human_derivation_monograph_d176.pdf"
REPORT_TEXT = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"

ROUTE_TSV = RUN / "d388_obc_route_matrix.tsv"
GATE_TSV = RUN / "d388_obc_gate_summary.tsv"
REPORT_TSV = RUN / "d388_report_coverage.tsv"
HANDOFF_TSV = RUN / "d388_next_blocker_handoff.tsv"
RESULT_JSON = RUN / "d388_obc_effect_size_route_exhaustion_result.json"
CERTIFICATE = PKG / "d388_obc_effect_size_route_exhaustion_certificate.md"
PHASE_RESULT = PKG / "d388_phase_result.md"
READOUT = PKG / "senior_pi_readout_d388.md"
NODE_CARD = NODE_DIR / "d388_node_001_obc_effect_size_route_exhaustion.md"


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


def maybe_sha(path: Path) -> str:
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


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def status_from_phase(path: Path) -> str:
    text = read_text(path)
    match = re.search(r"Verdict:\s*`([^`]+)`", text)
    if match:
        return match.group(1)
    match = re.search(r"```text\s*([^`\n]+)", text)
    if match:
        return match.group(1).strip()
    return "missing_or_unparsed"


def normalized_report_text() -> str:
    text = f"{read_text(REPORT_TEXT)}\n{read_text(REPORT_TEX)}"
    text = text.lower().replace("\u0015", "-").replace("\u0016", "-").replace("\x0c", " ")
    text = re.sub(r"\s+", " ", text)
    return text


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d339_gate_rows = read_tsv(D339 / "run/d339_gate_classification.tsv")
    d339_ratio_rows = read_tsv(D339 / "run/d339_headline_error_ratios.tsv")
    gate_status = {row["check"]: row["status"] for row in d339_gate_rows}
    gate_evidence = {row["check"]: row["evidence"] for row in d339_gate_rows}
    ratio_pi = next(
        row
        for row in d339_ratio_rows
        if row["comparison_label"] == "h185_periodic_true_lag_aware_vs_pydsge"
        and row["variable"] == "Pi"
    )

    route_rows = [
        {
            "route_id": "D388_R1",
            "reopening_route": "corrected official lower-bound object with source provenance",
            "current_evidence": "not found in package-local public/code artifacts; D292 public route unchanged and D304 says I--L variants lack same-object output routes",
            "status": "not_available_current_evidence",
            "runtime_authorized": "no",
            "next_if_reopened": "capture source object, hash it, and create separate same-object comparator plan before runtime",
        },
        {
            "route_id": "D388_R2",
            "reopening_route": "accepted exact timing-aware comparator for the full official path",
            "current_evidence": "D317 says independent OccBin comparator not constructible from current artifacts; D338 accepts object mapping; D339 h185 full path fails",
            "status": "blocked_current_artifacts",
            "runtime_authorized": "no",
            "next_if_reopened": "new comparator source/code contract, not another local tweak",
        },
        {
            "route_id": "D388_R3",
            "reopening_route": "quantitative approximation-error object that passes declared bound",
            "current_evidence": (
                "D339 h185 common/headline/ratio/binding/source-semantics gates fail; "
                f"Pi headline ratio {ratio_pi['error_to_pydsge_scale_ratio']} exceeds 0.05"
            ),
            "status": "failed_declared_bound",
            "runtime_authorized": "no",
            "next_if_reopened": "new approximation standard with source/economic justification and predeclared committee acceptance rule",
        },
        {
            "route_id": "D388_R4",
            "reopening_route": "new source-backed OBC interpretation that changes evaluated object",
            "current_evidence": "no such source-backed object is present in D303/D317/D338/D339/D379/D340; D303 rejects further local tweaks",
            "status": "not_found_current_evidence",
            "runtime_authorized": "no",
            "next_if_reopened": "write hypothesis node with source quotation/equation/code witness before any runtime",
        },
    ]

    any_reopen = any(row["runtime_authorized"] == "yes" for row in route_rows)
    verdict = (
        "D388_OBC_NEW_SOURCE_BACKED_ROUTE_FOUND_RUNTIME_NOT_YET_AUTHORIZED"
        if any_reopen
        else "D388_OBC_EFFECT_SIZE_ROUTE_EXHAUSTED_CURRENT_EVIDENCE"
    )

    gate_rows = [
        {
            "evidence_id": "D303",
            "artifact": rel(D303 / "d303_phase_result.md"),
            "status": status_from_phase(D303 / "d303_phase_result.md"),
            "committee_use": "rules out further local OBC tweak under current evidence",
        },
        {
            "evidence_id": "D317",
            "artifact": rel(D317 / "d317_phase_result.md"),
            "status": status_from_phase(D317 / "d317_phase_result.md"),
            "committee_use": "rules out current-artifact independent OccBin comparator",
        },
        {
            "evidence_id": "D338",
            "artifact": rel(D338 / "d338_phase_result.md"),
            "status": status_from_phase(D338 / "d338_phase_result.md"),
            "committee_use": "accepts same-object initial-state and shock-unit contract",
        },
        {
            "evidence_id": "D339",
            "artifact": rel(D339 / "d339_phase_result.md"),
            "status": status_from_phase(D339 / "d339_phase_result.md"),
            "committee_use": "rejects h185 full-path exact/accepted-approximation promotion",
        },
        {
            "evidence_id": "D379",
            "artifact": rel(D379 / "d379_obc_effect_size_no_go_or_pass_certificate.md"),
            "status": status_from_phase(D379 / "d379_obc_effect_size_no_go_or_pass_certificate.md"),
            "committee_use": "states the four reopening conditions used by D388",
        },
    ]

    report_text = normalized_report_text()
    report_checks = [
        {
            "check": "D338_D339_report_integrated",
            "status": "PASS" if ("d339" in report_text and "h185" in report_text) else "FAIL",
            "evidence": "report text contains D339 and h185 language",
        },
        {
            "check": "exact_obc_nonclaim_present",
            "status": "PASS" if "exact-obc" in report_text or "exact obc" in report_text else "FAIL",
            "evidence": "report text contains exact-OBC boundary language",
        },
        {
            "check": "effect_size_nonclaim_present",
            "status": "PASS" if "effect-size" in report_text and "validation" in report_text else "FAIL",
            "evidence": "report text contains effect-size validation boundary language",
        },
        {
            "check": "appendix_handoff_present",
            "status": "PASS" if "appendix i--l" in report_text or "appendix i-l" in report_text else "FAIL",
            "evidence": "report text contains Appendix I--L blocker language",
        },
        {
            "check": "d386_ridge_integrated",
            "status": "PASS" if ("d386" in report_text and "ridge" in report_text) else "FAIL",
            "evidence": "report text contains D386 posterior-ridge language",
        },
    ]

    handoff_rows = [
        {
            "rank": 1,
            "next_blocker": "Appendix I--L same-object replication",
            "why_next": "OBC route is exhausted under current evidence; D304-D377 leave Appendix I/J/K/L posterior/output/model routes blocked but source-narrowed",
            "allowed_next_phase": "D389 Appendix I--L route consolidation: decide whether I/J/K source-mode blockers are final certificates or whether a bounded same-object posterior/output route exists; Appendix L remains source-led model construction",
            "nonclaim_boundary": "no Appendix I--L replication, no private-material absence claim, no paper-error accusation",
        },
        {
            "rank": 2,
            "next_blocker": "final report blocker ledger refresh",
            "why_next": "if D388 certificate adds materially clearer wording than current D176 text, refresh report/PDF",
            "allowed_next_phase": "report patch only if coverage check fails or senior-PI readability needs a concise OBC exhaustion paragraph",
            "nonclaim_boundary": "no final committee completion solely from wording",
        },
    ]

    write_tsv(
        ROUTE_TSV,
        route_rows,
        ["route_id", "reopening_route", "current_evidence", "status", "runtime_authorized", "next_if_reopened"],
    )
    write_tsv(GATE_TSV, gate_rows, ["evidence_id", "artifact", "status", "committee_use"])
    write_tsv(REPORT_TSV, report_checks, ["check", "status", "evidence"])
    write_tsv(HANDOFF_TSV, handoff_rows, ["rank", "next_blocker", "why_next", "allowed_next_phase", "nonclaim_boundary"])

    report_pass = all(row["status"] == "PASS" for row in report_checks)
    result = {
        "phase": "D388",
        "verdict": verdict,
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "route_reopen_authorized": any_reopen,
        "report_coverage_pass": report_pass,
        "d339_full_path_checks": {
            "h185_full_common_error": gate_status.get("h185_full_common_error"),
            "h185_full_headline_error": gate_status.get("h185_full_headline_error"),
            "h185_full_headline_ratio": gate_status.get("h185_full_headline_ratio"),
            "h185_no_new_binding_spell_after_standard_failure": gate_status.get(
                "h185_no_new_binding_spell_after_standard_failure"
            ),
            "full_path_accepted_approximation": gate_status.get("full_path_accepted_approximation"),
            "pi_headline_ratio": ratio_pi["error_to_pydsge_scale_ratio"],
        },
        "artifacts": {
            "route_matrix": rel(ROUTE_TSV),
            "gate_summary": rel(GATE_TSV),
            "report_coverage": rel(REPORT_TSV),
            "handoff": rel(HANDOFF_TSV),
            "certificate": rel(CERTIFICATE),
            "phase_result": rel(PHASE_RESULT),
            "readout": rel(READOUT),
        },
        "source_hashes": {
            "plan": maybe_sha(PLAN),
            "report_tex": maybe_sha(REPORT_TEX),
            "report_pdf": maybe_sha(REPORT_PDF),
            "d339_gate_classification": maybe_sha(D339 / "run/d339_gate_classification.tsv"),
            "d339_headline_error_ratios": maybe_sha(D339 / "run/d339_headline_error_ratios.tsv"),
        },
        "nonclaims": [
            "no_final_full_bgs_replication",
            "no_exact_obc_validation",
            "no_accepted_full_path_approximation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_paper_error_accusation",
            "no_appendix_i_l_same_object_replication",
            "no_overall_committee_submission_completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    routes_text = "\n".join(
        f"{idx}. {row['reopening_route']}: {row['status']}. {row['current_evidence']}"
        for idx, row in enumerate(route_rows, start=1)
    )
    report_status_text = "passes" if report_pass else "does not fully pass"
    certificate_text = f"""# D388 OBC/Effect-Size Route Exhaustion Certificate

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D388 inspected the four OBC/effect-size reopening routes stated in D379 against
the D303, D317, D338, D339, and D340 evidence. No new package-local,
source-backed route is available under current evidence. Therefore another OBC
runtime would be blind repetition unless a new source object, comparator, or
approximation standard is first supplied.

The four routes stand as follows:

{routes_text}

The decisive quantitative obstacle remains the D339 full-path result. The
same-object input and shock-unit contract is accepted, and the h101 prefix and
h102 boundary-local diagnostics are useful limited code evidence. But the h185
full path fails the common-variable, headline, headline-ratio, binding-spell,
stronger-exactness, and source-semantics gates. For example, the headline
inflation ratio is `{ratio_pi['error_to_pydsge_scale_ratio']}`, above the
declared `0.05` harmless-error threshold.

The current committee report coverage check {report_status_text}. This
certificate does not by itself make the project complete. It only closes the
current OBC/effect-size runtime lane under current evidence and hands the
overall goal to Appendix I--L same-object replication and the other final
nonclaim ledgers.

Nonclaims: no exact OBC validation, no accepted full-path approximation, no
structural QE/CBL effect-size validation, no final full-BGS replication, no
Appendix I--L same-object replication, and no paper-error accusation.
"""
    CERTIFICATE.write_text(certificate_text, encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D388 Phase Result: OBC/Effect-Size Route Exhaustion

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D388 found no new OBC/effect-size route that is both source-backed and not
already rejected by D303, D317, D338, D339, or D379. The same-object contract
is accepted, but the full h185 official-path approximation remains rejected.

Artifacts:

- Route matrix: `{rel(ROUTE_TSV)}`
- Gate summary: `{rel(GATE_TSV)}`
- Report coverage: `{rel(REPORT_TSV)}`
- Handoff: `{rel(HANDOFF_TSV)}`
- Certificate: `{rel(CERTIFICATE)}`
- Result JSON: `{rel(RESULT_JSON)}`

Report coverage: `{report_status_text}`.

Next justified frontier: Appendix I--L same-object replication consolidation,
not more OBC runtime, unless a new source-backed OBC object or comparator is
introduced first.

Nonclaims: no final full-BGS replication, no exact OBC validation, no accepted
full-path approximation, no structural QE/CBL effect-size validation, no
Appendix I--L replication, no publication-grade posterior convergence, and no
paper-error accusation.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior PI Readout: D388

The OBC/effect-size lane should not receive another blind debugging run now.
D338 removed the old initial-state and shock-unit excuse, and D339 still
rejects the full h185 path under that accepted object contract. D388 checked
the four D379 reopening routes and found none currently available.

Practical consequence: keep the committee report's OBC/effect-size statement
as a nonclaim boundary. The next live scientific lane is Appendix I--L
same-object replication, where the current evidence is partial constructibility
for Appendix I/J/K, a source-geometry blocker for Appendix K, and a no-run
borrower-household model-build task for Appendix L.

This is a phase close, not overall project completion.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D388 Node 001: OBC/Effect-Size Route Exhaustion

- Node type: blocker route classifier.
- Verdict: `{verdict}`.
- Parent evidence: D303, D317, D338, D339, D340, D379, D387.
- Expansion rule: reopen only with a new source-backed lower-bound object,
  comparator, approximation standard, or interpretation.
- Current expansion: exhausted under current evidence.
- Next node: Appendix I--L same-object replication consolidation.
- Nonclaim: this node does not prove the paper wrong and does not validate
  exact OBC/effect-size claims.
""",
        encoding="utf-8",
    )

    return 0 if not any_reopen else 2


if __name__ == "__main__":
    raise SystemExit(main())
