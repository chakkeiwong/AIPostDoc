#!/usr/bin/env python3
"""D392 Appendix L author-code/data contract search.

This script performs bounded local inspection only.  Public web/API probes are
recorded separately when available; no runtime model execution is attempted.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
CODE = CORPUS / "03_code_and_replication_sources"
D391 = CORPUS / "08_foundation_model/bgs_d391_appendix_l_source_led_model_construction_2026_07_03/run"
D392 = CORPUS / "08_foundation_model/bgs_d392_appendix_l_author_code_data_contract_search_2026_07_03"
RUN = D392 / "run"
NODE_CARDS = D392 / "node_cards"


SEARCH_PATTERNS = {
    "private_loan_stock": [r"\bBBP_Y\b", r"\bBBP\b", r"\bbbp\b", r"\bBbp\b", r"private[-_ ]loan", r"mortgage"],
    "aggregate_split": [r"\bchi\b", r"\bcm\b", r"\blm\b", r"borrower", r"impatient"],
    "baa_measurement": [r"BAASpread", r"Moody", r"BAA", r"loan spread"],
    "debt_stabilizer": [r"\bTheta\b", r"\bGamma\b", r"\btheta_m\b", r"debt.disutility", r"stabili[sz]"],
    "appendix_l_params": [r"ppremium", r"kappa_p", r"\bxi\b", r"beta_m"],
}

TEXT_SUFFIXES = {".py", ".yaml", ".yml", ".md", ".txt", ".csv", ".m", ".mod"}


def write_tsv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def text_files() -> list[Path]:
    files = []
    for path in CODE.rglob("*"):
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
            files.append(path)
    return sorted(files)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def csv_header(path: Path) -> list[str]:
    with path.open(encoding="utf-8", errors="replace") as f:
        return f.readline().strip().replace(";", ",").split(",")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    files = text_files()
    keyword_rows: list[dict[str, str]] = []
    for path in files:
        rel = str(path.relative_to(CODE))
        text = read_text(path)
        for contract, patterns in SEARCH_PATTERNS.items():
            hits = []
            for pattern in patterns:
                if re.search(pattern, text, flags=re.IGNORECASE):
                    hits.append(pattern)
            if hits:
                keyword_rows.append(
                    {
                        "file": rel,
                        "contract_family": contract,
                        "patterns_hit": ",".join(hits),
                        "role": "local_captured_source_or_data_hit",
                    }
                )

    yaml_text = read_text(CODE / "bgs_rnk_exo.yaml")
    data_header = csv_header(CODE / "BGS_est_data.csv")
    readme_text = read_text(CODE / "projectlib_qe_bgs_readme.md")
    estimation_text = read_text(CODE / "projectlib_estimation_current_pydsge_raw.py")
    counterfactual_text = read_text(CODE / "projectlib_counterfactuals_raw.py")

    data_rows = [
        {
            "object": "BAASpread data column",
            "status": "present" if "BAASpread" in data_header else "missing",
            "evidence": "BGS_est_data.csv header includes BAASpread" if "BAASpread" in data_header else "BGS_est_data.csv header lacks BAASpread",
            "implication": "Raw data column exists; measurement equation still must be wired in the Appendix L YAML/model.",
        },
        {
            "object": "GZSpread YAML observable",
            "status": "present" if "GZSpread" in yaml_text else "missing",
            "evidence": "captured YAML observables include GZSpread : mean_spread + excessreturnkb",
            "implication": "Benchmark spread measurement is present but not source-equivalent to Appendix L BAA/private-loan measurement by itself.",
        },
        {
            "object": "BAASpread YAML observable",
            "status": "missing" if "BAASpread" not in yaml_text else "present",
            "evidence": "captured YAML text search for BAASpread",
            "implication": "Appendix L measurement wiring is absent from captured model spec.",
        },
        {
            "object": "estimation script uses all dataframe columns through model observables",
            "status": "present",
            "evidence": "script loads full CSV then `mod.load_data(d0, start='1998Q1')`; pydsge selects declared observables from YAML",
            "implication": "BAASpread can exist in CSV without affecting likelihood unless YAML declares it as observable.",
        },
        {
            "object": "counterfactual plotted spread object",
            "status": "benchmark_gz_only" if "GZSpread" in counterfactual_text and "BAASpread" not in counterfactual_text else "mixed_or_unknown",
            "evidence": "counterfactual script line uses `o = ['Infl', 'GZSpread']` in captured file",
            "implication": "Captured counterfactual scripts do not reveal Appendix L BAA plotting/output route.",
        },
    ]

    repo_rows = [
        {
            "source": "local_projectlib_readme",
            "status": "captured",
            "evidence": "README lists one `bgs_rnk_exo.yaml`, BGS_est_data.csv, and large external baseline outputs.",
            "nonclaim": "Does not prove no private/uncaptured Appendix L code exists.",
        },
        {
            "source": "public_search_github_projectlib_appendix_l_markers",
            "status": "no_public_hit_in_bounded_probe",
            "evidence": "Bounded public searches for projectlib plus ppremium/BAASpread/bgs_rnk markers did not return an Appendix L YAML hit during D392.",
            "nonclaim": "Search absence is not proof that no public, private, renamed, or large external file exists.",
        },
        {
            "source": "official_large_output_urls",
            "status": "listed_not_downloaded_in_D392",
            "evidence": "README lists bgs_final0_meta.npz, bgs_final0_res.npz, and bgs_final0_sampler.h5 for baseline estimation outputs.",
            "nonclaim": "Baseline output files are not Appendix L model specs and D392 did not download large files.",
        },
    ]

    contract_rows = [
        {
            "contract": "private-loan stock/balance-sheet share",
            "d391_status": "hard_blocker",
            "d392_evidence": "No local captured YAML/script row defines BBP_Y, bbp, borrower mortgage stock, or private-loan balance-sheet share.",
            "closure_status": "not_closed",
            "next_action": "D393 must either find external/source code with the stock share or create explicit approximation nodes for private-loan stock scale.",
        },
        {
            "contract": "aggregate patient/borrower consumption and labor split",
            "d391_status": "hard_blocker",
            "d392_evidence": "No local captured YAML/script row defines borrower `cm/lm` variables, patient/borrower aggregation, or `chi` in model equations.",
            "closure_status": "not_closed",
            "next_action": "D393 approximation design may use mass-weighted identities only as labeled hypotheses, not author-equivalent equations.",
        },
        {
            "contract": "Moody's BAA/private-loan measurement equation",
            "d391_status": "measurement_equation_blocker",
            "d392_evidence": "Raw `BAASpread` column exists in local data. Captured YAML does not declare BAASpread; benchmark YAML declares `GZSpread : mean_spread + excessreturnkb`; counterfactual script plots GZSpread.",
            "closure_status": "partially_closed_data_present_model_wiring_missing",
            "next_action": "D393 should create two explicit measurement hypotheses: replace GZSpread with BAASpread, or augment observable set; neither is exact without source code.",
        },
        {
            "contract": "Theta/Gamma borrower-debt stabilizer",
            "d391_status": "hard_blocker",
            "d392_evidence": "No local captured model/code row gives numerical Theta/Gamma. Official Appendix L text says Theta is very small and Gamma prevents explosive debt.",
            "closure_status": "not_closed",
            "next_action": "D393 must create stabilizer-choice nodes or continue literature/source search for the exact calibration.",
        },
    ]

    d392_verdict = "D392_APPENDIX_L_APPROXIMATION_NODE_REQUIRED_AFTER_SOURCE_SEARCH"
    result = {
        "verdict": d392_verdict,
        "files_scanned": len(files),
        "keyword_hit_rows": len(keyword_rows),
        "data_header": data_header,
        "baa_data_present": "BAASpread" in data_header,
        "baa_yaml_present": "BAASpread" in yaml_text,
        "gz_yaml_present": "GZSpread" in yaml_text,
        "exact_seed_authorized": False,
        "contracts_not_closed": [
            row["contract"] for row in contract_rows if row["closure_status"] != "closed"
        ],
        "d393_frontier": "approximation-node design for Appendix L with explicit private-loan stock, aggregation, BAA measurement, and debt-stabilizer hypotheses",
    }

    write_tsv(RUN / "d392_local_file_inventory.tsv", [{"file": str(path.relative_to(CODE))} for path in files], ["file"])
    write_tsv(RUN / "d392_keyword_hit_matrix.tsv", keyword_rows, ["file", "contract_family", "patterns_hit", "role"])
    write_tsv(RUN / "d392_data_observable_wiring.tsv", data_rows, ["object", "status", "evidence", "implication"])
    write_tsv(RUN / "d392_source_access_rows.tsv", repo_rows, ["source", "status", "evidence", "nonclaim"])
    write_tsv(RUN / "d392_contract_closure_table.tsv", contract_rows, ["contract", "d391_status", "d392_evidence", "closure_status", "next_action"])
    (RUN / "d392_author_code_data_contract_search_result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = f"""# D392 Appendix L Author-Code/Data Contract Search Result

Date: 2026-07-03 HKT

Verdict:

```text
{d392_verdict}
```

## Main Findings

D392 searched the local captured projectlib/BGS source and data surfaces for
the four Appendix L contracts left open by D391.  It did not authorize an exact
Appendix L runtime seed.

The important correction is that the local estimation data file does contain a
`BAASpread` column.  The blocker is narrower: the captured YAML does not declare
`BAASpread` as an observable and the captured scripts use the benchmark
`GZSpread` route.  Therefore raw data exists, but Appendix L model/measurement
wiring is still missing.

No captured local source row closes the private-loan stock/share, borrower
aggregation, or `Theta`/`Gamma` stabilizer contracts.

## Decision

D392 does not find enough exact author-code/data evidence for an author-
equivalent Appendix L seed.  The next legitimate frontier is D393 approximation
node design:

- private-loan stock/share hypotheses;
- mass-weighted aggregation hypotheses for patient and borrower households;
- BAA measurement hypotheses, including replacing or augmenting the benchmark
  `GZSpread` observable;
- debt-stabilizer calibration hypotheses.

Each D393 node must state that it is an approximation unless new source/code
evidence appears.

## Nonclaims

D392 does not prove no private or renamed Appendix L implementation exists.  It
does not replicate Appendix L posterior estimates, Table L results, Figure
L.21, or final BGS results.  It does not make a paper-error claim.
"""
    (D392 / "d392_phase_result.md").write_text(phase, encoding="utf-8")

    readout = """# Senior-PI Readout: D392 Appendix L Contract Search

Verdict: `D392_APPENDIX_L_APPROXIMATION_NODE_REQUIRED_AFTER_SOURCE_SEARCH`.

This phase found one useful repair: `BAASpread` is present in the local data.
But the captured YAML and scripts still do not wire it into Appendix L.  The
private-loan stock/share, borrower aggregation, and debt-stabilizer calibration
are still not source-closed.

Recommended next move: D393 should design explicit approximation nodes for
Appendix L rather than claiming an exact author-equivalent seed.
"""
    (D392 / "senior_pi_readout_d392.md").write_text(readout, encoding="utf-8")

    node = """# D392 Node Card: Appendix L Contract Search

Node status: exact author-equivalent Appendix L seed remains blocked.

Keep:

- `BAASpread` data-present finding;
- missing model-wiring caveat;
- missing private-loan stock/share, aggregation, and stabilizer contracts.

Next node: D393 approximation-node design, unless new source/code evidence
appears.
"""
    (NODE_CARDS / "d392_node_001_appendix_l_contract_search.md").write_text(node, encoding="utf-8")

    manifest = [
        {"artifact": "run/d392_local_file_inventory.tsv", "role": "local_file_inventory"},
        {"artifact": "run/d392_keyword_hit_matrix.tsv", "role": "keyword_hit_matrix"},
        {"artifact": "run/d392_data_observable_wiring.tsv", "role": "data_observable_wiring"},
        {"artifact": "run/d392_source_access_rows.tsv", "role": "source_access_rows"},
        {"artifact": "run/d392_contract_closure_table.tsv", "role": "contract_closure_table"},
        {"artifact": "run/d392_author_code_data_contract_search_result.json", "role": "machine_result"},
        {"artifact": "d392_phase_result.md", "role": "phase_result"},
        {"artifact": "senior_pi_readout_d392.md", "role": "senior_pi_readout"},
        {"artifact": "node_cards/d392_node_001_appendix_l_contract_search.md", "role": "node_card"},
    ]
    write_tsv(RUN / "d392_artifact_manifest.tsv", manifest, ["artifact", "role"])


if __name__ == "__main__":
    main()
