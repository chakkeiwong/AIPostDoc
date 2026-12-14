#!/usr/bin/env python3
"""D304 source-grounded Appendix I--L same-object constructibility audit.

This script intentionally does not estimate a model. It inspects captured
source/code/data witnesses and writes feasibility matrices for the D293
Appendix I--L same-object gate.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from datetime import datetime

import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
CODE = CORPUS / "03_code_and_replication_sources"
D266 = CORPUS / "08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30"
D274 = CORPUS / "08_foundation_model/bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01"
D292 = CORPUS / "08_foundation_model/bgs_d292_appendix_i_l_public_route_freshness_2026_07_02"
OUT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def status(flag: bool) -> str:
    return "present" if flag else "absent"


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def data_coverage() -> dict[str, object]:
    data_path = CODE / "BGS_est_data.csv"
    df = pd.read_csv(data_path, sep=";")
    def parse_bgs_date(value: object) -> datetime | None:
        raw = str(value).strip()
        parts = raw.split("-")
        if len(parts) != 3:
            return None
        day, month, year = parts
        if len(year) == 2:
            yy = int(year)
            year = str(2000 + yy if yy <= 29 else 1900 + yy)
        try:
            return datetime.strptime(f"{int(day):02d}-{month[:3].title()}-{year}", "%d-%b-%Y")
        except ValueError:
            return None

    dt = df["date"].map(parse_bgs_date)
    df = df.assign(_date=dt).dropna(subset=["_date"]).sort_values("_date")
    q = pd.PeriodIndex(df["_date"], freq="Q")
    df = df.assign(_quarter=q.astype(str))
    ranges = {
        "raw_min_quarter": str(q.min()),
        "raw_max_quarter": str(q.max()),
        "raw_rows": int(len(df)),
        "baseline_1998Q1_2019Q4_rows": int(((q >= pd.Period("1998Q1")) & (q <= pd.Period("2019Q4"))).sum()),
        "pre_crisis_1983Q1_2008Q3_rows": int(((q >= pd.Period("1983Q1")) & (q <= pd.Period("2008Q3"))).sum()),
        "pre_crisis_table_1983Q1_2008Q2_rows": int(((q >= pd.Period("1983Q1")) & (q <= pd.Period("2008Q2"))).sum()),
        "extended_1983Q1_2019Q4_rows": int(((q >= pd.Period("1983Q1")) & (q <= pd.Period("2019Q4"))).sum()),
    }
    ranges["has_appendix_j_window"] = ranges["pre_crisis_1983Q1_2008Q3_rows"] > 0
    ranges["has_appendix_k_window"] = ranges["extended_1983Q1_2019Q4_rows"] > 0
    return ranges


def source_inventory() -> dict[str, object]:
    yaml = read_text(CODE / "bgs_rnk_exo.yaml")
    estimation = read_text(CODE / "projectlib_estimation_current_pydsge_raw.py")
    counterfactuals = read_text(CODE / "projectlib_counterfactuals_raw.py")
    irfs = read_text(CODE / "projectlib_irfs1_raw.py")
    shock_decomp = read_text(CODE / "projectlib_shock_decomposition_raw.py")
    appendix = read_text(D266 / "extracted_official_text/res_appendix_published_text.txt")
    route = read_text(D274 / "appendix_i_l_route_matrix.tsv")
    d292_result = D292 / "run/d292_appendix_i_l_public_route_freshness_result.json"

    return {
        "baseline_yaml": str(CODE / "bgs_rnk_exo.yaml"),
        "baseline_yaml_sha256": sha256(CODE / "bgs_rnk_exo.yaml"),
        "data_csv": str(CODE / "BGS_est_data.csv"),
        "data_csv_sha256": sha256(CODE / "BGS_est_data.csv"),
        "official_appendix_text": str(D266 / "extracted_official_text/res_appendix_published_text.txt"),
        "official_appendix_text_sha256": sha256(D266 / "extracted_official_text/res_appendix_published_text.txt"),
        "d274_route_matrix": str(D274 / "appendix_i_l_route_matrix.tsv"),
        "d274_route_matrix_sha256": sha256(D274 / "appendix_i_l_route_matrix.tsv"),
        "d292_result": str(d292_result),
        "d292_result_sha256": sha256(d292_result) if d292_result.exists() else "missing",
        "yaml_has_phi_qeb_equation": "phi_qeb/(1-phi_qeb)" in yaml,
        "yaml_has_phi_qek_equation": "phi_qek/(1-phi_qek)" in yaml,
        "yaml_phi_qeb_calibrated_zero": "phi_qeb : 0." in yaml,
        "yaml_phi_qek_calibrated_zero": "phi_qek : 0." in yaml,
        "yaml_phi_qeb_in_prior": "phi_qeb:" in yaml.split("estimation:", 1)[-1],
        "yaml_phi_qek_in_prior": "phi_qek:" in yaml.split("estimation:", 1)[-1],
        "baseline_estimation_start": "start='1998Q1'" if "start='1998Q1'" in estimation else "not_found",
        "captured_counterfactual_script": "simulate(" in counterfactuals and "bgs_final0_meta.npz" in counterfactuals,
        "captured_irf_script": "irfs(" in irfs and "posterior" in irfs,
        "captured_shock_decomp_script": "nhd(" in shock_decomp,
        "appendix_text_has_i": "Appendix I" in appendix and "The role of endogenous QE" in appendix,
        "appendix_text_has_j": "Appendix J" in appendix and "pre-crisis sample" in appendix,
        "appendix_text_has_k": "Appendix K" in appendix and "2019:IV" in appendix,
        "appendix_text_has_l": "Appendix L" in appendix and "borrowing households" in appendix,
        "d274_rows": max(0, len(route.splitlines()) - 1),
    }


def build_rows(inv: dict[str, object], cov: dict[str, object]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    phi_equations = inv["yaml_has_phi_qeb_equation"] and inv["yaml_has_phi_qek_equation"]
    phi_priors = inv["yaml_phi_qeb_in_prior"] and inv["yaml_phi_qek_in_prior"]
    j_data = bool(cov["has_appendix_j_window"])
    k_data = bool(cov["has_appendix_k_window"])

    objects = [
        {
            "appendix_object": "Appendix I Tables I.2-I.3",
            "source_anchor": "official appendix lines 1268-1457; Tables I.2-I.3",
            "published_object": "posterior estimates for model with endogenous QE; phi_b and phi_k estimated near one",
            "source_spec": "present: official equations I.1-I.2 and table anchors",
            "model_variant": "partial: captured YAML has endogenous-QE equations and zero-calibrated phi_qeb/phi_qek; priors for phi_qeb/phi_qek are " + status(bool(phi_priors)),
            "data_window": "present for baseline/extended data file; Appendix I appears to use main benchmark sample",
            "posterior_route": "blocked: no same-variant sampler/meta/res object captured",
            "extraction_route": "not_applicable_for_table_until_posterior_exists",
            "published_output_route": "blocked: no Appendix I table-generation output captured",
            "same_object_verdict": "model_seed_constructible_but_posterior_blocked",
            "legitimate_next_step": "create package-local endogenous-QE YAML that adds phi_qeb/phi_qek priors and run parse/setup/mode preflight before any posterior claim",
        },
        {
            "appendix_object": "Appendix I Figure I.9",
            "source_anchor": "official appendix lines 1327-1457; Figure I.9",
            "published_object": "counterfactual simulations with QE shocks and QE-rule coefficients set to zero",
            "source_spec": "present: official note states all QE shocks and QE rule coefficients are set to zero",
            "model_variant": "partial: same endogenous-QE model seed as Appendix I tables",
            "data_window": "present for main-sample data file",
            "posterior_route": "blocked: no endogenous-QE posterior draws captured",
            "extraction_route": "partial: captured baseline counterfactual machinery exists, but not same-variant endogenous-QE extraction",
            "published_output_route": "blocked: no Figure I.9 script/output captured",
            "same_object_verdict": "counterfactual_route_constructible_only_after_endogenous_qe_posterior",
            "legitimate_next_step": "after Appendix I posterior route exists, adapt counterfactual mask to zero e_qe_b/e_qe_k/e_cbl and phi_qeb/phi_qek with OBC nonclaim",
        },
        {
            "appendix_object": "Appendix I Figure I.10",
            "source_anchor": "official appendix lines 1423-1457; Figure I.10",
            "published_object": "historical decomposition of endogenous asset purchases",
            "source_spec": "present: official note defines orange QE shocks, blue MP shock, green remaining structural shocks",
            "model_variant": "partial: same endogenous-QE model seed as Appendix I tables",
            "data_window": "present for main-sample data file",
            "posterior_route": "blocked: no endogenous-QE posterior and extracted shocks captured",
            "extraction_route": "partial: captured baseline shock-decomposition script exists, but not same-variant endogenous-QE state/shock object",
            "published_output_route": "blocked: no Figure I.10 script/output captured",
            "same_object_verdict": "decomposition_route_constructible_only_after_endogenous_qe_posterior_and_shock_extraction",
            "legitimate_next_step": "after Appendix I posterior/extraction exists, rerun decomposition on endogenous-QE asset-purchase variables",
        },
        {
            "appendix_object": "Appendix J Tables J.4-J.5",
            "source_anchor": "official appendix lines 1473-1632; Tables J.4-J.5",
            "published_object": "pre-crisis sample 1983Q1-2008Q3 in prose; tables label 1983Q1-2008Q2; no balance-sheet-shock observables/lambda_cbl",
            "source_spec": "present with an internal end-date ambiguity that must be preserved",
            "model_variant": "partial: source-backed no-CBL/no-QE-observable recipe exists; same-variant YAML/script not captured",
            "data_window": "present: captured data rows 1983Q1-2008Q3=%s, 1983Q1-2008Q2=%s" % (cov["pre_crisis_1983Q1_2008Q3_rows"], cov["pre_crisis_table_1983Q1_2008Q2_rows"]),
            "posterior_route": "blocked: no pre-crisis same-variant sampler/meta/res object captured",
            "extraction_route": "not_applicable_for_table_until_posterior_exists",
            "published_output_route": "blocked: no Appendix J table-generation output captured",
            "same_object_verdict": "data_window_constructible_model_and_posterior_blocked",
            "legitimate_next_step": "build package-local pre-crisis no-CBL/no-QE-observable variant and run two end-date preflights, preserving 2008Q2/2008Q3 ambiguity",
        },
        {
            "appendix_object": "Appendix J Figures J.11-J.12",
            "source_anchor": "official appendix lines 1522-1568; Figures J.11-J.12",
            "published_object": "pre-crisis posterior IRFs to private-security and government-bond purchases",
            "source_spec": "present: official figure notes and table route",
            "model_variant": "partial: same pre-crisis model as J tables",
            "data_window": "present for both ambiguous pre-crisis endpoints",
            "posterior_route": "blocked: no pre-crisis posterior draws captured",
            "extraction_route": "partial: captured baseline IRF script exists, but not same pre-crisis posterior route",
            "published_output_route": "blocked: no Figures J.11-J.12 script/output captured",
            "same_object_verdict": "irf_route_constructible_only_after_pre_crisis_posterior",
            "legitimate_next_step": "after Appendix J posterior exists, rerun same IRF normalization and compare only within stated OBC/nonclaim boundary",
        },
        {
            "appendix_object": "Appendix K Tables K.6-K.7",
            "source_anchor": "official appendix lines 1633-1742; Tables K.6-K.7",
            "published_object": "benchmark model estimated on extended sample 1983Q1-2019Q4",
            "source_spec": "present: official extended-sample table anchors",
            "model_variant": "present at benchmark-model level; must use selected surface and same parameter policy",
            "data_window": "present: captured data rows 1983Q1-2019Q4=%s" % cov["extended_1983Q1_2019Q4_rows"],
            "posterior_route": "blocked: no extended-sample same-variant sampler/meta/res object captured",
            "extraction_route": "not_applicable_for_table_until_posterior_exists",
            "published_output_route": "blocked: no Appendix K table-generation output captured",
            "same_object_verdict": "data_and_model_seed_constructible_but_posterior_blocked",
            "legitimate_next_step": "create extended-sample package using captured data through 2019Q4 and run parse/setup/mode preflight before sampler claims",
        },
        {
            "appendix_object": "Appendix K Figure K.13",
            "source_anchor": "official appendix lines 1655-1743; Figure K.13",
            "published_object": "extended-sample counterfactual without QE measures",
            "source_spec": "present: figure anchor and extended-sample route",
            "model_variant": "present only after Appendix K extended-sample model route is fixed",
            "data_window": "present for 1983Q1-2019Q4",
            "posterior_route": "blocked: no extended-sample posterior/extracted shocks captured",
            "extraction_route": "partial: baseline counterfactual machinery exists, not extended-sample same-object extraction",
            "published_output_route": "blocked: no Figure K.13 script/output captured",
            "same_object_verdict": "counterfactual_route_constructible_only_after_extended_sample_posterior",
            "legitimate_next_step": "after Appendix K posterior/extraction exists, rerun no-QE counterfactual with exact OBC boundary",
        },
        {
            "appendix_object": "Appendix K Figures K.14-K.15",
            "source_anchor": "official appendix lines 1743-1789; Figures K.14-K.15",
            "published_object": "extended-sample prior/posterior IRFs",
            "source_spec": "present: official figure notes",
            "model_variant": "present only after Appendix K extended-sample model route is fixed",
            "data_window": "present for 1983Q1-2019Q4",
            "posterior_route": "blocked: no extended-sample posterior draws captured",
            "extraction_route": "partial: baseline IRF machinery exists, not extended-sample same-object posterior route",
            "published_output_route": "blocked: no Figures K.14-K.15 script/output captured",
            "same_object_verdict": "irf_route_constructible_only_after_extended_sample_posterior",
            "legitimate_next_step": "after Appendix K posterior exists, rerun prior/posterior IRFs with source normalization",
        },
        {
            "appendix_object": "Appendix L Table L.8",
            "source_anchor": "official appendix lines 1790-2148; Table L.8; equations L.1-L.23",
            "published_object": "borrowing/lending household model with chi and private-loan premium",
            "source_spec": "present but model-building scale is large: equations L.1-L.23 plus parameter table",
            "model_variant": "blocked: captured public code has no borrower-household YAML/model; source equations are a derivation seed only",
            "data_window": "partial: macro data exist; loan-spread observable/data contract for private loans must be established",
            "posterior_route": "blocked: no borrowing-household sampler/meta/res object captured",
            "extraction_route": "not_applicable_for_table_until_model_and_posterior_exist",
            "published_output_route": "blocked: no Table L.8 script/output captured",
            "same_object_verdict": "source_derivation_constructible_executable_model_blocked",
            "legitimate_next_step": "write source-led Appendix L model derivation and executable variant plan before any runtime claim",
        },
        {
            "appendix_object": "Appendix L Figures L.16-L.17",
            "source_anchor": "official appendix lines 2063-2162; Figures L.16-L.17",
            "published_object": "borrowing-household counterfactual simulations without QE measures",
            "source_spec": "present: official figure notes and Appendix L model route",
            "model_variant": "blocked until Appendix L borrower model exists",
            "data_window": "partial as in Appendix L table",
            "posterior_route": "blocked: no borrowing-household posterior/extracted shocks captured",
            "extraction_route": "blocked: baseline counterfactual machinery cannot substitute for borrower-model extraction",
            "published_output_route": "blocked: no Figures L.16-L.17 script/output captured",
            "same_object_verdict": "blocked_pending_borrower_model_and_posterior",
            "legitimate_next_step": "after Appendix L executable model and posterior route exist, adapt no-QE counterfactual machinery under OBC boundary",
        },
    ]

    deltas = [
        {
            "variant": "Appendix I endogenous QE",
            "source_delta": "replace exogenous-QE benchmark with equations I.1-I.2 and estimate phi_b/phi_k",
            "captured_support": "YAML already contains phi_qeb/phi_qek equations and zero calibration; no phi priors",
            "package_local_construction": "add priors for phi_qeb and phi_qek, verify rule scaling/nesting, parse/setup/mode preflight",
            "remaining_same_object_blocker": "same-variant posterior draws, extracted shocks, table/figure scripts absent",
        },
        {
            "variant": "Appendix J pre-crisis no-balance-sheet-shock sample",
            "source_delta": "sample 1983Q1-pre-ZLB and remove balance-sheet shocks/observables and lambda_cbl",
            "captured_support": "data cover both 1983Q1-2008Q2 and 1983Q1-2008Q3; source end-date ambiguity preserved",
            "package_local_construction": "create no-CBL/no-QE-observable YAML/data-window package and test both end dates",
            "remaining_same_object_blocker": "same-variant posterior and output route absent",
        },
        {
            "variant": "Appendix K extended sample",
            "source_delta": "estimate benchmark model on 1983Q1-2019Q4",
            "captured_support": "data cover 1983Q1-2019Q4 and baseline YAML/script exist",
            "package_local_construction": "create extended-sample package with selected surface and data-window audit",
            "remaining_same_object_blocker": "extended-sample posterior/extraction/output route absent",
        },
        {
            "variant": "Appendix L borrowing-household model",
            "source_delta": "add impatient households, private loans, extended bank balance sheet, chi and private-loan premium",
            "captured_support": "official text supplies L.1-L.23 and Table L.8; no captured executable YAML/model",
            "package_local_construction": "source-led derivation and executable-model authoring project, then parse/setup/mode ladder",
            "remaining_same_object_blocker": "full model, data/observable contract, posterior, extraction, and output route absent",
        },
    ]

    return objects, deltas


def write_markdown_certificate(inv: dict[str, object], cov: dict[str, object], rows: list[dict[str, str]]) -> None:
    verdict = "D304_APPENDIX_I_L_PARTIAL_CONSTRUCTIBILITY_WITH_POSTERIOR_BLOCKERS"
    blocked = [row["appendix_object"] for row in rows if "blocked" in row["same_object_verdict"] or "posterior" in row["same_object_verdict"]]
    body = [
        "# D304 Appendix I--L Same-Object Constructibility Certificate",
        "",
        f"Date: 2026-07-02",
        "",
        "Verdict:",
        "",
        "```text",
        verdict,
        "```",
        "",
        "D304 changes the Appendix I--L gate from a coarse public-route block into a",
        "constructibility map. Appendix I, J, and K have source-backed package-local",
        "model or data-window seeds, but none has the same-variant posterior/output",
        "objects required for published table or figure replication. Appendix L is",
        "larger: the official appendix supplies equations L.1--L.23, but no captured",
        "borrower-household executable model or posterior route exists.",
        "",
        "## Source And Code Witnesses",
        "",
        f"- Official appendix text: `{inv['official_appendix_text']}`",
        f"- Captured baseline YAML: `{inv['baseline_yaml']}`",
        f"- Captured estimation data: `{inv['data_csv']}`",
        f"- D274 route matrix: `{inv['d274_route_matrix']}`",
        f"- D292 freshness result: `{inv['d292_result']}`",
        "",
        "## Mechanical Checks",
        "",
        f"- Data coverage: `{cov['raw_min_quarter']}` to `{cov['raw_max_quarter']}`, `{cov['raw_rows']}` rows.",
        f"- Appendix J candidate rows: 1983Q1--2008Q3 `{cov['pre_crisis_1983Q1_2008Q3_rows']}`, 1983Q1--2008Q2 `{cov['pre_crisis_table_1983Q1_2008Q2_rows']}`.",
        f"- Appendix K candidate rows: 1983Q1--2019Q4 `{cov['extended_1983Q1_2019Q4_rows']}`.",
        f"- YAML endogenous-QE equations present: `{inv['yaml_has_phi_qeb_equation'] and inv['yaml_has_phi_qek_equation']}`.",
        f"- YAML phi_qeb/phi_qek priors present: `{inv['yaml_phi_qeb_in_prior'] and inv['yaml_phi_qek_in_prior']}`.",
        "",
        "## Same-Object Boundary",
        "",
        "No Appendix I--L object may be counted as same-object replication from the",
        "baseline sampler alone. A valid same-object route requires the same model",
        "variant, sample window, posterior or extracted-shock object, and output script",
        "class required by the published appendix object.",
        "",
        "## Blocked Objects",
        "",
    ]
    body.extend([f"- {name}" for name in blocked])
    body.extend([
        "",
        "## Nonclaims",
        "",
        "- D304 does not claim the Appendix I--L published results are false.",
        "- D304 does not claim private author artifacts do not exist.",
        "- D304 does not supply publication-grade posterior evidence.",
        "- D304 does not close the OBC or structural effect-size gates.",
        "",
        "Detailed rows are in `d304_appendix_i_l_constructibility_matrix.tsv` and",
        "`d304_source_to_code_delta_matrix.tsv`.",
        "",
    ])
    (OUT.parent / "d304_appendix_i_l_same_object_constructibility_certificate.md").write_text("\n".join(body), encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    inv = source_inventory()
    cov = data_coverage()
    rows, deltas = build_rows(inv, cov)

    construct_fields = [
        "appendix_object",
        "source_anchor",
        "published_object",
        "source_spec",
        "model_variant",
        "data_window",
        "posterior_route",
        "extraction_route",
        "published_output_route",
        "same_object_verdict",
        "legitimate_next_step",
    ]
    delta_fields = [
        "variant",
        "source_delta",
        "captured_support",
        "package_local_construction",
        "remaining_same_object_blocker",
    ]
    write_tsv(OUT / "d304_appendix_i_l_constructibility_matrix.tsv", rows, construct_fields)
    write_tsv(OUT / "d304_source_to_code_delta_matrix.tsv", deltas, delta_fields)

    result = {
        "verdict": "D304_APPENDIX_I_L_PARTIAL_CONSTRUCTIBILITY_WITH_POSTERIOR_BLOCKERS",
        "source_inventory": inv,
        "data_coverage": cov,
        "object_count": len(rows),
        "objects_with_same_object_published_output_route": [
            row["appendix_object"] for row in rows if row["published_output_route"].startswith("present")
        ],
        "objects_with_model_or_data_seed": [
            row["appendix_object"]
            for row in rows
            if "present" in row["model_variant"] or "partial" in row["model_variant"] or "present" in row["data_window"]
        ],
        "committee_gate_recommendation": "Appendix I--L remains blocked for same-object published-output replication; D304 supports a staged local construction plan for I/J/K and a larger source-led model-building project for L.",
        "nonclaims": [
            "no Appendix I--L truth/falsity claim",
            "no private-material absence claim",
            "no publication-grade posterior claim",
            "no structural QE/CBL effect-size validation",
        ],
    }
    (OUT / "d304_appendix_i_l_same_object_constructibility_result.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_markdown_certificate(inv, cov, rows)


if __name__ == "__main__":
    main()
