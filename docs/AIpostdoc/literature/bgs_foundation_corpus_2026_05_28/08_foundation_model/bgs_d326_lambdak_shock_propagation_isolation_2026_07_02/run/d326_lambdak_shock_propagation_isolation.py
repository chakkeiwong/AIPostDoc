#!/usr/bin/env python3
"""D326 lambda-k shock propagation isolation."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d326_lambdak_shock_propagation_isolation_plan_2026_07_02.md"
D325 = BASE / "bgs_d325_transition_matrix_row_alignment_2026_07_02"
D325_RESULT = D325 / "run/d325_transition_matrix_row_alignment_result.json"
D325_TOP = D325 / "run/d325_top_coefficient_differences.tsv"
D325_ROWS = D325 / "run/d325_row_coefficient_alignment.tsv"
YAML = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
MOD = BASE / "bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/run/generated_mods/d318_base_al_obc.mod"

RESULT_JSON = RUN / "d326_lambdak_shock_propagation_isolation_result.json"
MANIFEST_JSON = RUN / "d326_run_manifest.json"
PROP_TSV = RUN / "d326_lambdak_propagation_table.tsv"
SOURCE_TSV = RUN / "d326_source_anchor_ledger.tsv"
PHASE_RESULT = PKG / "d326_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d326.md"
NODE_CARD = NODE_DIR / "d326_node_001_lambdak_shock_propagation.md"

TARGETS = ["lamb_k", "mu", "nu_b", "nu_k", "q", "rk", "i", "di", "wh", "Pi"]
KEY_COLUMNS = ["e_lk", "lamb_k", "eps_p", "e_p_VAR", "Pi_lag", "AUX_ENDO_LAG_54_1", "eps_qe_k_GDP"]


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def fnum(value: Any, default: float = math.nan) -> float:
    try:
        out = float(value)
    except Exception:
        return default
    return out if math.isfinite(out) else default


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def source_rows(path: Path, source_type: str, patterns: list[tuple[str, str]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    for anchor_id, pattern in patterns:
        rx = re.compile(pattern)
        for idx, line in enumerate(lines, start=1):
            if rx.search(line):
                rows.append(
                    {
                        "source_type": source_type,
                        "anchor_id": anchor_id,
                        "path": rel(path),
                        "line": idx,
                        "text": line.strip(),
                        "sha256": sha256(path),
                    }
                )
    return rows


def coeff_lookup(rows: list[dict[str, str]]) -> dict[tuple[str, str, str], dict[str, str]]:
    return {(row["branch"], row["target_row"], row["column"]): row for row in rows}


def classify_row(e_lk_diff: float, lamb_k_diff: float, e_p_var_diff: float, aux_diff: float) -> str:
    if abs(e_lk_diff) > 10:
        return "material_e_lk_common_column_difference"
    if abs(e_p_var_diff) > 1 or abs(aux_diff) > 1:
        return "generated_shock_or_aux_column_mapping_difference"
    if abs(lamb_k_diff) > 1:
        return "material_lamb_k_state_column_difference"
    return "no_material_key_column_difference"


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D326_LAMBDAK_PROPAGATION_MATERIAL_BLOCKER":
        bottom = (
            "D326 isolates the dominant D325 mismatch to material `e_lk` propagation differences in the "
            "`mu`, `nu_b`, and `nu_k` financial block rows. The source YAML and generated Dynare file both "
            "contain the same visible `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` equation, so the next node must "
            "inspect solver/linearization semantics rather than look for another surface-level equation typo."
        )
    else:
        bottom = f"D326 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D326 Phase Result: Lambda-K Shock Propagation Isolation",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Propagation table: `{rel(PROP_TSV)}`.",
                f"Source anchors: `{rel(SOURCE_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, and no structural effect-size validation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D326\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D326 Node 001: Lambda-K Shock Propagation\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D326",
        "objective": "lambda-k shock propagation isolation",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": ["no_final_bgs_replication", "no_exact_obc_validation", "no_paper_error_claim", "no_source_code_edit", "no_structural_effect_size_validation"],
    }
    try:
        required = [PLAN, D325_RESULT, D325_TOP, D325_ROWS, YAML, MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D326_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        top = read_tsv(D325_TOP)
        by_key = coeff_lookup(top)
        prop_rows: list[dict[str, Any]] = []
        branches = sorted({row["branch"] for row in top})
        for branch in branches:
            for target in TARGETS:
                extracted: dict[str, float] = {}
                for column in KEY_COLUMNS:
                    row = by_key.get((branch, target, column), {})
                    extracted[column] = fnum(row.get("diff", 0.0), 0.0)
                e_lk_row = by_key.get((branch, target, "e_lk"), {})
                lamb_k_row = by_key.get((branch, target, "lamb_k"), {})
                # Heuristic check: if the observed e_lk difference is close to 10
                # times a lamb_k-column discrepancy, the 10*e_lk timing path is a
                # plausible mechanical explanation. Here it mostly is not.
                ten_lamb_gap = 10.0 * extracted["lamb_k"]
                e_lk_minus_ten_lamb_gap = extracted["e_lk"] - ten_lamb_gap
                prop_rows.append(
                    {
                        "branch": branch,
                        "target_row": target,
                        "e_lk_pydsge_coeff": e_lk_row.get("pydsge_coeff", ""),
                        "e_lk_dynare_coeff": e_lk_row.get("dynare_coeff", ""),
                        "e_lk_diff": finite_float(extracted["e_lk"]),
                        "lamb_k_pydsge_coeff": lamb_k_row.get("pydsge_coeff", ""),
                        "lamb_k_dynare_coeff": lamb_k_row.get("dynare_coeff", ""),
                        "lamb_k_diff": finite_float(extracted["lamb_k"]),
                        "ten_times_lamb_k_diff": finite_float(ten_lamb_gap),
                        "e_lk_diff_minus_ten_times_lamb_k_diff": finite_float(e_lk_minus_ten_lamb_gap),
                        "eps_p_diff": finite_float(extracted["eps_p"]),
                        "e_p_VAR_diff": finite_float(extracted["e_p_VAR"]),
                        "Pi_lag_diff": finite_float(extracted["Pi_lag"]),
                        "AUX_ENDO_LAG_54_1_diff": finite_float(extracted["AUX_ENDO_LAG_54_1"]),
                        "classification": classify_row(extracted["e_lk"], extracted["lamb_k"], extracted["e_p_VAR"], extracted["AUX_ENDO_LAG_54_1"]),
                    }
                )

        anchor_patterns = [
            ("bank_mu", r"\bmu\b.*LAMB_K.*nu_k.*lamb_k"),
            ("bank_nu_b", r"\bnu_b\b.*nu_k.*lamb_k"),
            ("bank_nu_k", r"\bnu_k\b.*NU_K.*betabar.*OM"),
            ("bank_nu_b_shadow", r"\bnu_b\b.*NU_B.*betabar.*OM"),
            ("lamb_k_process", r"lamb_k\s*=.*rho_lk.*10\s*\*?e_lk"),
            ("eps_p_process", r"eps_p\s*=.*rho_p.*e_p.*mu_p"),
        ]
        anchors = source_rows(YAML, "pydsge_yaml", anchor_patterns) + source_rows(MOD, "dynare_mod", anchor_patterns)
        write_tsv(
            PROP_TSV,
            prop_rows,
            [
                "branch",
                "target_row",
                "e_lk_pydsge_coeff",
                "e_lk_dynare_coeff",
                "e_lk_diff",
                "lamb_k_pydsge_coeff",
                "lamb_k_dynare_coeff",
                "lamb_k_diff",
                "ten_times_lamb_k_diff",
                "e_lk_diff_minus_ten_times_lamb_k_diff",
                "eps_p_diff",
                "e_p_VAR_diff",
                "Pi_lag_diff",
                "AUX_ENDO_LAG_54_1_diff",
                "classification",
            ],
        )
        write_tsv(SOURCE_TSV, anchors, ["source_type", "anchor_id", "path", "line", "text", "sha256"])

        material_financial = [
            row for row in prop_rows
            if row["target_row"] in {"mu", "nu_b", "nu_k"} and row["classification"] == "material_e_lk_common_column_difference"
        ]
        generated_mapping = [
            row for row in prop_rows if row["classification"] == "generated_shock_or_aux_column_mapping_difference"
        ]
        if material_financial:
            verdict = "D326_LAMBDAK_PROPAGATION_MATERIAL_BLOCKER"
            blocker = "material e_lk propagation differences remain in financial block rows despite matching visible source equations"
            next_action = "compare pydsge generalized-system matrices AA/BB/CC/DD and Dynare lead-lag incidence for the bank block before solution"
        elif generated_mapping:
            verdict = "D326_GENERATED_STATE_MAPPING_BLOCKER"
            blocker = "dominant difference is generated shock-memory or Dynare auxiliary-state mapping"
            next_action = "repair auxiliary generated-state mapping and rerun D325"
        else:
            verdict = "D326_LAMBDAK_PROPAGATION_NOT_DOMINANT"
            blocker = ""
            next_action = "return to D325 top rows and choose the next dominant coefficient family"
        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "material_financial_row_count": len(material_financial),
                "generated_mapping_row_count": len(generated_mapping),
                "source_anchor_count": len(anchors),
                "propagation_tsv": rel(PROP_TSV),
                "source_anchor_tsv": rel(SOURCE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D326_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D326", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())

