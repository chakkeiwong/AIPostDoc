#!/usr/bin/env python3
"""Create reader-facing D444 Appendix I--L candidate-output figures.

This pass does not run new estimation. It renders the bounded D444 candidate
outputs so the committee report can discuss them without forcing readers to
decode TSV/NPZ evidence files.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


BASE = Path(__file__).resolve().parents[1]
RUN = BASE / "run"
FIG = BASE / "generated_figures"


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def as_float(row: dict[str, str], key: str) -> float:
    value = row.get(key, "")
    if value == "":
        return float("nan")
    return float(value)


def savefig(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()


def appendix_i_profile() -> dict[str, object]:
    rows = read_rows(RUN / "d444_pass6_appendix_i_sigqek_extended_profile.tsv")
    xs = [as_float(row, "sig_qe_k") for row in rows]
    ys = [as_float(row, "lprob") for row in rows]
    regions = [row["region"] for row in rows]
    colors = ["#3b6ea8" if region == "inside_printed_interval" else "#a8463b" for region in regions]

    plt.figure(figsize=(7.2, 4.2))
    plt.scatter(xs, ys, c=colors, s=42, zorder=3)
    plt.plot(xs, ys, color="#555555", linewidth=1.2, zorder=2)
    plt.axvspan(0.089, 0.162, color="#3b6ea8", alpha=0.10, label="Printed Table I.3 interval")
    plt.axvline(0.162, color="#3b6ea8", linestyle="--", linewidth=1)
    plt.axvline(0.26, color="#a8463b", linestyle="--", linewidth=1)
    plt.title("Appendix I candidate profile for capital-purchase shock scale")
    plt.xlabel(r"$\sigma_{qek}$")
    plt.ylabel("local log posterior")
    plt.legend(loc="best", frameon=False)
    plt.figtext(
        0.01,
        0.01,
        "Candidate one-dimensional profile only; not Appendix I posterior-table replication or paper-error proof.",
        fontsize=8,
    )
    out = FIG / "d444_appendix_i_sigqek_profile.png"
    savefig(out)
    return {
        "figure": out.relative_to(BASE).as_posix(),
        "source": (RUN / "d444_pass6_appendix_i_sigqek_extended_profile.tsv").relative_to(BASE).as_posix(),
        "claim": "Appendix I likelihood-driven sigma_qe_k source-interval tension rendered for reader inspection",
        "nonclaim": "not posterior-table replication and not paper-error proof",
    }


def appendix_i_scale_probe() -> dict[str, object]:
    rows = read_rows(RUN / "d444_pass7_appendix_i_scale_probe.tsv")
    keep = [row for row in rows if row["shock"] in {"e_qe_k", "e_qe_b"}]
    labels = []
    values = []
    colors = []
    for row in keep:
        labels.append(f"{row['parameter_tag']}\n{row['shock']}\n{row['scale_tag'].replace('_', ' ')}")
        values.append(as_float(row, "shock_size"))
        colors.append("#4f8f79" if row["scale_tag"] == "raw_sigma_shock" else "#b47b33")

    plt.figure(figsize=(9.8, 4.8))
    plt.bar(range(len(values)), values, color=colors)
    plt.xticks(range(len(values)), labels, rotation=45, ha="right", fontsize=7)
    plt.ylabel("shock size used in IRF mechanics")
    plt.title("Appendix I raw shock scale versus author peak-scaled shock convention")
    plt.figtext(
        0.01,
        0.01,
        "Scale mechanics only: figure amplitude uses empirical peak scaling, so it is not the same object as the Table I.3 posterior interval.",
        fontsize=8,
    )
    out = FIG / "d444_appendix_i_shock_scale_probe.png"
    savefig(out)
    return {
        "figure": out.relative_to(BASE).as_posix(),
        "source": (RUN / "d444_pass7_appendix_i_scale_probe.tsv").relative_to(BASE).as_posix(),
        "claim": "Appendix I figure-style shock scaling separated from posterior shock-scale interval",
        "nonclaim": "not Figure I.9-I.10 replication",
    }


def appendix_j_endpoint_proxy() -> dict[str, object]:
    rows = read_rows(RUN / "d444_appendix_j_corrected_table_proxy.tsv")
    repaired = [row for row in rows if row["object"] == "D439 official-interval repair"]
    endpoints = ["2008Q2" if "2008q2" in row["endpoint"] else "2008Q3" for row in repaired]
    lprob = [as_float(row, "lprob") for row in repaired]
    gains = [as_float(row, "post_repair_proposal_best_gain") for row in repaired]

    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.8))
    axes[0].bar(endpoints, lprob, color=["#7c6ea8", "#4f8f79"])
    axes[0].set_title("Table-style local objective")
    axes[0].set_ylabel("local log posterior")
    axes[1].bar(endpoints, gains, color=["#7c6ea8", "#4f8f79"])
    axes[1].axhline(0.5, color="#555555", linestyle="--", linewidth=1)
    axes[1].set_title("Remaining proposal-cloud gain")
    axes[1].set_ylabel("best local gain")
    fig.suptitle("Appendix J dual endpoint candidate frontier")
    fig.text(
        0.01,
        0.01,
        "Endpoint proxy only: table captions favor 2008Q2, prose authority favors 2008Q3; no same-endpoint posterior/output route.",
        fontsize=8,
    )
    out = FIG / "d444_appendix_j_endpoint_proxy.png"
    savefig(out)
    return {
        "figure": out.relative_to(BASE).as_posix(),
        "source": (RUN / "d444_appendix_j_corrected_table_proxy.tsv").relative_to(BASE).as_posix(),
        "claim": "Appendix J dual endpoint frontier rendered without forcing a false single endpoint",
        "nonclaim": "not Tables J.4-J.5 or Figures J.11-J.12 replication",
    }


def effect_rows_for_lane(lane: str) -> list[dict[str, str]]:
    rows = read_rows(RUN / "d444_pass8_k_l_linear_counterfactual_effects.tsv")
    variables = {"y", "c", "i", "lev", "qe_all"}
    masks = {
        "official_no_cbl",
        "official_no_cbl_no_qe_b",
        "official_no_cbl_no_qe_b_no_qe_k",
        "official_no_e_r_from_2007q4",
    }
    return [
        row
        for row in rows
        if row["lane"] == lane and row["variable"] in variables and row["counterfactual_mask"] in masks
    ]


def lane_effect_plot(lane: str, output_name: str, title: str) -> dict[str, object]:
    rows = effect_rows_for_lane(lane)
    variables = ["y", "c", "i", "lev", "qe_all"]
    masks = [
        "official_no_cbl",
        "official_no_cbl_no_qe_b",
        "official_no_cbl_no_qe_b_no_qe_k",
        "official_no_e_r_from_2007q4",
    ]
    lookup = {(row["counterfactual_mask"], row["variable"]): as_float(row, "max_abs_effect") for row in rows}

    fig, axes = plt.subplots(2, 2, figsize=(9.2, 6.6), sharey=True)
    for ax, mask in zip(axes.flat, masks):
        vals = [lookup.get((mask, var), float("nan")) for var in variables]
        ax.bar(variables, vals, color="#4f8f79" if lane == "K" else "#7c6ea8")
        ax.set_title(mask.replace("official_", "").replace("_", " "))
        ax.tick_params(axis="x", labelrotation=30)
    axes[0, 0].set_ylabel("max absolute linear effect")
    axes[1, 0].set_ylabel("max absolute linear effect")
    fig.suptitle(title)
    fig.text(
        0.01,
        0.01,
        "Linear official-mask proxy only; not nonlinear/OBC same-object published figure replication.",
        fontsize=8,
    )
    out = FIG / output_name
    savefig(out)
    return {
        "figure": out.relative_to(BASE).as_posix(),
        "source": (RUN / "d444_pass8_k_l_linear_counterfactual_effects.tsv").relative_to(BASE).as_posix(),
        "claim": f"Appendix {lane} linear official-mask candidate effects rendered for reader inspection",
        "nonclaim": "not nonlinear/OBC or published-figure replication",
    }


def closure_audit() -> list[dict[str, object]]:
    frontier = (BASE / "d444_node_frontier.md").read_text(encoding="utf-8")
    disallowed = []
    for line in frontier.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or stripped.startswith("| node") or stripped.startswith("| ---"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 3:
            continue
        node, _lane, status = cells[:3]
        if status in {"open", "running"} or status.startswith("still_live"):
            disallowed.append((node, status))
    return [
        {
            "check": "frontier_has_no_raw_open_running_or_still_live_nodes",
            "status": "PASS" if not disallowed else "FAIL",
            "evidence": "; ".join(f"{node}:{status}" for node, status in disallowed) if disallowed else "no raw live frontier rows",
            "nonclaim": "does not close overall BGS project",
        },
        {
            "check": "report_snapshot_exists",
            "status": "PASS"
            if (BASE.parents[3] / "thesis_snapshots/bgs_d444_appendix_i_l_frontier_update_2026_07_06/bgs_human_derivation_monograph_d444.tex").exists()
            else "FAIL",
            "evidence": "D444 report snapshot TeX checked",
            "nonclaim": "TeX existence is not PDF build success",
        },
    ]


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    manifest = [
        appendix_i_profile(),
        appendix_i_scale_probe(),
        appendix_j_endpoint_proxy(),
        lane_effect_plot("K", "d444_appendix_k_linear_proxy_effects.png", "Appendix K linear official-mask proxy effects"),
        lane_effect_plot("L", "d444_appendix_l_linear_proxy_effects.png", "Appendix L linear official-mask proxy effects"),
    ]
    write_tsv(RUN / "d444_pass10_visual_manifest.tsv", manifest, ["figure", "source", "claim", "nonclaim"])
    write_tsv(RUN / "d444_pass10_closure_audit.tsv", closure_audit(), ["check", "status", "evidence", "nonclaim"])

    with (BASE / "d444_heartbeat_ledger.md").open("a", encoding="utf-8") as handle:
        handle.write(
            "\n\n## 2026-07-06 Pass 10\n\n"
            "- Rendered reader-facing Appendix I--L candidate-output figures from existing D444 evidence.\n"
            "- Wrote visual manifest and closure audit.\n"
            "- Goal status: active until the report PDF is rebuilt and the no-overclaim audit passes.\n"
        )

    print("D444_PASS10_READER_FACING_VISUALS_WRITTEN")
    for row in manifest:
        print(row["figure"])


if __name__ == "__main__":
    main()
