#!/usr/bin/env python3
"""D86E read-only tail R-hat and burn-in sensitivity audit."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio

import d86_h2_h3_posterior_preflight as d86


PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
SUMMARY_TSV = RUN / "d86e_tail_rhat_audit_summary.tsv"
OFFENDERS_TSV = RUN / "d86e_tail_rhat_offenders.tsv"
RESULT_JSON = RUN / "d86e_tail_rhat_audit_result.json"
NODE_CARD = PKG / "node_cards" / "d86e_node_001_tail_rhat_audit.md"

STEMS = {
    "H2_total_incentive_zero": "d86052011c15_h2_mh1200",
    "H3_full_bank_dynamics_zero": "d86052011c15_h3_mh1200",
}
DROP_FRACTIONS = [0.0, 0.25, 0.50, 0.75]


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def chain_paths(stem: str) -> list[Path]:
    return sorted((LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))


def parameter_names(stem: str) -> list[str]:
    data = load_mat(LOCAL / stem / "Output" / f"{stem}_mh_mode.mat")
    out: list[str] = []
    for item in data["parameter_names"].ravel(order="F"):
        if isinstance(item, np.ndarray):
            out.append("".join(str(x) for x in item.ravel()).strip())
        else:
            out.append(str(item).strip())
    return out


def split_rhat(arrays: list[np.ndarray]) -> tuple[np.ndarray, int, int]:
    splits: list[np.ndarray] = []
    for chain in arrays:
        half = chain.shape[0] // 2
        splits.append(chain[:half])
        splits.append(chain[-half:])
    n = min(split.shape[0] for split in splits)
    data = np.stack([split[:n] for split in splits], axis=0)
    m, n, _ = data.shape
    means = data.mean(axis=1)
    within = data.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        rhat = np.sqrt(var_hat / within)
    return rhat, m, n


def analyze_candidate(candidate_id: str, stem: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    names = parameter_names(stem)
    chains = [np.asarray(load_mat(path)["x2"], dtype=float) for path in chain_paths(stem)]
    summary_rows: list[dict[str, Any]] = []
    offender_rows: list[dict[str, Any]] = []
    for drop in DROP_FRACTIONS:
        dropped = []
        for chain in chains:
            start = int(round(chain.shape[0] * drop))
            dropped.append(chain[start:])
        rhat, split_count, draws_per_split = split_rhat(dropped)
        order = np.argsort(-rhat)
        finite = np.isfinite(rhat)
        summary_rows.append({
            "candidate_id": candidate_id,
            "stem": stem,
            "drop_fraction": drop,
            "kept_draws_per_chain": dropped[0].shape[0],
            "split_chain_count": split_count,
            "draws_per_split": draws_per_split,
            "rhat_finite": f"{int(finite.sum())}/{int(rhat.size)}",
            "rhat_max": float(np.nanmax(rhat)),
            "rhat_gt_1_1_count": int(np.sum(rhat > 1.1)),
            "rhat_gt_1_2_count": int(np.sum(rhat > 1.2)),
            "readiness_tail_pass": bool(np.all(finite) and np.nanmax(rhat) <= 1.1 and int(np.sum(rhat > 1.1)) == 0),
        })
        for rank, idx in enumerate(order[:10], start=1):
            offender_rows.append({
                "candidate_id": candidate_id,
                "drop_fraction": drop,
                "rank": rank,
                "parameter_index": int(idx + 1),
                "parameter_name": names[idx] if idx < len(names) else f"param_{idx + 1}",
                "rhat": float(rhat[idx]),
                "rhat_gt_1_1": bool(rhat[idx] > 1.1),
                "rhat_gt_1_2": bool(rhat[idx] > 1.2),
            })
    return summary_rows, offender_rows


def classify(rows: list[dict[str, Any]]) -> str:
    for drop in DROP_FRACTIONS:
        if all(row["readiness_tail_pass"] for row in rows if row["drop_fraction"] == drop):
            return f"D86E_TAIL_RHAT_PASSES_AT_DROP_{int(drop * 100)}"
    drops = []
    for drop in DROP_FRACTIONS:
        drop_rows = [row for row in rows if row["drop_fraction"] == drop]
        if all(float(row["rhat_max"]) < 1.6 for row in drop_rows):
            drops.append(drop)
    if drops:
        return "D86E_TAIL_RHAT_IMPROVES_BUT_REMAINS_BLOCKED"
    return "D86E_TAIL_RHAT_REMAINS_STRONGLY_BLOCKED"


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D86E Node 001: Tail R-hat And Burn-in Sensitivity Audit",
        "",
        "Diagnostic: read-only split R-hat recomputation on existing D86C chains",
        "after dropping 0, 25, 50, and 75 percent of each chain.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| candidate | drop | max R-hat | R-hat > 1.1 | tail pass |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for row in result["summary_rows"]:
        lines.append(
            f"| {row['candidate_id']} | {row['drop_fraction']} | "
            f"{row['rhat_max']} | {row['rhat_gt_1_1_count']} | "
            f"{row['readiness_tail_pass']} |"
        )
    lines.extend([
        "",
        "Nonclaims: tail sensitivity is diagnostic only. It does not establish",
        "posterior validity, model choice, economic comparison, shock/counterfactual",
        "readiness, or final BGS truth.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    summary_rows: list[dict[str, Any]] = []
    offender_rows: list[dict[str, Any]] = []
    for candidate_id, stem in STEMS.items():
        rows, offenders = analyze_candidate(candidate_id, stem)
        summary_rows.extend(rows)
        offender_rows.extend(offenders)
    write_tsv(
        SUMMARY_TSV,
        summary_rows,
        [
            "candidate_id",
            "stem",
            "drop_fraction",
            "kept_draws_per_chain",
            "split_chain_count",
            "draws_per_split",
            "rhat_finite",
            "rhat_max",
            "rhat_gt_1_1_count",
            "rhat_gt_1_2_count",
            "readiness_tail_pass",
        ],
    )
    write_tsv(
        OFFENDERS_TSV,
        offender_rows,
        [
            "candidate_id",
            "drop_fraction",
            "rank",
            "parameter_index",
            "parameter_name",
            "rhat",
            "rhat_gt_1_1",
            "rhat_gt_1_2",
        ],
    )
    result = {
        "phase": "D86E",
        "verdict": classify(summary_rows),
        "summary_tsv": d86.rel(SUMMARY_TSV),
        "offenders_tsv": d86.rel(OFFENDERS_TSV),
        "summary_rows": summary_rows,
        "nonclaims": [
            "read-only tail diagnostic only",
            "no posterior validity",
            "no model selection",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=d86.json_default) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({"verdict": result["verdict"], "summary_tsv": result["summary_tsv"]}, indent=2))


if __name__ == "__main__":
    main()
