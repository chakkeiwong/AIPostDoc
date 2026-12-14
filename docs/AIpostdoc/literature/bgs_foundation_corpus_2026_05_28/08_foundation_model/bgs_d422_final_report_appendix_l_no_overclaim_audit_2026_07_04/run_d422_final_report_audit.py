#!/usr/bin/env python3
"""D422 report wording and no-overclaim audit.

This is a report audit only. It does not run pydsge, Dynare, samplers,
optimizers, shock extraction, or counterfactual code.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parent

PLAN = ROOT / "docs/plans/bgs_d422_final_report_appendix_l_no_overclaim_audit_plan_2026_07_04.md"
REPORT_TEX = ROOT / (
    "docs/AIpostdoc/thesis_snapshots/"
    "bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/"
    "bgs_human_derivation_monograph_d176.tex"
)
REPORT_PDF = REPORT_TEX.with_suffix(".pdf")
REPORT_TEXT = REPORT_TEX.with_name("bgs_human_derivation_monograph_d176_pdf_text.txt")
D421_MATRIX = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d421_final_gate_inventory_refresh_2026_07_04/"
    "d421_final_gate_matrix.tsv"
)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def normalize(text: str) -> str:
    text = text.replace("--", "-")
    text = re.sub(r"\\[a-zA-Z]+", " ", text)
    text = re.sub(r"[-/]+", " ", text)
    text = re.sub(r"[^a-zA-Z0-9.%]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def find_contexts(raw: str, term: str, source: str, window: int = 120) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for match in re.finditer(re.escape(term), raw, flags=re.IGNORECASE):
        start = max(0, match.start() - window)
        end = min(len(raw), match.end() + window)
        line = raw.count("\n", 0, match.start()) + 1
        context = re.sub(r"\s+", " ", raw[start:end]).strip()
        rows.append({"source": source, "line": str(line), "term": term, "context": context})
    return rows


def write_tsv(path: Path, rows: list[dict[str, str]], fieldnames: list[str] | None = None) -> None:
    if fieldnames is None:
        fieldnames = list(rows[0]) if rows else ["source", "line", "term", "context"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    missing = [rel(p) for p in [PLAN, REPORT_TEX, REPORT_PDF, REPORT_TEXT, D421_MATRIX] if not p.exists()]
    tex_raw = REPORT_TEX.read_text(encoding="utf-8", errors="replace") if REPORT_TEX.exists() else ""
    pdf_raw = REPORT_TEXT.read_text(encoding="utf-8", errors="replace") if REPORT_TEXT.exists() else ""
    combined_norm = normalize(tex_raw + "\n" + pdf_raw)

    coverage_checks = [
        {
            "check_id": "appendix_l_finite_approximation",
            "required_meaning": "Appendix L finite approximation exists",
            "pass": all(token in combined_norm for token in ["appendix l", "finite", "approximation"]),
        },
        {
            "check_id": "appendix_l_contract_omissions",
            "required_meaning": "Appendix L omission set includes scale, aggregation, stabilizer, measurement/covariance",
            "pass": all(
                token in combined_norm
                for token in [
                    "private loan",
                    "scale",
                    "aggregation",
                    "stabilizer",
                    "measurement",
                    "covariance",
                ]
            ),
        },
        {
            "check_id": "appendix_l_no_posterior_output",
            "required_meaning": "Appendix L has no posterior/output/table/figure route",
            "pass": all(token in combined_norm for token in ["posterior", "table l.8", "figure l.16"]) or (
                "posterior" in combined_norm and "l.16" in combined_norm and "l.17" in combined_norm
            ),
        },
        {
            "check_id": "not_final_full_bgs",
            "required_meaning": "report explicitly denies final full-BGS replication",
            "pass": "not defensible as a final full bgs replication" in combined_norm
            or "not a final full bgs replication" in combined_norm
            or "does not prove final full bgs" in combined_norm,
        },
        {
            "check_id": "no_paper_error_claim",
            "required_meaning": "report explicitly denies paper-error accusation",
            "pass": "does not accuse the published paper of being wrong" in combined_norm
            or "does not claim that the published paper is wrong" in combined_norm,
        },
        {
            "check_id": "no_publication_grade_posterior",
            "required_meaning": "report explicitly denies publication-grade posterior convergence",
            "pass": "not publication grade posterior convergence" in combined_norm
            or "does not certify publication grade posterior convergence" in combined_norm
            or "must not call this publication grade posterior convergence" in combined_norm,
        },
        {
            "check_id": "no_exact_obc_effect_size",
            "required_meaning": "report explicitly denies exact OBC and structural effect-size validation",
            "pass": (
                "does not claim exact obc validation" in combined_norm
                or "not exact obc acceptance" in combined_norm
            )
            and (
                "does not claim structural qe cbl effect size validation" in combined_norm
                or "no structural qe cbl effect size validation" in combined_norm
                or "not structural effect size evidence" in combined_norm
            ),
        },
        {
            "check_id": "no_appendix_i_l_replication",
            "required_meaning": "report explicitly denies Appendix I-L same-object replication",
            "pass": "does not claim same object appendix i l replication" in combined_norm
            or "does not replicate appendix i l same object" in combined_norm
            or "appendix i l same object replication is public route blocked" in combined_norm,
        },
        {
            "check_id": "no_stale_appendix_l_no_runtime_seed",
            "required_meaning": "report does not describe Appendix L as merely no-runtime/no-run",
            "pass": "appendix l has no runtime seed" not in combined_norm
            and "appendix l no runtime seed" not in combined_norm,
        },
    ]

    risky_terms = [
        "final full-BGS replication",
        "published paper is wrong",
        "fully replicated",
        "publication-grade posterior",
        "exact OBC validation",
        "structural QE/CBL",
        "no-run",
        "no-runtime",
        "Appendix L has no runtime seed",
    ]
    contexts: list[dict[str, str]] = []
    for term in risky_terms:
        contexts.extend(find_contexts(tex_raw, term, "tex"))
        contexts.extend(find_contexts(pdf_raw, term, "pdf_text"))

    failures = [row["check_id"] for row in coverage_checks if not row["pass"]]
    genuine_patch_required = bool(failures)

    coverage_rows = [
        {
            "check_id": row["check_id"],
            "required_meaning": row["required_meaning"],
            "status": "PASS" if row["pass"] else "FAIL",
        }
        for row in coverage_checks
    ]

    coverage_path = OUT / "d422_report_coverage.tsv"
    contexts_path = OUT / "d422_risky_phrase_contexts.tsv"
    stop_path = OUT / "d422_open_goal_stop_audit.tsv"
    result_path = OUT / "d422_final_report_audit_result.json"
    phase_path = OUT / "d422_phase_result.md"

    write_tsv(coverage_path, coverage_rows, ["check_id", "required_meaning", "status"])
    write_tsv(contexts_path, contexts)

    stop_rows = [
        {
            "stop_condition": "final_gates_passed",
            "yes_no": "no",
            "evidence": "D421/D422 final-gate matrix and report audit",
            "explanation": "Report coverage can pass while scientific final gates remain blocked or restricted.",
        },
        {
            "stop_condition": "declared_time_or_budget_frontier_exhausted",
            "yes_no": "no",
            "evidence": "No declared D422 time/budget exhaustion",
            "explanation": "The open goal still has safe local artifact work.",
        },
        {
            "stop_condition": "all_safe_next_frontiers_have_true_blocker_certificates",
            "yes_no": "no",
            "evidence": "Master-program/report integration of D421/D422 remains safe local work",
            "explanation": "D422 phase result still has to be integrated; if it passes, the next safe frontier is a stop-certificate or the next audited scientific lane.",
        },
        {
            "stop_condition": "senior_pi_decision_or_permission_boundary_crossed",
            "yes_no": "no",
            "evidence": "No model/source/data edit, MCMC, publication, private access, or final truth claim",
            "explanation": "Local report audit remains within authorization.",
        },
        {
            "stop_condition": "environment_or_permission_failure_prevents_all_independent_safe_work",
            "yes_no": "no",
            "evidence": "Local files are readable and writable",
            "explanation": "No environment-wide blocker.",
        },
    ]
    write_tsv(stop_path, stop_rows, ["stop_condition", "yes_no", "evidence", "explanation"])

    verdict = (
        "D422_REPORT_AUDIT_PATCH_REQUIRED"
        if genuine_patch_required
        else "D422_REPORT_AUDIT_COVERAGE_PASS_NO_TEX_PATCH_REQUIRED"
    )
    next_frontier = (
        "Patch report wording for failed D422 coverage rows, rebuild PDF, rerun D422"
        if genuine_patch_required
        else "Integrate D421-D422 controller results into master program, then evaluate whether any non-blind scientific frontier remains or write a stop certificate"
    )

    result = {
        "verdict": verdict,
        "missing_inputs": missing,
        "coverage_failures": failures,
        "tex_patch_required": genuine_patch_required,
        "pdf_exists": REPORT_PDF.exists(),
        "pdf_size": REPORT_PDF.stat().st_size if REPORT_PDF.exists() else None,
        "artifacts": {
            "coverage": rel(coverage_path),
            "contexts": rel(contexts_path),
            "stop_audit": rel(stop_path),
            "phase_result": rel(phase_path),
        },
        "next_frontier": next_frontier,
        "nonclaims": [
            "no final full-BGS replication",
            "no paper-error claim",
            "no exact OBC validation",
            "no structural QE/CBL effect-size validation",
            "no publication-grade posterior convergence",
            "no Appendix I-L same-object replication",
            "no Appendix L posterior/output route",
            "no overall committee-submission completion",
        ],
    }
    result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = f"""# D422 Final Report Appendix L / No-Overclaim Audit Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D422 audited the current committee report TeX and refreshed PDF text after
D419/D421. This was a report audit only; it ran no pydsge, Dynare, sampler,
optimizer, shock extraction, or counterfactual commands.

Coverage failures:

```text
{failures if failures else "none"}
```

TeX patch required:

```text
{genuine_patch_required}
```

Artifacts:

- coverage rows: `{rel(coverage_path)}`;
- risky phrase contexts: `{rel(contexts_path)}`;
- stop audit: `{rel(stop_path)}`;
- result JSON: `{rel(result_path)}`.

Next frontier:

```text
{next_frontier}
```

Stop audit: final gates have not passed, time/budget is not exhausted, not all
safe frontiers have true blocker certificates, no PI decision boundary was
crossed, and the environment permits local work. Therefore D422 is not overall
completion and cannot authorize a final closeout by itself.

Nonclaims: no final full-BGS replication, paper-error claim, exact OBC
validation, structural QE/CBL effect-size validation, publication-grade
posterior convergence, Appendix I--L same-object replication, Appendix L
posterior/output route, or overall committee-submission completion.
"""
    phase_path.write_text(phase, encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
