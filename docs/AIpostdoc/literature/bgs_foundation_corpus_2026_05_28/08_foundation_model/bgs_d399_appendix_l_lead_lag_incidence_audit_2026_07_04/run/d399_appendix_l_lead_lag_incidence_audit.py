#!/usr/bin/env python3
"""D399 Appendix L lead-lag incidence audit.

Read-only diagnostic over package-local YAML candidates. It does not modify
models or run likelihood/posterior commands.
"""

from __future__ import annotations

import csv
import difflib
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
D398 = CORPUS / "08_foundation_model/bgs_d398_appendix_l_single_root_closure_2026_07_04"
PKG = CORPUS / "08_foundation_model/bgs_d399_appendix_l_lead_lag_incidence_audit_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

VARIANTS = {
    "static_one_root_short": D398 / "local_inputs/d398_v0_d397_v1_replay.yaml",
    "dynamic_one_root_opposite": D398 / "local_inputs/d398_v1_dynamic_borrower_budget.yaml",
    "bbp_lag_one_root_short": D398 / "local_inputs/d398_v2_bbp_lag_market_clearing.yaml",
    "dynamic_bbp_lag_one_root_opposite": D398 / "local_inputs/d398_v3_dynamic_budget_bbp_lag.yaml",
    "bm_timing_one_root_short": D398 / "local_inputs/d398_v4_bm_timing_in_bank_laws.yaml",
    "dynamic_bm_timing_one_root_opposite": D398 / "local_inputs/d398_v5_dynamic_budget_bm_timing.yaml",
}

APPENDIX_VARS = ["cm", "lm", "bm", "bbp", "qp", "rp", "nu_p", "excess_return_p"]

EQUATION_TABLE = RUN / "d399_appendix_l_equation_inventory.tsv"
INCIDENCE_TABLE = RUN / "d399_variable_lead_lag_incidence.tsv"
DIFF_TABLE = RUN / "d399_static_dynamic_changed_rows.tsv"
BK_SUMMARY = RUN / "d399_bk_gap_summary.tsv"
RESULT_JSON = RUN / "d399_appendix_l_lead_lag_incidence_audit_result.json"
PHASE_RESULT = PKG / "d399_phase_result.md"
READOUT = PKG / "senior_pi_readout_d399.md"
NODE_CARD = NODE_CARDS / "d399_node_001_lead_lag_incidence_audit.md"


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def copy_inputs() -> dict[str, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    copied: dict[str, Path] = {}
    for name, path in VARIANTS.items():
        dest = LOCAL / f"d399_{name}.yaml"
        shutil.copy2(path, dest)
        copied[name] = dest
    return copied


def model_equations(text: str) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    in_model = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped == "model:":
            in_model = True
            continue
        if in_model and stripped == "constraint:":
            break
        if in_model and stripped.startswith("~"):
            rows.append((lineno, stripped))
    return rows


def var_counts(eq: str, var: str) -> tuple[int, int, int]:
    lag = len(re.findall(rf"\b{re.escape(var)}\s*\(\s*-1\s*\)", eq))
    lead = len(re.findall(rf"\b{re.escape(var)}\s*\(\s*(?:\+1|1)\s*\)", eq))
    all_occ = len(re.findall(rf"\b{re.escape(var)}\b", eq))
    current = max(all_occ - lag - lead, 0)
    return current, lag, lead


def mentions_appendix_var(eq: str) -> bool:
    return any(sum(var_counts(eq, var)) > 0 for var in APPENDIX_VARS)


def load_bk_summary() -> dict[str, dict[str, str]]:
    path = D398 / "run/d398_parse_setup_table.tsv"
    rows: dict[str, dict[str, str]] = {}
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            rows[row["candidate"]] = row
    mapping = {
        "static_one_root_short": "d398_v0_d397_v1_replay",
        "dynamic_one_root_opposite": "d398_v1_dynamic_borrower_budget",
        "bbp_lag_one_root_short": "d398_v2_bbp_lag_market_clearing",
        "dynamic_bbp_lag_one_root_opposite": "d398_v3_dynamic_budget_bbp_lag",
        "bm_timing_one_root_short": "d398_v4_bm_timing_in_bank_laws",
        "dynamic_bm_timing_one_root_opposite": "d398_v5_dynamic_budget_bm_timing",
    }
    out: dict[str, dict[str, str]] = {}
    for alias, candidate in mapping.items():
        row = rows.get(candidate, {})
        out[alias] = {
            "candidate": candidate,
            "state_count": row.get("state_count", ""),
            "stable_root_count": row.get("stable_root_count", ""),
            "bk_gap_stable_minus_states": row.get("bk_gap_stable_minus_states", ""),
            "setup_status": row.get("setup_status", ""),
            "error": row.get("error", ""),
        }
    return out


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    copied = copy_inputs()

    equation_rows: list[dict[str, object]] = []
    incidence_rows: list[dict[str, object]] = []
    equation_by_variant: dict[str, list[str]] = {}

    for variant, path in copied.items():
        text = path.read_text(encoding="utf-8")
        equations = model_equations(text)
        appendix_equations = [(lineno, eq) for lineno, eq in equations if mentions_appendix_var(eq)]
        equation_by_variant[variant] = [eq for _, eq in appendix_equations]
        for idx, (lineno, eq) in enumerate(appendix_equations, start=1):
            eq_id = f"{variant}_eq{idx:02d}"
            equation_rows.append({
                "variant": variant,
                "eq_id": eq_id,
                "line": lineno,
                "equation": eq,
            })
            for var in APPENDIX_VARS:
                current, lag, lead = var_counts(eq, var)
                if current or lag or lead:
                    incidence_rows.append({
                        "variant": variant,
                        "eq_id": eq_id,
                        "variable": var,
                        "current_count": current,
                        "lag_count": lag,
                        "lead_count": lead,
                        "total_count": current + lag + lead,
                    })

    write_tsv(EQUATION_TABLE, equation_rows, ["variant", "eq_id", "line", "equation"])
    write_tsv(INCIDENCE_TABLE, incidence_rows, ["variant", "eq_id", "variable", "current_count", "lag_count", "lead_count", "total_count"])

    static_lines = equation_by_variant["static_one_root_short"]
    dynamic_lines = equation_by_variant["dynamic_one_root_opposite"]
    diff_rows = []
    for line in difflib.unified_diff(static_lines, dynamic_lines, fromfile="static_one_root_short", tofile="dynamic_one_root_opposite", lineterm=""):
        if line.startswith("@@"):
            kind = "hunk"
        elif line.startswith("+") and not line.startswith("+++"):
            kind = "dynamic_added"
        elif line.startswith("-") and not line.startswith("---"):
            kind = "static_removed"
        else:
            kind = "context"
        diff_rows.append({"kind": kind, "line": line})
    write_tsv(DIFF_TABLE, diff_rows, ["kind", "line"])

    bk = load_bk_summary()
    bk_rows = [
        {
            "variant": alias,
            **row,
        }
        for alias, row in bk.items()
    ]
    write_tsv(BK_SUMMARY, bk_rows, ["variant", "candidate", "setup_status", "state_count", "stable_root_count", "bk_gap_stable_minus_states", "error"])

    static_inc = [row for row in incidence_rows if row["variant"] == "static_one_root_short"]
    dynamic_inc = [row for row in incidence_rows if row["variant"] == "dynamic_one_root_opposite"]
    static_lag_vars = sorted({row["variable"] for row in static_inc if int(row["lag_count"]) > 0})
    dynamic_lag_vars = sorted({row["variable"] for row in dynamic_inc if int(row["lag_count"]) > 0})
    static_lead_vars = sorted({row["variable"] for row in static_inc if int(row["lead_count"]) > 0})
    dynamic_lead_vars = sorted({row["variable"] for row in dynamic_inc if int(row["lead_count"]) > 0})
    newly_lagged = sorted(set(dynamic_lag_vars) - set(static_lag_vars))
    newly_led = sorted(set(dynamic_lead_vars) - set(static_lead_vars))

    if "bm" in newly_lagged and not newly_led:
        verdict = "D399_BM_LAG_INTRODUCTION_FLIPS_BK_SIGN"
        next_frontier = "D400 test source-led hybrid closure preserving bm lag while adding one forward/private-loan jump companion"
    else:
        verdict = "D399_INCIDENCE_AUDIT_COMPLETED_NO_SINGLE_DRIVER"
        next_frontier = "D400 inspect pydsge internal state classification or seek source/code evidence"

    result = {
        "verdict": verdict,
        "static_lag_vars": static_lag_vars,
        "dynamic_lag_vars": dynamic_lag_vars,
        "newly_lagged_vars": newly_lagged,
        "static_lead_vars": static_lead_vars,
        "dynamic_lead_vars": dynamic_lead_vars,
        "newly_lead_vars": newly_led,
        "next_frontier": next_frontier,
        "nonclaims": [
            "no exact Appendix L replication",
            "no likelihood validity claim",
            "no posterior or MCMC claim",
            "no Table L or Figure L.21 replication",
            "no paper-error claim",
            "no final BGS completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D399 Appendix L Lead-Lag Incidence Audit Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D399 compared the D398 static one-root-short candidate with the dynamic
one-root-opposite candidate and related timing variants. The Appendix L
equation inventory is in `run/d399_appendix_l_equation_inventory.tsv`, the
variable lead-lag incidence table is in
`run/d399_variable_lead_lag_incidence.tsv`, the static/dynamic diff is in
`run/d399_static_dynamic_changed_rows.tsv`, and the BK summary is in
`run/d399_bk_gap_summary.tsv`.

Static lagged Appendix L variables: {", ".join(static_lag_vars) if static_lag_vars else "none"}.

Dynamic lagged Appendix L variables: {", ".join(dynamic_lag_vars) if dynamic_lag_vars else "none"}.

Newly lagged variables in dynamic candidate: {", ".join(newly_lagged) if newly_lagged else "none"}.

Static forward Appendix L variables: {", ".join(static_lead_vars) if static_lead_vars else "none"}.

Dynamic forward Appendix L variables: {", ".join(dynamic_lead_vars) if dynamic_lead_vars else "none"}.

Newly forward variables in dynamic candidate: {", ".join(newly_led) if newly_led else "none"}.

Next frontier: {next_frontier}.

Nonclaims: D399 is an incidence audit only. It does not establish exact Appendix
L code, likelihood validity, posterior convergence, Table L/Figure L.21
replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D399 Appendix L

Verdict: `{verdict}`.

The static/dynamic bracketing difference is now localized to the lead-lag
incidence tables, with newly lagged variables: {", ".join(newly_lagged) if newly_lagged else "none"}.

The next scientifically legitimate step is: {next_frontier}.

This is a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D399 Node 001: Appendix L Lead-Lag Incidence Audit

Hypothesis: D398's sign flip comes from a specific Appendix L lead-lag
classification change rather than from parameter values.

Result: `{verdict}`.

Evidence:

- `run/d399_appendix_l_equation_inventory.tsv`
- `run/d399_variable_lead_lag_incidence.tsv`
- `run/d399_static_dynamic_changed_rows.tsv`
- `run/d399_bk_gap_summary.tsv`

Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
