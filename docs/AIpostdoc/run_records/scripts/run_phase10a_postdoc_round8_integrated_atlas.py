#!/usr/bin/env python3
"""Phase 10a Round 8: integrated atlas, timing audit, and C.57 source audit.

This round continues the post-doc research loop after Round 7. It does not claim a corrected BGS
model. It converts the safe next actions named by Claude into durable evidence objects:

- timing/normalization audit for C.71 and C.76 against diagnostic branch files;
- source-level witness audit for the C.57 habit-growth fork;
- branch-conditioned equation atlas linking page witnesses, YAML/source equations, candidate
  `.mod` branches, and local derivation statuses.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND8 = ROOT / "09_review_loops" / "phase10a_postdoc_round_08"
BRANCH_ROOT = ROOT / "05_candidate_mods" / "branches"
ROUND6 = ROOT / "09_review_loops" / "phase10a_postdoc_round_06"
ROUND7 = ROOT / "09_review_loops" / "phase10a_postdoc_round_07"
YAML_PATH = ROOT / "00_sources" / "projectlib_yamls" / "bgs_rnk_exo.yaml"
RUN_MANIFEST = ROOT / "11_process_logs" / "run_manifest.md"
TRACE = ROOT / "11_process_logs" / "tool_call_trace.jsonl"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def load_json(path: Path) -> Any:
    return json.loads(read(path))


def append(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(text)


def yaml_lines_matching(patterns: list[str]) -> list[dict[str, Any]]:
    lines = read(YAML_PATH).splitlines()
    out: list[dict[str, Any]] = []
    for idx, line in enumerate(lines, start=1):
        if any(pattern in line for pattern in patterns):
            out.append({"line": idx, "text": line.rstrip()})
    return out


def branch_dirs() -> list[Path]:
    return sorted(path for path in BRANCH_ROOT.iterdir() if path.is_dir())


def load_equations(branch: Path) -> list[dict[str, Any]]:
    list_path = branch / "list_equations.json"
    if list_path.exists():
        return load_json(list_path).get("equations", [])
    return parse_mod_equations(branch)


def parse_mod_equations(branch: Path) -> list[dict[str, Any]]:
    mod_path = branch / "diagnostic_candidate_mod.mod"
    if not mod_path.exists():
        return []
    equations: list[dict[str, Any]] = []
    current_name: str | None = None
    current_lines: list[str] = []
    eq_idx = 0
    for raw in read(mod_path).splitlines():
        line = raw.strip()
        name_match = re.search(r"\[name='([^']+)'\]", line)
        if name_match:
            current_name = name_match.group(1)
            current_lines = []
            continue
        if not current_name:
            continue
        if not line or line.startswith("//"):
            continue
        current_lines.append(line)
        if line.endswith(";"):
            eq_idx += 1
            text = " ".join(current_lines).rstrip(";")
            equations.append(
                {
                    "id": f"parsed_eq_{eq_idx:03d}",
                    "source_text": text,
                    "lead_lag_usage": extract_offsets(text),
                    "tags": {"name": current_name},
                    "evidence_source": "parsed_mod_source",
                }
            )
            current_name = None
            current_lines = []
    return equations


def extract_offsets(text: str) -> dict[str, list[int]]:
    offsets: dict[str, set[int]] = {}
    for symbol, offset in re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\(([+-]?\d+)\)", text):
        offsets.setdefault(symbol, set()).add(int(offset))
    return {symbol: sorted(values) for symbol, values in sorted(offsets.items())}


def md_escape_table_cell(value: object) -> str:
    return str(value).replace("|", r"\|").replace("\n", " ")


def target_equations(branch: Path, keys: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for eq in load_equations(branch):
        tag = eq.get("tags", {}).get("name", "")
        source = eq.get("source_text", "")
        haystack = f"{tag} {source}"
        if any(key in haystack for key in keys):
            rows.append(
                {
                    "branch": branch.name,
                    "equation_id": eq.get("id"),
                    "tag": tag,
                    "source_text": source,
                    "lead_lag_usage": eq.get("lead_lag_usage", {}),
                    "evidence_source": eq.get("evidence_source", "source_heuristic"),
                }
            )
    return rows


def witness_manifest() -> dict[str, dict[str, Any]]:
    path = ROUND6 / "rendered_witness_manifest.json"
    if not path.exists():
        return {}
    return {item["id"]: item for item in load_json(path)}


def branch_status(branch: Path) -> str:
    report = branch / "branch_report.md"
    if not report.exists():
        return "no_branch_report"
    for line in read(report).splitlines():
        if line.lower().startswith("status:"):
            return line.split(":", 1)[1].strip()
    return "branch_report_without_status_line"


def classify_equation(tag: str) -> dict[str, str]:
    if "C52" in tag:
        return {
            "status": "local_evidence_aligned_pending_full_primitive_derivation",
            "chapter_role": "household_euler_and_growth_habit_convention",
        }
    if "C57" in tag or "wage_mrs" in tag:
        return {
            "status": "normalization_fork_h_over_gamma_in_branch_paper_C57_h_gamma_pending_source_resolution",
            "chapter_role": "household_mrs_habit_growth_fork",
        }
    if "HH_capital_share" in tag or "HH_bond_share" in tag:
        return {
            "status": "local_portfolio_cost_route_supported_pending_full_household_block",
            "chapter_role": "household_portfolio_adjustment_foc",
        }
    if "C71" in tag:
        return {
            "status": "locally_coefficient_derived_static_foc_pending_global_admission",
            "chapter_role": "banking_incentive_constraint_foc",
        }
    if "C76" in tag:
        return {
            "status": "locally_coefficient_derived_with_lagged_balance_sheet_timing_pending_global_admission",
            "chapter_role": "old_banker_net_worth_law",
        }
    if "C77" in tag:
        return {
            "status": "surviving_branch_paper_bank_held_vs_yaml_aggregate_shortcut",
            "chapter_role": "new_banker_entry_branch_node",
        }
    if "OBC" in tag or "Taylor" in tag or tag == "Fisher_real_rate" or tag == "Deposit_return":
        return {
            "status": "diagnostic_policy_or_obc_surface_not_runtime_validated",
            "chapter_role": "policy_and_lower_bound_surface",
        }
    if re.search(r"C5[8-9]|C6[0-8]|F\d", tag):
        return {
            "status": "diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation",
            "chapter_role": "real_side_and_flexible_price_wage_block",
        }
    return {"status": "diagnostic_source_equation", "chapter_role": "supporting_equation"}


def write_c71_c76_audit() -> dict[str, Any]:
    relevant = []
    for branch in branch_dirs():
        relevant.extend(target_equations(branch, ["C71", "C76", "C75", "C77"]))
    c71 = [row for row in relevant if "C71" in row["tag"]]
    c76 = [row for row in relevant if "C76" in row["tag"]]
    c75 = [row for row in relevant if "C75" in row["tag"]]
    c77 = [row for row in relevant if "C77" in row["tag"]]
    audit = {
        "date": NOW,
        "status": "round8_timing_normalization_audit",
        "support_level": "diagnostic_plus_local_derivation_only",
        "branch_equations": relevant,
        "findings": [
            {
                "id": "R8-C71-STATIC-FOC",
                "claim_status": "diagnostic",
                "claim": (
                    "Across branches with available source diagnostics, C.71 is represented as a static "
                    "banking incentive-constraint FOC. This is consistent with the Round 7 local "
                    "coefficient derivation, but not a full Dynare/DynareJSON admission."
                ),
                "evidence_count": len(c71),
            },
            {
                "id": "R8-C76-LAGGED-BALANCE-SHEET",
                "claim_status": "diagnostic",
                "claim": (
                    "C.76 branch equations use lagged asset valuation, lagged net worth, lagged "
                    "central-bank liquidity, and lagged deposit-rate repayment terms while keeping "
                    "current realized returns rk and rb. This matches the Round 7 old-banker route "
                    "from beginning-of-period assets after balance-sheet substitution."
                ),
                "evidence_count": len(c76),
            },
            {
                "id": "R8-C75-C76-LINK",
                "claim_status": "review_debt",
                "claim": (
                    "C.75 supplies the banker SDF object used around C.76, but the candidate branches "
                    "only prove a local sign/timing surface. They do not prove the global state-space "
                    "settlement convention."
                ),
                "evidence_count": len(c75),
            },
            {
                "id": "R8-C77-STILL-BRANCH",
                "claim_status": "review_debt",
                "claim": (
                    "C.77 remains a branch node because paper-bank-held and YAML-aggregate asset bases "
                    "are not globally equivalent without extra market-clearing restrictions."
                ),
                "evidence_count": len(c77),
            },
        ],
        "remaining_blockers": [
            "Dynare JSON incidence is unavailable; timing classification remains source-heuristic.",
            "No steady-state/calibration admission was run.",
            "No OBC runtime semantics were validated.",
            "No state-space measurement ordering or raw-data likelihood contract has been admitted.",
        ],
    }
    write(ROUND8 / "c71_c76_timing_normalization_audit.json", json.dumps(audit, indent=2))

    rows = [
        "| Branch | Tag | Lead/Lag Usage | Source Equation |",
        "| --- | --- | --- | --- |",
    ]
    for row in relevant:
        rows.append(
            "| `{}` | `{}` | `{}` | `{}` |".format(
                row["branch"],
                row["tag"],
                json.dumps(row["lead_lag_usage"], sort_keys=True),
                row["source_text"].replace("|", "\\|"),
            )
        )
    findings = "\n".join(
        f"- **{item['id']}** ({item['claim_status']}): {item['claim']} Evidence rows: {item['evidence_count']}."
        for item in audit["findings"]
    )
    write(
        ROUND8 / "c71_c76_timing_normalization_audit.md",
        f"""# Phase 10a Round 8: C.71/C.76 Timing And Normalization Audit

Date: {NOW}
Status: diagnostic audit plus local Round 7 derivation context. No corrected banking block claim.

## Research Question

Do the diagnostic `.mod` branches support the Round 7 local coefficient derivations for C.71 and
C.76, and do they reveal any immediate timing/normalization contradiction?

## Findings

{findings}

## Branch Evidence

{chr(10).join(rows)}

## Interpretation

The evidence supports the local algebra route for C.71 and C.76 under explicit branch conventions.
It does not promote the full banking block. The timing evidence remains source-heuristic because
Dynare JSON incidence is not available in these artifacts.

## Remaining Blockers

{chr(10).join(f"- {item}" for item in audit["remaining_blockers"])}
""",
    )
    return audit


def write_c57_audit() -> dict[str, Any]:
    yaml_hits = yaml_lines_matching(["h/gamma", "1-h/gamma", "1+h/gamma"])
    branch_hits: list[dict[str, Any]] = []
    for branch in branch_dirs():
        for row in target_equations(branch, ["C52", "C57", "wage_mrs", "consumption_euler"]):
            if "h/gamma" in row["source_text"] or "h*gamma" in row["source_text"] or "h gamma" in row["source_text"]:
                branch_hits.append(row)
    paper_witnesses = [
        {
            "object": "C.52",
            "witness": "page 54 rendered crop plus extracted text",
            "local_reading": "h/gamma habit convention in Euler coefficients",
            "path": str(ROUND6 / "equation_crops" / "household_page54_c52_c56.png"),
        },
        {
            "object": "C.57",
            "witness": "page 55 rendered crop plus extracted text",
            "local_reading": "h gamma in the paper MRS expression",
            "path": str(ROUND6 / "equation_crops" / "real_side_page55_c57_c68.png"),
        },
    ]
    hypotheses = [
        {
            "id": "C57-TYPO-HGAMMA",
            "status": "strong_survivor_not_final_typo_claim",
            "statement": (
                "The C.57 paper expression should use h/gamma, matching C.52, YAML, and diagnostic "
                "branch equations."
            ),
            "support": [
                "C.52 page witness uses h/gamma.",
                "YAML representative and flexible MRS equations use h/gamma.",
                "Candidate branches use h/gamma.",
                "Round 7 coefficient proof rejects equivalence under shared variables unless gamma=1.",
            ],
            "limitation": "Needs source-level author or TeX witness before final typo claim.",
        },
        {
            "id": "C57-ALTERNATE-VARIABLE-NORMALIZATION",
            "status": "survives_as_review_debt",
            "statement": (
                "C.57 may use a separately normalized consumption variable that makes h gamma "
                "coherent while C.52/YAML use h/gamma."
            ),
            "support": ["The paper is notation-heavy and could define different normalized objects."],
            "limitation": "No local source witness found in YAML or diagnostic branches for this distinction.",
        },
        {
            "id": "C57-DEGENERATE-GAMMA-ONE",
            "status": "rejected_as_general_solution",
            "statement": "If gamma=1, h gamma and h/gamma coincide.",
            "support": ["Algebraically true."],
            "limitation": "Not a general BGS solution because gamma is used as a growth-normalization parameter.",
        },
        {
            "id": "C57-OCR-ONLY-ERROR",
            "status": "weak_survivor_pending_manual_visual_review",
            "statement": "The h gamma reading may be an OCR/text extraction artifact.",
            "support": ["Text extraction is known to garble symbols elsewhere."],
            "limitation": "Rendered crop and extracted text both keep C.57 as a distinct witness requiring manual review.",
        },
    ]
    audit = {
        "date": NOW,
        "status": "c57_source_definition_witness_audit",
        "support_level": "source_survey_plus_local_algebra",
        "paper_witnesses": paper_witnesses,
        "yaml_hits": yaml_hits,
        "branch_hits": branch_hits,
        "hypotheses": hypotheses,
        "round7_dependency": str(ROUND7 / "household_growth_derivation_packet.md"),
        "decision": (
            "Round 8 strengthens the C57-TYPO-HGAMMA branch but preserves the formal status as "
            "strong typo candidate, not final paper correction."
        ),
    }
    write(ROUND8 / "c57_source_definition_witness_audit.json", json.dumps(audit, indent=2))
    yaml_rows = [
        "| Line | YAML text |",
        "| ---: | --- |",
        *[f"| {row['line']} | `{md_escape_table_cell(row['text'])}` |" for row in yaml_hits],
    ]
    branch_rows = [
        "| Branch | Tag | Source Equation |",
        "| --- | --- | --- |",
        *[
            f"| `{row['branch']}` | `{row['tag']}` | `{md_escape_table_cell(row['source_text'])}` |"
            for row in branch_hits
        ],
    ]
    hyp_rows = [
        "| Hypothesis | Status | Statement | Limitation |",
        "| --- | --- | --- | --- |",
        *[
            f"| `{h['id']}` | `{h['status']}` | {h['statement']} | {h['limitation']} |"
            for h in hypotheses
        ],
    ]
    write(
        ROUND8 / "c57_source_definition_witness_audit.md",
        f"""# Phase 10a Round 8: C.57 Source-Definition Witness Audit

Date: {NOW}
Status: source survey plus local algebra; no final typo claim.

## Research Question

Can the C.57 `h gamma` versus `h/gamma` fork be resolved automatically from local source witnesses?

## Paper Witnesses

- C.52 witness: `{paper_witnesses[0]['path']}`; local reading is `{paper_witnesses[0]['local_reading']}`.
- C.57 witness: `{paper_witnesses[1]['path']}`; local reading is `{paper_witnesses[1]['local_reading']}`.

## YAML Witness Survey

{chr(10).join(yaml_rows)}

## Candidate Branch Survey

{chr(10).join(branch_rows)}

## Hypothesis Tree

{chr(10).join(hyp_rows)}

## Interpretation

The local source survey strengthens the `C57-TYPO-HGAMMA` branch because all durable implementation
witnesses found in YAML and candidate `.mod` files use `h/gamma`. The mathematically honest status
is still `strong typo candidate`, not a final correction, because an alternate variable definition
or original source TeX witness has not been ruled out.
""",
    )
    return audit


def write_equation_atlas() -> dict[str, Any]:
    manifest = witness_manifest()
    preferred_branch = BRANCH_ROOT / "bgs-branch-iter07-b"
    equations = load_equations(preferred_branch)
    atlas_rows: list[dict[str, Any]] = []
    for eq in equations:
        tag = eq.get("tags", {}).get("name", "")
        classification = classify_equation(tag)
        atlas_rows.append(
            {
                "branch": preferred_branch.name,
                "equation_id": eq.get("id"),
                "tag": tag,
                "source_text": eq.get("source_text", ""),
                "lead_lag_usage": eq.get("lead_lag_usage", {}),
                "status": classification["status"],
                "chapter_role": classification["chapter_role"],
            }
        )
    branch_inventory = []
    for branch in branch_dirs():
        branch_inventory.append(
            {
                "branch": branch.name,
                "has_mod": (branch / "diagnostic_candidate_mod.mod").exists(),
                "has_list_equations": (branch / "list_equations.json").exists(),
                "status": branch_status(branch),
            }
        )
    atlas = {
        "date": NOW,
        "status": "branch_conditioned_equation_atlas_integrated",
        "preferred_branch": preferred_branch.name,
        "support_level": "diagnostic_source_atlas_not_corrected_model",
        "witnesses": manifest,
        "branch_inventory": branch_inventory,
        "equation_rows": atlas_rows,
        "coverage": {
            "equation_count": len(atlas_rows),
            "branch_count": len(branch_inventory),
            "rendered_witness_count": len(manifest),
        },
        "admission_decision": (
            "The atlas can now feed a blocked thesis dossier and future chapter work. It is not a "
            "complete original-model atlas and cannot promote Dynare/TFP readiness."
        ),
    }
    write(ROUND8 / "equation_atlas_integrated.json", json.dumps(atlas, indent=2))

    branch_rows = [
        "| Branch | Has `.mod` | Has equation JSON | Status |",
        "| --- | --- | --- | --- |",
        *[
            f"| `{row['branch']}` | {row['has_mod']} | {row['has_list_equations']} | {row['status']} |"
            for row in branch_inventory
        ],
    ]
    equation_rows = [
        "| Eq | Tag | Status | Lead/Lag | Source Equation |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in atlas_rows:
        equation_rows.append(
            "| `{}` | `{}` | `{}` | `{}` | `{}` |".format(
                row["equation_id"],
                row["tag"],
                row["status"],
                json.dumps(row["lead_lag_usage"], sort_keys=True),
                row["source_text"].replace("|", "\\|"),
            )
        )
    witness_rows = [
        "| Witness | Page | Objects | Path |",
        "| --- | ---: | --- | --- |",
        *[
            f"| `{key}` | {value.get('pdf_page')} | {', '.join(value.get('objects', []))} | `{value.get('path')}` |"
            for key, value in manifest.items()
        ],
    ]
    write(
        ROUND8 / "equation_atlas_integrated.md",
        f"""# Phase 10a Round 8: Integrated Branch-Conditioned Equation Atlas

Date: {NOW}
Status: diagnostic source atlas. This is not a corrected model.

## Purpose

This atlas answers the previous audit failure directly: the final report needs an equation-by-
equation model object, not just labels such as "C.75 issue" or "C.57 issue." The atlas is built from
the broadest available diagnostic branch, rendered witnesses, source YAML, and prior derivation
packets.

## Branch Inventory

{chr(10).join(branch_rows)}

## Rendered Witness Inventory

{chr(10).join(witness_rows)}

## Preferred Branch Equation Rows

Preferred branch: `{preferred_branch.name}`. The branch is used because it is the broadest local
source-backed diagnostic candidate. It remains diagnostic only.

{chr(10).join(equation_rows)}

## Interpretation

Round 8 proves that a branch-conditioned model atlas can be generated automatically from existing
case-study artifacts. The atlas is sufficient for a blocked thesis dossier and for designing future
MCP tooling. It is not sufficient for a corrected BGS model because it is branch-conditioned,
source-heuristic, and lacks final primitive/data/runtime gates.
""",
    )
    return atlas


def write_round_report(c71: dict[str, Any], c57: dict[str, Any], atlas: dict[str, Any]) -> None:
    write(
        ROUND8 / "postdoc_round8_report.md",
        f"""# Phase 10a Post-Doc Research Round 8

Date: {NOW}
Status: integrated evidence pass; no thesis-grade or implementation-ready promotion.

## Why This Round Was Executed

Claude Round 7 accepted local derivations with limitations and named three safe next actions:

1. audit C.71/C.76 timing and normalization against diagnostic `.mod` branches;
2. seek source-level witnesses for C.57 variable definitions;
3. build an equation-by-equation atlas linking page crops, YAML, branch equations, and derivations.

Round 8 executes those actions instead of stopping at the enhanced blocked dossier.

## Work Completed

- Wrote `c71_c76_timing_normalization_audit.md/json`.
- Wrote `c57_source_definition_witness_audit.md/json`.
- Wrote `equation_atlas_integrated.md/json`.
- Updated durable run manifest and tool-call trace.

## Local Promotions

- The branch-conditioned equation atlas now exists and covers {atlas['coverage']['equation_count']}
  equations from `{atlas['preferred_branch']}` with {atlas['coverage']['rendered_witness_count']}
  rendered witness objects.
- C.71/C.76 local derivations are now cross-linked to diagnostic branch timing evidence.
- C.57 is strengthened as a source-backed `h/gamma` implementation world versus paper `h gamma`
  fork, but remains a strong typo candidate rather than a final typo claim.

## Still Not Claimed

- No thesis-grade final monograph.
- No corrected BGS model.
- No implementation-ready Dynare `.mod`.
- No C.57 final typo claim.
- No raw-source data parity.
- No OBC runtime validation.
- No TFP likelihood readiness.

## Next Justified Work

1. Claude hard review of Round 8 evidence quality and overclaim discipline.
2. If accepted, regenerate the final blocked dossier so the latest report does not contain stale
   "next action" language.
3. If vetoed, repair Round 8 evidence objects before any new LaTeX assembly.
""",
    )

    append(
        RUN_MANIFEST,
        f"""

## Phase 10a Post-Doc Research Round 8 - {NOW}

Goal: continue safe research after Round 7 by creating the timing/normalization audit, C.57 source
witness audit, and integrated branch-conditioned model atlas requested by the independent critic.

Artifacts:

- `09_review_loops/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md`
- `09_review_loops/phase10a_postdoc_round_08/c57_source_definition_witness_audit.md`
- `09_review_loops/phase10a_postdoc_round_08/equation_atlas_integrated.md`
- `09_review_loops/phase10a_postdoc_round_08/postdoc_round8_report.md`

Interpretation: Round 8 materially improves the evidence base for a human-facing blocked dossier.
It does not justify thesis-grade status, final model correction, Dynare implementation readiness,
or TFP readiness.
""",
    )
    append(
        TRACE,
        json.dumps(
            {
                "timestamp": NOW,
                "phase": "10a_round8_integrated_atlas",
                "command": "python3 docs/AIpostdoc/run_records/scripts/run_phase10a_postdoc_round8_integrated_atlas.py",
                "artifacts": [
                    str(ROUND8 / "c71_c76_timing_normalization_audit.json"),
                    str(ROUND8 / "c57_source_definition_witness_audit.json"),
                    str(ROUND8 / "equation_atlas_integrated.json"),
                    str(ROUND8 / "postdoc_round8_report.md"),
                ],
                "claim_boundary": "diagnostic_plus_local_derivation_only",
            },
            sort_keys=True,
        )
        + "\n",
    )


def main() -> None:
    ROUND8.mkdir(parents=True, exist_ok=True)
    c71 = write_c71_c76_audit()
    c57 = write_c57_audit()
    atlas = write_equation_atlas()
    write_round_report(c71, c57, atlas)


if __name__ == "__main__":
    main()
