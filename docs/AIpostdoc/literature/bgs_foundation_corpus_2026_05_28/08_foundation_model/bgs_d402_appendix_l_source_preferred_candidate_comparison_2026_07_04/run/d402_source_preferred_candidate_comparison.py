from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "run"
LOCAL = ROOT / "local_inputs"

D401 = (
    Path("docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28")
    / "08_foundation_model"
    / "bgs_d401_appendix_l_finite_mechanics_preflight_2026_07_04"
)
D400 = (
    Path("docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28")
    / "08_foundation_model"
    / "bgs_d400_appendix_l_hybrid_jump_companion_2026_07_04"
)
D307 = (
    Path("docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28")
    / "08_foundation_model"
    / "bgs_d307_appendix_l_borrower_model_source_preflight_2026_07_02"
)
D391 = (
    Path("docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28")
    / "08_foundation_model"
    / "bgs_d391_appendix_l_source_led_model_construction_2026_07_03"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_model_equations(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for lineno, line in enumerate(path.read_text().splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("~ "):
            rows.append({"line": str(lineno), "equation": stripped})
    return rows


def equation_map(path: Path) -> dict[str, dict[str, str]]:
    rows = extract_model_equations(path)
    result: dict[str, dict[str, str]] = {}
    for row in rows:
        # The D400/D401 candidates preserve equation ordering. The left-hand side
        # plus line order is enough for the narrow D402 changed-row diff.
        result[row["line"]] = row
    return result


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main() -> None:
    baseline = LOCAL / "d400_v0_dynamic_replay.yaml"
    cand_a = LOCAL / "d401_v2_forward_rp_qp.yaml"
    cand_b = LOCAL / "d401_v5_forward_bbp.yaml"
    for path in [baseline, cand_a, cand_b]:
        if not path.exists():
            raise FileNotFoundError(path)

    finite_table = D401 / "run" / "d401_finite_mechanics_table.tsv"
    source_inventory = D307 / "run" / "d307_appendix_l_equation_inventory.tsv"
    equation_contract = D391 / "run" / "d391_appendix_l_equation_block_contract.tsv"

    base_eq = equation_map(baseline)
    candidate_paths = {
        "d401_v2_forward_rp_qp": cand_a,
        "d401_v5_forward_bbp": cand_b,
    }

    diff_rows: list[dict[str, object]] = []
    for candidate_id, path in candidate_paths.items():
        cand_eq = equation_map(path)
        for line, row in cand_eq.items():
            base_row = base_eq.get(line)
            if base_row and row["equation"] != base_row["equation"]:
                if "rp" in row["equation"] or "qp" in row["equation"]:
                    anchor = "private-loan return after L.1 / L.21"
                    changed_family = "price_yield_return_timing"
                elif "bbp" in row["equation"] or "bm" in row["equation"]:
                    anchor = "L.7/L.8 private-loan asset-market-clearing timing"
                    changed_family = "asset_market_clearing_timing"
                else:
                    anchor = "unclassified"
                    changed_family = "unclassified"
                diff_rows.append(
                    {
                        "candidate": candidate_id,
                        "line": line,
                        "changed_family": changed_family,
                        "source_anchor": anchor,
                        "baseline_equation": base_row["equation"],
                        "candidate_equation": row["equation"],
                    }
                )

    finite_rows = read_tsv(finite_table)
    finite_map = {row["candidate"]: row for row in finite_rows}

    comparison_rows = [
        {
            "criterion_id": "D402_SRC_001",
            "source_anchor": "private-loan return after L.1",
            "source_status": "printed source gives a price-yield relation for long-term private loans; D391 marks it source-present and linearizable",
            "candidate_a_assessment": "directly retimes the private-loan return-price row so rp(+1) is generated from qp(+1) and qp; this matches the forward return object already used in borrower Euler/spread/shadow-value rows",
            "candidate_b_assessment": "leaves the return-price row current/lagged while other rows use rp(+1), preserving a timing mismatch",
            "preferred_candidate": "d401_v2_forward_rp_qp",
            "weight": "primary",
        },
        {
            "criterion_id": "D402_SRC_002",
            "source_anchor": "L.21 private-loan shadow-value continuation",
            "source_status": "D307 and D391 classify L.21 as the new private-loan bank shadow-value equation with forward return content",
            "candidate_a_assessment": "keeps the existing L.21-style row and makes the private-loan return definition supply the same forward return timing",
            "candidate_b_assessment": "keeps the same L.21-style row but does not repair the price-yield timing that feeds it",
            "preferred_candidate": "d401_v2_forward_rp_qp",
            "weight": "primary",
        },
        {
            "criterion_id": "D402_SRC_003",
            "source_anchor": "L.7/L.8 bank balance-sheet and net-worth rows",
            "source_status": "Appendix L says bank assets include private loans; D391 marks private-loan stock scale and timing as source-present but not runtime-closed",
            "candidate_a_assessment": "does not add an unprinted dynamic market-clearing lead; it keeps the source-omitted stock timing as an approximation boundary",
            "candidate_b_assessment": "adds bbp(+1)=bm, which can be a pydsge timing device but is not directly printed as an Appendix L market-clearing law",
            "preferred_candidate": "d401_v2_forward_rp_qp",
            "weight": "primary",
        },
        {
            "criterion_id": "D402_SRC_004",
            "source_anchor": "D401 finite mechanics",
            "source_status": "both candidates pass parse, data, setup, observation-covariance, and finite get_ll mechanics",
            "candidate_a_assessment": f"finite get_ll={finite_map['d401_v2_forward_rp_qp']['get_ll_value']}; npara={finite_map['d401_v2_forward_rp_qp']['npara']}; state_count={finite_map['d401_v2_forward_rp_qp']['state_count']}",
            "candidate_b_assessment": f"finite get_ll={finite_map['d401_v5_forward_bbp']['get_ll_value']}; npara={finite_map['d401_v5_forward_bbp']['npara']}; state_count={finite_map['d401_v5_forward_bbp']['state_count']}",
            "preferred_candidate": "not_decisive",
            "weight": "explanatory_only",
        },
    ]

    selection = {
        "verdict": "D402_SOURCE_PREFERRED_CANDIDATE_NOMINATED",
        "selected_candidate": "d401_v2_forward_rp_qp",
        "selected_candidate_yaml": str(cand_a),
        "retained_witness_candidate": "d401_v5_forward_bbp",
        "retained_witness_candidate_yaml": str(cand_b),
        "reason": (
            "The source-preferred candidate changes the price-yield/return timing, "
            "which is directly anchored by the printed private-loan return relation "
            "after L.1 and by L.21's forward private-loan shadow-value content. "
            "The bbp(+1)=bm candidate remains useful as a numerical timing witness, "
            "but the printed Appendix L source does not supply a separate forward "
            "market-clearing law for bbp."
        ),
        "evidence_inputs": {
            "baseline_yaml": str(baseline),
            "candidate_a_yaml": str(cand_a),
            "candidate_b_yaml": str(cand_b),
            "finite_table": str(finite_table),
            "source_inventory": str(source_inventory),
            "equation_contract": str(equation_contract),
        },
        "hashes": {
            "baseline_yaml_sha256": sha256(baseline),
            "candidate_a_yaml_sha256": sha256(cand_a),
            "candidate_b_yaml_sha256": sha256(cand_b),
        },
        "primary_criterion": "source/timing defensibility, not finite likelihood ranking",
        "nonclaims": [
            "not exact Appendix L author code",
            "not posterior convergence",
            "not Table L.8 or Figure L.16/L.17 replication",
            "not a paper-error claim",
            "not final BGS committee-submission completion",
        ],
        "next_frontier": "D403 bounded source-preferred candidate robustness/pre-posterior readiness diagnostic",
    }

    stop_audit_rows = [
        {
            "audit_question": "active_goal_final_gates_pass",
            "answer": "no",
            "evidence": "D402 selects a candidate only; it does not produce final code/report gates",
        },
        {
            "audit_question": "declared_time_or_budget_frontier_exhausted",
            "answer": "no",
            "evidence": "no timed frontier exhausted in D402",
        },
        {
            "audit_question": "every_safe_next_frontier_has_true_blocker_certificate",
            "answer": "no",
            "evidence": "D403 is named as a safe next frontier",
        },
        {
            "audit_question": "senior_pi_decision_or_permission_boundary_crossed",
            "answer": "no",
            "evidence": "D403 can remain bounded and package-local",
        },
        {
            "audit_question": "environment_prevents_all_independent_safe_work",
            "answer": "no",
            "evidence": "D402 completed local read/write artifacts",
        },
    ]

    write_tsv(
        RUN / "d402_candidate_diff.tsv",
        diff_rows,
        [
            "candidate",
            "line",
            "changed_family",
            "source_anchor",
            "baseline_equation",
            "candidate_equation",
        ],
    )
    write_tsv(
        RUN / "d402_source_comparison_matrix.tsv",
        comparison_rows,
        [
            "criterion_id",
            "source_anchor",
            "source_status",
            "candidate_a_assessment",
            "candidate_b_assessment",
            "preferred_candidate",
            "weight",
        ],
    )
    write_tsv(
        RUN / "d402_stop_audit.tsv",
        stop_audit_rows,
        ["audit_question", "answer", "evidence"],
    )
    (RUN / "d402_candidate_selection_result.json").write_text(
        json.dumps(selection, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(selection, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
