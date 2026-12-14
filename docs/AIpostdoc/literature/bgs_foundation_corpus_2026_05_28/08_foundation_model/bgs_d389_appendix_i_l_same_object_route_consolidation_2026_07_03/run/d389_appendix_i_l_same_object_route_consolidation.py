#!/usr/bin/env python3
"""D389 Appendix I--L same-object route consolidation.

Reads existing Appendix I--L evidence and writes a compact committee-facing
route map. No runtime, sampler, optimizer, Dynare, or pydsge command is run.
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

D292 = BASE / "bgs_d292_appendix_i_l_public_route_freshness_2026_07_02"
D304 = BASE / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02"
D305 = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02"
D306 = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02"
D307 = BASE / "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02"
D341 = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02"
D351 = BASE / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02"
D358 = BASE / "bgs_d358_d352_d357_report_integration_and_next_debug_2026_07_02"
D377 = BASE / "bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03"
D388 = BASE / "bgs_d388_obc_effect_size_route_exhaustion_2026_07_03"

PLAN = ROOT / "docs/plans/bgs_d389_appendix_i_l_same_object_route_consolidation_plan_2026_07_03.md"
MASTER = ROOT / "docs/plans/ai_postdoc_master_program_2026-05-25.md"
REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
REPORT_TEXT = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"
REPORT_PDF = REPORT_DIR / "bgs_human_derivation_monograph_d176.pdf"

ROUTE_TSV = RUN / "d389_appendix_i_l_route_matrix.tsv"
RUNTIME_TSV = RUN / "d389_runtime_authorization_matrix.tsv"
REPORT_TSV = RUN / "d389_report_coverage.tsv"
HANDOFF_TSV = RUN / "d389_next_handoff.tsv"
RESULT_JSON = RUN / "d389_appendix_i_l_route_consolidation_result.json"
CERTIFICATE = PKG / "d389_appendix_i_l_same_object_route_consolidation_certificate.md"
PHASE_RESULT = PKG / "d389_phase_result.md"
READOUT = PKG / "senior_pi_readout_d389.md"
NODE_CARD = NODE_DIR / "d389_node_001_appendix_i_l_route_consolidation.md"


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, capture_output=True, check=False)
    return proc.stdout.strip() if proc.returncode == 0 else f"unknown: {proc.stderr.strip()}"


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def normalized_report_text() -> str:
    text = f"{read_text(REPORT_TEXT)}\n{read_text(REPORT_TEX)}"
    text = text.lower().replace("\u0015", "-").replace("\u0016", "-").replace("\x0c", " ")
    text = re.sub(r"\s+", " ", text)
    return text


def phase_verdict(path: Path) -> str:
    text = read_text(path)
    match = re.search(r"Verdict:\s*`([^`]+)`", text)
    if match:
        return match.group(1)
    match = re.search(r"```text\s*([^`\n]+)", text)
    if match:
        return match.group(1).strip()
    return "missing_or_unparsed"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    route_rows = [
        {
            "appendix": "I",
            "official_object": "endogenous-QE feedback robustness, including phi_qeb and phi_qek priors and Appendix I tables/figures",
            "source_seed_status": "finite_seed_available",
            "seed_evidence": "D305 source seed parses; phi_qeb and phi_qek beta priors added from Appendix I; prior-mean vector finite",
            "posterior_output_route": "missing_same_variant_posterior_and_output",
            "current_blocker": "D341/D352/D353 classify Appendix I as source-root-projected but pre-sampler blocked; no table/figure route",
            "runtime_next_action": "no_blind_runtime; only source-anchor-projected bounded mode/covariance plan if a new non-exhausted diagnostic is specified",
            "committee_status": "partial_constructibility_posterior_blocked",
            "nonclaim": "no Appendix I posterior tables I.2-I.3 or figures I.9-I.10 replication",
        },
        {
            "appendix": "J",
            "official_object": "strict pre-crisis no-balance-sheet-shock robustness with 2008Q2/2008Q3 endpoint ambiguity",
            "source_seed_status": "finite_seed_available_two_windows",
            "seed_evidence": "D306 parses both 1983Q1-2008Q2 and 1983Q1-2008Q3 strict seeds with 54 priors and finite lprob",
            "posterior_output_route": "missing_same_variant_posterior_and_output",
            "current_blocker": "D341/D351 bounded continuation remains partial; late-stage cloud gains are small but not covariance/sampler evidence",
            "runtime_next_action": "no sampler until a covariance/mode certificate preflight is planned from D351; endpoint ambiguity must remain explicit",
            "committee_status": "partial_constructibility_pre_sampler_blocked",
            "nonclaim": "no Appendix J table/figure/posterior replication and no endpoint adjudication",
        },
        {
            "appendix": "K",
            "official_object": "extended 1983Q1-2019Q4 benchmark robustness with balance-sheet observables",
            "source_seed_status": "runnable_seed_and_bounded_mechanics_available",
            "seed_evidence": "D306 finite seed; D361 late-stage candidate; D363-D368 bounded mechanics; D377 certificate integrated",
            "posterior_output_route": "runnable_but_same_object_posterior_blocked",
            "current_blocker": "D377: source-supported geometry/weak-identification and root/support coordinate issues; full54 chains weak and incoherent",
            "runtime_next_action": "no blind sampler; only new source-backed reduced target or committee-accepted nonidentification certificate",
            "committee_status": "runnable_geometry_blocker_certificate",
            "nonclaim": "no Appendix K posterior convergence, tables, IRFs, or same-object replication",
        },
        {
            "appendix": "L",
            "official_object": "borrower-household/private-loan model extension",
            "source_seed_status": "no_runtime_seed",
            "seed_evidence": "D307: official appendix has equations L.1-L.23 but captured YAML lacks borrower/private-loan state, steady-state, observables, posterior/output route",
            "posterior_output_route": "model_construction_required_before_posterior",
            "current_blocker": "source-led borrower model derivation and observable contract missing",
            "runtime_next_action": "write Appendix L derivation/model-construction package before any pydsge/Dynare runtime",
            "committee_status": "no_run_constructibility_blocker",
            "nonclaim": "no Appendix L executable model, posterior, or result replication",
        },
    ]

    runtime_rows = []
    for row in route_rows:
        can_runtime = "no"
        if row["appendix"] == "J":
            possible_future = "yes_after_new_covariance_preflight_plan"
        elif row["appendix"] == "I":
            possible_future = "yes_after_new_source_anchor_mode_plan"
        elif row["appendix"] == "K":
            possible_future = "not_without_new_source_backed_target_or_nonidentification_decision"
        else:
            possible_future = "not_before_model_construction"
        runtime_rows.append(
            {
                "appendix": row["appendix"],
                "runtime_authorized_now": can_runtime,
                "future_runtime_condition": possible_future,
                "reason": row["runtime_next_action"],
            }
        )

    report_text = normalized_report_text()
    report_rows = [
        {
            "check": "appendix_i_l_blocker_present",
            "status": "PASS" if ("appendix i--l" in report_text or "appendix i-l" in report_text) else "FAIL",
            "evidence": "report mentions Appendix I--L blocker",
        },
        {
            "check": "appendix_k_geometry_present",
            "status": "PASS" if ("appendix k" in report_text and "source-supported geometry" in report_text) else "WARN",
            "evidence": "report mentions Appendix K source-supported geometry if post-D377 wording is present",
        },
        {
            "check": "appendix_l_no_run_present",
            "status": "PASS" if ("appendix l" in report_text and "no-run" in report_text) else "WARN",
            "evidence": "report mentions Appendix L no-run/model-build boundary if present",
        },
        {
            "check": "no_appendix_replication_overclaim",
            "status": "PASS" if "does not replicate appendix i--l" in report_text or "does not replicate appendix i-l" in report_text else "WARN",
            "evidence": "report includes Appendix I--L nonclaim if rendered phrase survives extraction",
        },
    ]
    report_material_pass = all(row["status"] in {"PASS", "WARN"} for row in report_rows)

    handoff_rows = [
        {
            "rank": 1,
            "next_frontier": "final blocker-led report consolidation",
            "why": "D388 exhausted OBC route and D389 consolidates Appendix I--L as blocked/partial without authorizing blind runtime",
            "entry_condition": "D388 and D389 certificates accepted; no new source-backed object appears",
            "nonclaim_boundary": "final report may be restricted forensic committee submission only, not final full-BGS replication",
        },
        {
            "rank": 2,
            "next_frontier": "Appendix I/J source-anchor covariance preflight",
            "why": "only if the committee target requires extra Appendix I/J runtime beyond current blocker certificate",
            "entry_condition": "new plan must specify source-anchor projection or D351 covariance preflight and cannot run sampler blindly",
            "nonclaim_boundary": "preflight cannot claim posterior replication",
        },
        {
            "rank": 3,
            "next_frontier": "Appendix L source-led derivation/model construction",
            "why": "only legitimate Appendix L path before runtime",
            "entry_condition": "derive borrower-household/private-loan contract from official equations and map observables",
            "nonclaim_boundary": "model construction is not Appendix L replication",
        },
    ]

    write_tsv(
        ROUTE_TSV,
        route_rows,
        [
            "appendix",
            "official_object",
            "source_seed_status",
            "seed_evidence",
            "posterior_output_route",
            "current_blocker",
            "runtime_next_action",
            "committee_status",
            "nonclaim",
        ],
    )
    write_tsv(RUNTIME_TSV, runtime_rows, ["appendix", "runtime_authorized_now", "future_runtime_condition", "reason"])
    write_tsv(REPORT_TSV, report_rows, ["check", "status", "evidence"])
    write_tsv(HANDOFF_TSV, handoff_rows, ["rank", "next_frontier", "why", "entry_condition", "nonclaim_boundary"])

    verdict = "D389_APPENDIX_I_L_ROUTE_CONSOLIDATED_NO_BLIND_RUNTIME_AUTHORIZED"
    result = {
        "phase": "D389",
        "verdict": verdict,
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "runtime_authorized_now": False,
        "report_material_pass": report_material_pass,
        "phase_verdicts": {
            "D292": phase_verdict(D292 / "d292_phase_result.md"),
            "D304": phase_verdict(D304 / "d304_phase_result.md"),
            "D305": phase_verdict(D305 / "d305_phase_result.md"),
            "D306": phase_verdict(D306 / "d306_phase_result.md"),
            "D307": phase_verdict(D307 / "d307_phase_result.md"),
            "D341": phase_verdict(D341 / "d341_phase_result.md"),
            "D351": phase_verdict(D351 / "d351_phase_result.md"),
            "D358": phase_verdict(D358 / "d358_phase_result.md"),
            "D377": phase_verdict(D377 / "d377_phase_result.md"),
            "D388": phase_verdict(D388 / "d388_phase_result.md"),
        },
        "artifacts": {
            "route_matrix": rel(ROUTE_TSV),
            "runtime_authorization": rel(RUNTIME_TSV),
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
        },
        "nonclaims": [
            "no_appendix_i_l_same_object_replication",
            "no_appendix_i_j_k_posterior_convergence",
            "no_appendix_l_executable_readiness",
            "no_paper_error_accusation",
            "no_final_full_bgs_replication",
            "no_overall_committee_submission_completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    route_paragraphs = "\n\n".join(
        f"- Appendix {row['appendix']}: {row['committee_status']}. {row['current_blocker']} "
        f"Next legitimate action: {row['runtime_next_action']}"
        for row in route_rows
    )
    CERTIFICATE.write_text(
        f"""# D389 Appendix I--L Same-Object Route Consolidation Certificate

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D389 consolidates the Appendix I--L lane after D388. The public/package-local
evidence does not authorize blind runtime. Appendix I, J, and K have real
construction evidence, but no same-object posterior/output route. Appendix L
is a source-led borrower-model construction problem before runtime.

{route_paragraphs}

The scientific consequence is precise. Appendix I--L remains a public-route
same-object replication blocker. This is not a claim that private author
materials do not exist and not a claim that the published appendix is wrong.
It is a statement about the current public/package-local replication route.

Nonclaims: no Appendix I--L same-object replication, no Appendix I/J/K
posterior convergence, no Appendix L executable readiness, no final full-BGS
replication, no paper-error accusation, and no overall committee-submission
completion.
""",
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        f"""# D389 Phase Result: Appendix I--L Route Consolidation

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D389 writes the current Appendix I--L same-object route map and authorizes no
blind runtime. Appendix I/J/K are partially constructible but posterior/output
blocked; Appendix K also has a source-supported geometry blocker; Appendix L
requires source-led borrower-model construction before any runtime seed is
legitimate.

Artifacts:

- Route matrix: `{rel(ROUTE_TSV)}`
- Runtime authorization matrix: `{rel(RUNTIME_TSV)}`
- Report coverage: `{rel(REPORT_TSV)}`
- Handoff: `{rel(HANDOFF_TSV)}`
- Certificate: `{rel(CERTIFICATE)}`
- Result JSON: `{rel(RESULT_JSON)}`

Next justified frontier: final blocker-led report consolidation, unless a new
source-backed Appendix I/J runtime preflight or Appendix L model-construction
plan is explicitly required by the committee target.

Nonclaims: no Appendix I--L replication, no Appendix I/J/K posterior
convergence, no Appendix L executable readiness, no final full-BGS replication,
no paper-error claim, and no overall committee-submission completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        """# Senior PI Readout: D389

Appendix I--L is now consolidated rather than scattered across dozens of node
records. The route status is: Appendix I/J/K have finite seeds or bounded
mechanics but no same-object posterior/output route; Appendix K is especially
well studied and currently blocked by source-supported geometry; Appendix L is
not runtime-ready because the borrower/private-loan model and observable
contract have not been constructed from the appendix equations.

No blind Appendix runtime is justified at this point. The next best committee
move is a final blocker-led report consolidation, with optional future work
only if we deliberately choose an Appendix I/J covariance preflight or an
Appendix L source-led model-construction package.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D389 Node 001: Appendix I--L Route Consolidation

- Verdict: `{verdict}`.
- Node type: same-object replication route classifier.
- Runtime authorized now: no.
- Appendix I/J/K: partial constructibility, posterior/output blocked.
- Appendix K: runnable mechanics, source-supported geometry blocker.
- Appendix L: source-led borrower-model construction required before runtime.
- Next node: final blocker-led report consolidation or a deliberately scoped
  Appendix I/J/L follow-up plan.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
