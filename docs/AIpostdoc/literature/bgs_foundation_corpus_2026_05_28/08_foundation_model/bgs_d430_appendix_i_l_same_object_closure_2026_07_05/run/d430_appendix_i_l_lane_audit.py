#!/usr/bin/env python3
"""Audit Appendix I--L same-object route evidence for D430."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = CORPUS / "08_foundation_model"
D430 = MODEL / "bgs_d430_appendix_i_l_same_object_closure_2026_07_05"
RUN = D430 / "run"


SOURCES = {
    "d304_matrix": MODEL
    / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_constructibility_matrix.tsv",
    "d304_delta": MODEL
    / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_source_to_code_delta_matrix.tsv",
    "d351_result": MODEL
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/d351_phase_result.md",
    "d351_summary": MODEL
    / "bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/run/d351_appendix_j_late_stage_summary.tsv",
    "d377_certificate": MODEL
    / "bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03/appendix_k_geometry_blocker_certificate_d375_d376.md",
    "d389_certificate": MODEL
    / "bgs_d389_appendix_i_l_same_object_route_consolidation_2026_07_03/d389_appendix_i_l_same_object_route_consolidation_certificate.md",
    "d419_result": MODEL
    / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/d419_phase_result.md",
    "d419_blocker": MODEL
    / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/run/d419_appendix_l_blocker_certificate.tsv",
    "report_tex": ROOT
    / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex",
}


LANES = {
    "Appendix I": {
        "required_terms": ["endogenous", "phi_qeb", "phi_qek"],
        "artifact_terms": ["appendix_i", "endogenous_qe", "phi_qeb", "phi_qek"],
        "known_status": "partial_constructibility_with_posterior_output_blocker",
    },
    "Appendix J": {
        "required_terms": ["pre-crisis", "1983q1", "2008q2", "2008q3"],
        "artifact_terms": ["appendix_j", "1983q1", "2008q2", "2008q3"],
        "known_status": "partial_constructibility_pre_sampler_blocked",
    },
    "Appendix K": {
        "required_terms": ["extended", "1983q1", "2019q4"],
        "artifact_terms": ["appendix_k", "extended", "2019q4"],
        "known_status": "runnable_geometry_blocker_certificate",
    },
    "Appendix L": {
        "required_terms": ["borrow", "private", "loan", "chi"],
        "artifact_terms": ["appendix_l", "borrow", "private", "loan", "chi"],
        "known_status": "finite_approximation_public_contract_omission_blocker",
    },
}

LANE_REQUIREMENTS = {
    "Appendix I": {
        "published_objects": "Tables I.2--I.3, Figure I.9, Figure I.10",
        "model_variant": "endogenous-QE model with phi_qeb/phi_qek estimated",
        "sample_window": "main benchmark sample",
        "posterior_object": "same-variant endogenous-QE posterior draws/mode",
        "extraction_output": "same-variant table generator, no-QE counterfactual, and endogenous asset-purchase decomposition",
    },
    "Appendix J": {
        "published_objects": "Tables J.4--J.5, Figures J.11--J.12",
        "model_variant": "pre-crisis no-balance-sheet-shock/no-lambda_cbl model",
        "sample_window": "1983Q1--2008Q2 or 1983Q1--2008Q3, preserving source ambiguity",
        "posterior_object": "same-endpoint pre-crisis posterior draws/mode",
        "extraction_output": "same-endpoint table and QE-purchase IRF generators",
    },
    "Appendix K": {
        "published_objects": "Tables K.6--K.7, Figures K.13--K.15",
        "model_variant": "extended-sample benchmark model",
        "sample_window": "1983Q1--2019Q4",
        "posterior_object": "same-variant extended-sample posterior draws/mode",
        "extraction_output": "same-variant table, no-QE counterfactual, and prior/posterior IRF generators",
    },
    "Appendix L": {
        "published_objects": "Table L.8, Figures L.16--L.17",
        "model_variant": "borrower-household/private-loan model with chi and private-loan premium",
        "sample_window": "Appendix L borrower-model estimation sample",
        "posterior_object": "same-variant borrower-model posterior draws/mode",
        "extraction_output": "same-variant Table L.8 and borrower-model no-QE counterfactual generators",
    },
}


POSTERIOR_MARKERS = (
    "posterior",
    "sampler",
    "chain",
    "draw",
    "mode",
    "cov",
    "metropolis",
)
OUTPUT_MARKERS = ("figure", "table", "irf", "decomp", "counterfactual", "output")
POSTERIOR_EXTENSIONS = {".h5", ".hdf5", ".mat", ".npz", ".npy"}
OUTPUT_EXTENSIONS = {".pdf", ".png", ".csv", ".tsv", ".json"}
PUBLIC_ARTIFACT_TOKENS = ("03_code_and_replication_sources", "00_seed_papers", "02_citation_closure")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def text(path: Path) -> str:
    return path.read_text(errors="replace")


def existing_sources() -> dict[str, bool]:
    return {name: path.exists() for name, path in SOURCES.items()}


def corpus_files() -> list[Path]:
    return [p for p in MODEL.rglob("*") if p.is_file()]


def lane_file_hits(lane: str, files: list[Path]) -> dict[str, list[str]]:
    terms = LANES[lane]["artifact_terms"]
    lane_hits: list[Path] = []
    posterior_hits: list[Path] = []
    output_hits: list[Path] = []
    candidate_diagnostic_hits: list[Path] = []
    public_same_object_candidates: list[Path] = []
    for path in files:
        low = str(path.relative_to(ROOT)).lower()
        if any(term in low for term in terms):
            lane_hits.append(path)
            if path.suffix.lower() in POSTERIOR_EXTENSIONS and any(
                marker in low for marker in POSTERIOR_MARKERS
            ):
                posterior_hits.append(path)
            if path.suffix.lower() in OUTPUT_EXTENSIONS and any(
                marker in low for marker in OUTPUT_MARKERS
            ):
                output_hits.append(path)
            if path.suffix.lower() in {".json", ".npz", ".tsv"} and any(
                token in low for token in ("candidate", "profile", "cloud", "curvature", "preflight")
            ):
                candidate_diagnostic_hits.append(path)
            if any(token in low for token in PUBLIC_ARTIFACT_TOKENS) and any(
                token in low for token in terms
            ):
                public_same_object_candidates.append(path)
    return {
        "lane_hits": [str(p.relative_to(ROOT)) for p in lane_hits[:40]],
        "posterior_hits": [str(p.relative_to(ROOT)) for p in posterior_hits[:40]],
        "output_hits": [str(p.relative_to(ROOT)) for p in output_hits[:40]],
        "candidate_diagnostic_hits": [
            str(p.relative_to(ROOT)) for p in candidate_diagnostic_hits[:40]
        ],
        "public_same_object_candidates": [
            str(p.relative_to(ROOT)) for p in public_same_object_candidates[:40]
        ],
    }


def classify_lane(lane: str, d304_rows: list[dict[str, str]], hits: dict[str, list[str]]) -> dict[str, str]:
    rows = [r for r in d304_rows if r.get("appendix_object", "").startswith(lane)]
    posterior_blocked = any("blocked" in r.get("posterior_route", "").lower() for r in rows)
    output_blocked = any("blocked" in r.get("published_output_route", "").lower() for r in rows)
    has_posterior_named_files = bool(hits["posterior_hits"])
    has_output_named_files = bool(hits["output_hits"])
    has_public_same_object_candidates = bool(hits["public_same_object_candidates"])

    if not posterior_blocked and not output_blocked and has_posterior_named_files and has_output_named_files:
        classification = "same_object_replicated_candidate_requires_manual_confirmation"
        next_action = "manual_verify_model_sample_posterior_extraction_output_identity"
    elif lane == "Appendix K":
        classification = "true_blocker_candidate_geometry_nonidentification"
        next_action = "integrate_geometry_certificate_and_do_not_run_blind_sampler"
    elif lane == "Appendix L":
        classification = "true_blocker_candidate_public_source_contract_omissions"
        next_action = "integrate_four_omission_certificate_and avoid same-object posterior claim"
    elif lane == "Appendix J":
        classification = "same_object_route_constructible_next_pre_sampler"
        next_action = "bounded_covariance_mode_readiness_audit_from_d351_candidates_if_not_already_exhausted"
    else:
        classification = "same_object_route_constructible_next_posterior_output_blocked"
        next_action = "bounded_source_root_projected_mode_covariance_audit_only_if_same_variant_posterior_route_can_be specified"

    blocked_objects = "; ".join(r.get("appendix_object", "") for r in rows)
    blockers = []
    if posterior_blocked:
        blockers.append("posterior_or_sampler_route_absent_in_d304")
    if output_blocked:
        blockers.append("published_output_route_absent_in_d304")
    if not has_posterior_named_files:
        blockers.append("no_lane_named_posterior_files_found_by_d430_filename_audit")
    if not has_output_named_files:
        blockers.append("no_lane_named_output_files_found_by_d430_filename_audit")
    if not has_public_same_object_candidates:
        blockers.append("no_public_source_same_object_lane_artifacts_found_by_d430")

    return {
        "lane": lane,
        "published_objects": LANE_REQUIREMENTS[lane]["published_objects"],
        "required_model_variant": LANE_REQUIREMENTS[lane]["model_variant"],
        "required_sample_window": LANE_REQUIREMENTS[lane]["sample_window"],
        "required_posterior_object": LANE_REQUIREMENTS[lane]["posterior_object"],
        "required_extraction_output": LANE_REQUIREMENTS[lane]["extraction_output"],
        "known_status": LANES[lane]["known_status"],
        "d304_objects": blocked_objects,
        "classification": classification,
        "blockers": "; ".join(blockers) if blockers else "none_from_route_audit",
        "posterior_hit_count": str(len(hits["posterior_hits"])),
        "output_hit_count": str(len(hits["output_hits"])),
        "candidate_diagnostic_hit_count": str(len(hits["candidate_diagnostic_hits"])),
        "public_same_object_candidate_count": str(len(hits["public_same_object_candidates"])),
        "lane_hit_count": str(len(hits["lane_hits"])),
        "next_action": next_action,
    }


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    source_status = existing_sources()
    d304_rows = read_tsv(SOURCES["d304_matrix"])
    files = corpus_files()

    lane_rows = []
    hit_payload = {}
    for lane in LANES:
        hits = lane_file_hits(lane, files)
        hit_payload[lane] = hits
        lane_rows.append(classify_lane(lane, d304_rows, hits))

    with (RUN / "d430_lane_classification.tsv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(lane_rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(lane_rows)

    with (RUN / "d430_lane_file_hits.json").open("w") as f:
        json.dump(hit_payload, f, indent=2, sort_keys=True)

    with (RUN / "d430_source_presence.json").open("w") as f:
        json.dump({k: {"exists": v, "path": str(SOURCES[k].relative_to(ROOT))} for k, v in source_status.items()}, f, indent=2, sort_keys=True)

    report = text(SOURCES["report_tex"])
    report_terms = {
        lane: {term: (term.lower() in report.lower()) for term in LANES[lane]["required_terms"]}
        for lane in LANES
    }
    with (RUN / "d430_report_term_presence.json").open("w") as f:
        json.dump(report_terms, f, indent=2, sort_keys=True)

    all_sources_present = all(source_status.values())
    print(f"D430 source files present: {all_sources_present}")
    for row in lane_rows:
        print(
            f"{row['lane']}: {row['classification']} "
            f"posterior_hits={row['posterior_hit_count']} output_hits={row['output_hit_count']}"
        )


if __name__ == "__main__":
    main()
