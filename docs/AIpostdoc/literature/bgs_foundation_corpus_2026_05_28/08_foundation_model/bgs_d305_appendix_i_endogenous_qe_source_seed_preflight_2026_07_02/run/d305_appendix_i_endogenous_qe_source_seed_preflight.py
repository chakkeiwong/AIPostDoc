#!/usr/bin/env python3
"""D305 Appendix I endogenous-QE source-seed preflight.

This bounded diagnostic constructs a package-local Appendix I seed from the
captured public BGS YAML by adding only the two Appendix I feedback-parameter
priors. It tests pydsge parse/setup/data-window/finite-probability mechanics.

It does not run MCMC, optimize a posterior mode, reproduce Appendix I tables or
figures, or claim same-object Appendix I replication.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
CODE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_plan_2026_07_02.md"
D139A_SCRIPT = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate.py"
D279_YAML = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01/local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D304_RESULT = BASE / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_same_object_constructibility_result.json"
SOURCE_YAML = CODE / "bgs_rnk_exo.yaml"
SOURCE_DATA = CODE / "BGS_est_data.csv"
APPENDIX_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt"

SOURCE_SEED_YAML = LOCAL / "bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml"
SOURCE_SEED_DATA = LOCAL / "BGS_est_data_d305_source_copy.csv"
REPAIRED_SEED_YAML = LOCAL / "bgs_rnk_exo_appendix_i_endogenous_qe_d305_repaired_surface_seed.yaml"
REPAIRED_SEED_DATA = LOCAL / "BGS_est_data_d305_repaired_copy.csv"

RESULT_JSON = RUN / "d305_appendix_i_endogenous_qe_source_seed_result.json"
ROUTE_MATRIX = RUN / "d305_appendix_i_source_seed_route_matrix.tsv"
VECTOR_TSV = RUN / "d305_appendix_i_source_seed_test_vector.tsv"
COMPONENT_TSV = RUN / "d305_appendix_i_source_seed_components.tsv"
MANIFEST_TSV = RUN / "d305_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d305_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d305.md"
NODE_CARD = NODE_DIR / "d305_node_001_appendix_i_source_seed.md"

PHI_PRIORS = {
    "phi_qeb": ("beta", 0.900, 0.050, "Appendix I Table I.2/Table I.3 prior for government-bond QE feedback"),
    "phi_qek": ("beta", 0.900, 0.050, "Appendix I Table I.2/Table I.3 prior for capital/MBS QE feedback"),
}
EXPECTED_OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]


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


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_bgs_data(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path, sep=None, engine="python")
    raw_date = raw["date"].astype(str).str.strip()
    parsed = pd.to_datetime(raw_date, errors="coerce", dayfirst=True)
    quarter_mask = raw_date.str.fullmatch(r"\d{4}Q[1-4]", na=False)
    if quarter_mask.any():
        parsed.loc[quarter_mask] = pd.PeriodIndex(raw_date.loc[quarter_mask], freq="Q").to_timestamp(how="start")
    if parsed.isna().any():
        fallback = pd.to_datetime(raw_date, errors="coerce", dayfirst=False)
        parsed = parsed.fillna(fallback)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    if parsed.isna().any():
        raise RuntimeError(f"unparsed data dates in {path}: {raw_date[parsed.isna()].head(5).tolist()}")
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def quarter_label(ts: pd.Timestamp) -> str:
    return f"{ts.year}Q{((ts.month - 1) // 3) + 1}"


def data_window_summary(path: Path) -> dict[str, Any]:
    data = read_bgs_data(path)
    q = data.index.to_period("Q")
    return {
        "rows": int(data.shape[0]),
        "min_quarter": str(q.min()),
        "max_quarter": str(q.max()),
        "current_public_script_start": "1998Q1",
        "older_author_script_start": "1973Q1",
        "rows_1998Q1_2019Q4": int(((q >= pd.Period("1998Q1")) & (q <= pd.Period("2019Q4"))).sum()),
        "rows_1973Q2_2019Q4": int(((q >= pd.Period("1973Q2")) & (q <= pd.Period("2019Q4"))).sum()),
    }


def prior_block(text: str) -> str:
    if "estimation:" not in text:
        return ""
    return text.split("estimation:", 1)[1]


def has_prior(text: str, name: str) -> bool:
    return re.search(rf"^\s*{re.escape(name)}\s*:", prior_block(text), re.M) is not None


def patch_phi_priors(text: str, label: str) -> tuple[str, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    patched = text
    existing = [name for name in PHI_PRIORS if has_prior(patched, name)]
    if existing:
        for name in existing:
            rows.append(
                {
                    "seed": label,
                    "parameter": name,
                    "action": "already_present",
                    "source": PHI_PRIORS[name][3],
                    "status": "present_before_d305_patch",
                }
            )
        missing = [name for name in PHI_PRIORS if name not in existing]
    else:
        missing = list(PHI_PRIORS)

    if missing:
        anchor = re.search(r"^(\s*phi_sprd\s*:\s*\[[^\n]+\]\s*)$", patched, re.M)
        if anchor is None:
            raise RuntimeError(f"{label}: cannot find phi_sprd prior anchor")
        additions = []
        for name in missing:
            dist, mean, std, source = PHI_PRIORS[name]
            additions.append(f"    {name} : [{dist},{mean:.3f},{std:.3f}] # D305 {source}")
            rows.append(
                {
                    "seed": label,
                    "parameter": name,
                    "action": "added_package_local_prior",
                    "source": source,
                    "status": "patched",
                }
            )
        patched = patched[: anchor.end()] + "\n" + "\n".join(additions) + patched[anchor.end() :]
    return patched, rows


def parse_prior_means(text: str) -> dict[str, float]:
    means: dict[str, float] = {}
    for match in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", prior_block(text), re.M):
        name = match.group(1)
        tokens = [token.strip() for token in match.group(2).split(",")]
        if len(tokens) >= 2:
            try:
                means[name] = float(tokens[1])
            except ValueError:
                continue
    return means


def prepare_seed_inputs(source_yaml: Path, yaml_out: Path, data_out: Path, label: str) -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE_DATA, data_out)
    source_text = source_yaml.read_text(encoding="utf-8")
    patched_text, patch_rows = patch_phi_priors(source_text, label)
    yaml_out.write_text(patched_text, encoding="utf-8")
    return {
        "label": label,
        "source_yaml": rel(source_yaml),
        "source_yaml_sha256": sha256(source_yaml),
        "local_yaml": rel(yaml_out),
        "local_yaml_sha256": sha256(yaml_out),
        "local_data": rel(data_out),
        "local_data_sha256": sha256(data_out),
        "patch_rows": patch_rows,
        "phi_qeb_prior": has_prior(patched_text, "phi_qeb"),
        "phi_qek_prior": has_prior(patched_text, "phi_qek"),
        "phi_qeb_calibration_zero": "phi_qeb : 0." in source_text or "phi_qeb: 0." in source_text,
        "phi_qek_calibration_zero": "phi_qek : 0." in source_text or "phi_qek: 0." in source_text,
    }


def setup_pydsge(yaml_path: Path, data_path: Path, label: str):
    d139a = load_module(D139A_SCRIPT, f"d305_d139a_{label}")
    d139a.LOCAL_YAML = yaml_path
    d139a.LOCAL_DATA = data_path
    d139a.RUN = RUN
    d139a.LOCAL = LOCAL
    d139a.LOGS = LOGS
    return d139a.setup_pydsge_model()


def build_test_vector(yaml_path: Path, prior_names: list[str], label: str) -> tuple[np.ndarray, list[dict[str, Any]], list[str]]:
    text = yaml_path.read_text(encoding="utf-8")
    means = parse_prior_means(text)
    missing: list[str] = []
    values: list[float] = []
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(prior_names):
        if name in means:
            value = means[name]
            status = "prior_mean_from_local_yaml"
        else:
            value = math.nan
            status = "missing_prior_mean"
            missing.append(name)
        values.append(value)
        rows.append(
            {
                "seed": label,
                "prior_index": idx,
                "parameter": name,
                "test_value": value,
                "source": "Appendix I prior mean" if name in PHI_PRIORS else "local YAML prior mean",
                "status": status,
            }
        )
    return np.asarray(values, dtype=float), rows, missing


def evaluate_components(mod: Any, vector: np.ndarray, label: str) -> dict[str, Any]:
    out: dict[str, Any] = {
        "seed": label,
        "lprior": math.nan,
        "llike": math.nan,
        "lprob": math.nan,
        "components_all_finite": False,
        "error": "",
    }
    try:
        out["lprior"] = float(mod.lprior(vector))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprior {type(exc).__name__}: {exc}; "
    try:
        out["llike"] = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"llike {type(exc).__name__}: {exc}; "
    try:
        out["lprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprob {type(exc).__name__}: {exc}; "
    out["components_all_finite"] = bool(np.isfinite([out["lprior"], out["llike"], out["lprob"]]).all())
    return out


def inspect_appendix_i_text() -> dict[str, Any]:
    text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace") if APPENDIX_TEXT.exists() else ""
    return {
        "appendix_text_exists": APPENDIX_TEXT.exists(),
        "appendix_text_sha256": sha256(APPENDIX_TEXT) if APPENDIX_TEXT.exists() else "",
        "has_equation_i1": "(I.1)" in text,
        "has_equation_i2": "(I.2)" in text,
        "has_table_i2": "Table I.2" in text,
        "has_table_i3": "Table I.3" in text,
        "has_figure_i9": "Figure I.9" in text,
        "has_figure_i10": "Figure I.10" in text,
        "has_phi_prior_rows": "phi" in text.lower() or "ϕ" in text,
    }


def run_seed(yaml_path: Path, data_path: Path, label: str) -> dict[str, Any]:
    result: dict[str, Any] = {
        "seed": label,
        "yaml": rel(yaml_path),
        "data": rel(data_path),
        "setup_status": "not_run",
        "finite_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        mod, loaded, prior_names, _d91 = setup_pydsge(yaml_path, data_path, label)
        result["setup_status"] = "OK"
        result["ndim"] = int(getattr(mod, "ndim", -1))
        result["n_priors"] = len(prior_names)
        result["prior_names"] = prior_names
        result["n_observables"] = len(getattr(mod, "observables", []))
        result["observables"] = list(getattr(mod, "observables", []))
        result["observable_gate_pass"] = result["observables"] == EXPECTED_OBSERVABLES
        result["loaded_rows"] = int(loaded.shape[0]) if hasattr(loaded, "shape") else 0
        if hasattr(loaded, "index") and len(loaded.index) > 0:
            result["loaded_start_quarter"] = quarter_label(pd.Timestamp(loaded.index.min()))
            result["loaded_end_quarter"] = quarter_label(pd.Timestamp(loaded.index.max()))
        vector, vector_rows, missing = build_test_vector(yaml_path, prior_names, label)
        result["missing_test_vector_priors"] = missing
        result["test_vector_complete"] = not missing and bool(np.isfinite(vector).all())
        write_tsv(
            VECTOR_TSV if label == "source_seed" else RUN / "d305_appendix_i_repaired_surface_seed_test_vector.tsv",
            vector_rows,
            ["seed", "prior_index", "parameter", "test_value", "source", "status"],
        )
        if result["test_vector_complete"]:
            comp = evaluate_components(mod, vector, label)
            result.update(comp)
            result["finite_status"] = "OK" if comp["components_all_finite"] else "NONFINITE"
        else:
            result["finite_status"] = "BLOCKED_MISSING_TEST_VECTOR_PRIORS"
    except Exception as exc:  # noqa: BLE001
        result["setup_status"] = "ERROR"
        result["finite_status"] = "not_run"
        result["error"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-50:]
    return result


def route_rows(source_result: dict[str, Any], repaired_result: dict[str, Any] | None, prep: dict[str, Any], appendix: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [
        {
            "gate": "official_appendix_i_source_anchor",
            "status": "pass" if appendix["has_equation_i1"] and appendix["has_equation_i2"] and appendix["has_table_i2"] and appendix["has_table_i3"] else "blocked",
            "evidence": "official appendix text contains equations I.1-I.2 and Tables I.2-I.3",
            "nonclaim": "text anchors do not provide posterior/output objects",
            "next_action": "use source anchors only to justify local seed construction",
        },
        {
            "gate": "package_local_phi_priors",
            "status": "pass" if prep["phi_qeb_prior"] and prep["phi_qek_prior"] else "blocked",
            "evidence": f"local YAML {prep['local_yaml']} has phi_qeb/phi_qek beta priors at mean 0.900 std 0.050",
            "nonclaim": "does not reproduce Appendix I posterior",
            "next_action": "parse/setup source seed",
        },
        {
            "gate": "source_seed_parse_setup",
            "status": source_result.get("setup_status", "unknown"),
            "evidence": source_result.get("error") or f"ndim={source_result.get('ndim')} priors={source_result.get('n_priors')} rows={source_result.get('loaded_rows')}",
            "nonclaim": "setup pass is not posterior, mode, table, or figure replication",
            "next_action": "evaluate finite prior/likelihood/probability at declared prior-mean vector",
        },
        {
            "gate": "source_seed_finite_probability",
            "status": source_result.get("finite_status", "unknown"),
            "evidence": f"lprior={source_result.get('lprior')} llike={source_result.get('llike')} lprob={source_result.get('lprob')} error={source_result.get('error', '')}",
            "nonclaim": "finite probability at one vector is a route seed only",
            "next_action": "if pass, plan bounded Appendix I mode/posterior frontier separately",
        },
    ]
    if repaired_result is not None:
        rows.append(
            {
                "gate": "repaired_surface_seed_diagnostic",
                "status": repaired_result.get("finite_status", "unknown") if repaired_result.get("setup_status") == "OK" else repaired_result.get("setup_status", "unknown"),
                "evidence": repaired_result.get("error") or f"ndim={repaired_result.get('ndim')} priors={repaired_result.get('n_priors')} lprob={repaired_result.get('lprob')}",
                "nonclaim": "repaired surface is not same-object Appendix I replication",
                "next_action": "use only to separate source-object failure from current runtime mechanics",
            }
        )
    return rows


def write_markdown(verdict: str, source_result: dict[str, Any], repaired_result: dict[str, Any] | None, route: list[dict[str, Any]], prep: dict[str, Any], data_summary: dict[str, Any]) -> None:
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['nonclaim']} | {row['next_action']} |"
        for row in route
    )
    repaired_note = "No repaired-surface fallback was run because the raw source seed reached the declared preflight frontier."
    if repaired_result is not None:
        repaired_note = (
            f"A repaired-surface seed was also tested and labeled separately. "
            f"Its setup status is `{repaired_result.get('setup_status')}` and finite status is `{repaired_result.get('finite_status')}`."
        )

    PHASE_RESULT.write_text(
        f"""# D305 Phase Result: Appendix I Endogenous-QE Source Seed

Date: 2026-07-02

Verdict: `{verdict}`

D305 constructs a package-local Appendix I seed by starting from the captured
public YAML and adding only the two Appendix I feedback-parameter priors:
`phi_qeb` and `phi_qek`, both beta with mean `0.900` and standard deviation
`0.050`, as reported in Appendix I's parameter tables. The source YAML already
contains the endogenous-QE rule equations, but calibrates both feedback
parameters at zero and omits their priors.

The source-seed setup status is `{source_result.get('setup_status')}`. Its
finite-probability status is `{source_result.get('finite_status')}` with
`lprior={source_result.get('lprior')}`, `llike={source_result.get('llike')}`,
and `lprob={source_result.get('lprob')}` at the declared prior-mean test
vector. The loaded pydsge window contains `{source_result.get('loaded_rows')}`
rows. The captured raw data cover `{data_summary.get('min_quarter')}` to
`{data_summary.get('max_quarter')}`; current public pydsge estimation starts at
`{data_summary.get('current_public_script_start')}`, while an older captured
author script records a broader 1973--2019 loading route.

{repaired_note}

This is not an Appendix I posterior result. It does not reproduce Tables
I.2--I.3 or Figures I.9--I.10. It only determines whether the Appendix I route
has a legitimate package-local pydsge seed.

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D305 Appendix I Seed

D305 verdict: `{verdict}`.

Appendix I is no longer just a paper-level constructibility idea if the source
seed passed: there is a package-local endogenous-QE pydsge seed with the two
source-backed feedback priors added. That still does not give the missing
Appendix I posterior, table, or figure objects.

The committee status remains conservative: Appendix I can move to a bounded
mode/posterior frontier only under a new plan, while Appendix I same-object
published-output replication remains blocked until same-variant posterior and
output objects exist or are defensibly regenerated.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D305 Node 001: Appendix I Endogenous-QE Source Seed

- Node type: source-backed constructibility/runtime seed.
- Source delta: add Appendix I `phi_qeb` and `phi_qek` priors to the captured
  public YAML that already contains the endogenous-QE equations.
- Local YAML: `{prep['local_yaml']}`.
- Verdict: `{verdict}`.
- Nonclaim: no Appendix I posterior, table, figure, structural effect-size, or
  paper-error claim.
- Next node if continued: bounded Appendix I mode/posterior preflight, with
  no MCMC unless explicitly planned and gated.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D305",
        "objective": "Appendix I endogenous-QE source-seed parse/setup/finite-probability preflight",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_appendix_i_posterior",
            "no_appendix_i_table_replication",
            "no_appendix_i_figure_replication",
            "no_same_object_appendix_i_published_output_route",
            "no_structural_qe_effect_size_validation",
            "no_paper_error_claim",
            "no_mcmc_or_unbounded_optimization",
        ],
    }

    missing = [path for path in [PLAN, D139A_SCRIPT, SOURCE_YAML, SOURCE_DATA, APPENDIX_TEXT, D304_RESULT] if not path.exists()]
    if missing:
        result["verdict"] = "D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_BLOCKED"
        result["blocker"] = "missing_required_inputs"
        result["missing"] = [rel(path) for path in missing]
        result["wall_time_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    appendix = inspect_appendix_i_text()
    data_summary = data_window_summary(SOURCE_DATA)
    source_prep = prepare_seed_inputs(SOURCE_YAML, SOURCE_SEED_YAML, SOURCE_SEED_DATA, "source_seed")
    source_result = run_seed(SOURCE_SEED_YAML, SOURCE_SEED_DATA, "source_seed")
    write_tsv(
        COMPONENT_TSV,
        [source_result],
        ["seed", "setup_status", "finite_status", "ndim", "n_priors", "loaded_rows", "lprior", "llike", "lprob", "components_all_finite", "error"],
    )

    repaired_result: dict[str, Any] | None = None
    repaired_prep: dict[str, Any] | None = None
    source_pass = source_result.get("setup_status") == "OK" and source_result.get("finite_status") == "OK"
    if not source_pass and D279_YAML.exists():
        repaired_prep = prepare_seed_inputs(D279_YAML, REPAIRED_SEED_YAML, REPAIRED_SEED_DATA, "repaired_surface_seed")
        repaired_result = run_seed(REPAIRED_SEED_YAML, REPAIRED_SEED_DATA, "repaired_surface_seed")
        write_tsv(
            RUN / "d305_appendix_i_repaired_surface_seed_components.tsv",
            [repaired_result],
            ["seed", "setup_status", "finite_status", "ndim", "n_priors", "loaded_rows", "lprior", "llike", "lprob", "components_all_finite", "error"],
        )

    repaired_pass = repaired_result is not None and repaired_result.get("setup_status") == "OK" and repaired_result.get("finite_status") == "OK"
    if source_pass:
        verdict = "D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_PASS"
    elif repaired_pass:
        verdict = "D305_APPENDIX_I_REPAIRED_SURFACE_SEED_ONLY"
    else:
        verdict = "D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_BLOCKED"

    route = route_rows(source_result, repaired_result, source_prep, appendix)
    write_tsv(ROUTE_MATRIX, route, ["gate", "status", "evidence", "nonclaim", "next_action"])

    artifact_paths = [
        PLAN,
        SOURCE_YAML,
        SOURCE_DATA,
        APPENDIX_TEXT,
        D304_RESULT,
        SOURCE_SEED_YAML,
        SOURCE_SEED_DATA,
        ROUTE_MATRIX,
        VECTOR_TSV,
        COMPONENT_TSV,
    ]
    if repaired_prep is not None:
        artifact_paths.extend([REPAIRED_SEED_YAML, REPAIRED_SEED_DATA, RUN / "d305_appendix_i_repaired_surface_seed_test_vector.tsv", RUN / "d305_appendix_i_repaired_surface_seed_components.tsv"])
    manifest_rows = [
        {
            "artifact": path.name,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "bytes": path.stat().st_size if path.exists() else 0,
        }
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "exists", "sha256", "bytes"])

    write_markdown(verdict, source_result, repaired_result, route, source_prep, data_summary)

    result.update(
        {
            "verdict": verdict,
            "source_seed": source_result,
            "repaired_surface_seed": repaired_result,
            "source_prep": source_prep,
            "repaired_prep": repaired_prep,
            "appendix_i_source_anchors": appendix,
            "data_summary": data_summary,
            "route_matrix": rel(ROUTE_MATRIX),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "next_frontier": (
                "bounded Appendix I mode/posterior preflight plan, still no same-object table/figure claim"
                if source_pass
                else "source-code delta repair before any Appendix I posterior frontier"
            ),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if verdict != "D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
