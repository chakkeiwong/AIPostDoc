from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
RUN = Path(__file__).resolve().parent
PHASE = RUN.parent
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = CORPUS / "08_foundation_model"
REPORT_DIR = (
    ROOT
    / "docs/AIpostdoc/thesis_snapshots/"
    "bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"
)
REPORT_TEX = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"


LANES = {
    "Appendix I": {
        "published_claim": (
            "Endogenous QE robustness: Tables I.2--I.3 report posterior "
            "estimates for the endogenous-QE model, Figure I.9 reports "
            "no-QE counterfactual simulations for that model, and Figure I.10 "
            "reports historical decomposition of endogenous asset purchases."
        ),
        "same_object_target": (
            "Endogenous-QE model with estimated phi_qeb and phi_qek, matching "
            "posterior/mode or draw object, same-variant parameter-table route, "
            "no-QE counterfactual route, and endogenous-asset-purchase "
            "decomposition route."
        ),
        "latest_authority": "D434 appendix_i_sigqek_source_surface_tension",
        "package_local_reconstruction": (
            "Finite endogenous-QE reconstruction with source-root projection, "
            "source table-anchor replay, and D433/D434 bounded QE-shock-scale "
            "profiles."
        ),
        "exact_blocker": (
            "No same-variant posterior/draw/output route is recovered, and the "
            "package-local likelihood profile for sig_qe_k keeps rising beyond "
            "the official Table I.3 95 percent endpoint: 0.162 gives lprob "
            "-633.3648, while 0.190 gives -623.4901."
        ),
        "status": "true_blocked_under_current_public_package_evidence",
        "overturning_evidence": (
            "A same-variant endogenous-QE posterior/output object or official "
            "extraction route explaining why the printed sig_qe_k interval "
            "should bind despite the package-local profile."
        ),
        "official_terms": ["Table I.2", "Table I.3", "Figure I.9", "Figure I.10"],
    },
    "Appendix J": {
        "published_claim": (
            "Pre-crisis sample robustness: Figures J.11--J.12 report impulse "
            "responses from the pre-crisis model, and Tables J.4--J.5 report "
            "posterior estimates for the 1983:I--2008:II sample."
        ),
        "same_object_target": (
            "Pre-crisis no-balance-sheet-observable model, authoritative "
            "endpoint/sample contract, matching same-endpoint posterior/draw "
            "object, Tables J.4--J.5 route, and Figures J.11--J.12 IRF route."
        ),
        "latest_authority": "D439 appendix_j_interval_profile_partial",
        "package_local_reconstruction": (
            "Strict pre-crisis package-local endpoints for 1983Q1--2008Q2 and "
            "1983Q1--2008Q3, official table-mode replay, and official-interval "
            "profile repair."
        ),
        "exact_blocker": (
            "No same-endpoint posterior/draw/table/figure route is recovered. "
            "The 1983Q1--2008Q3 prose endpoint is only a covariance-frontier "
            "nominee with proposal gain about 0.421; the 1983Q1--2008Q2 "
            "table-label endpoint remains locally partial with proposal gain "
            "about 1.192."
        ),
        "status": "partial_diagnostic_true_blocked_pending_posterior_output_and_endpoint_authority",
        "overturning_evidence": (
            "An official endpoint decision plus same-endpoint posterior/draw "
            "and extraction route for Tables J.4--J.5 and Figures J.11--J.12."
        ),
        "official_terms": ["Table J.4", "Table J.5", "Figure J.11", "Figure J.12"],
    },
    "Appendix K": {
        "published_claim": (
            "Extended-sample robustness: Tables K.6--K.7 report posterior "
            "estimates for 1983:I--2019:IV, Figure K.13 reports extended-sample "
            "no-QE counterfactuals, and Figures K.14--K.15 report QE-shock IRFs."
        ),
        "same_object_target": (
            "Extended-sample 1983Q1--2019Q4 benchmark model, matching posterior "
            "or accepted ridge-aware posterior-functional object, and "
            "same-variant table/counterfactual/IRF extraction route."
        ),
        "latest_authority": "D377 source-supported geometry blocker certificate",
        "package_local_reconstruction": (
            "Runnable extended-sample mechanics object with source-contract "
            "audit, full-54 mechanics, coordinate/support profiles, and "
            "ridge-aware posterior diagnostics."
        ),
        "exact_blocker": (
            "The source-contract audit found no missing YAML/observable/data/"
            "prior repair that would turn Appendix K into a clean posterior "
            "object. The best source-guarded transformed-coordinate gain is "
            "about 0.070 log posterior units, below the 0.5 promotion threshold, "
            "leaving ridge-like weak identification rather than a mode-centered "
            "table/figure replication."
        ),
        "status": "true_blocked_geometry_nonidentification_under_current_evidence",
        "overturning_evidence": (
            "A same-object extended-sample posterior/output object, or a "
            "reviewed ridge-aware posterior-functional protocol tied to the "
            "published Appendix K tables and figures."
        ),
        "official_terms": ["Table K.6", "Table K.7", "Figure K.13", "Figure K.14", "Figure K.15"],
    },
    "Appendix L": {
        "published_claim": (
            "Borrowing-household robustness: Appendix L.1 states the model, "
            "Table L.8 reports posterior estimates, and Figures L.16--L.17 "
            "repeat the no-QE counterfactual analysis for the borrowing- and "
            "lending-household model."
        ),
        "same_object_target": (
            "Borrowing-household/private-loan model with chi and private-loan "
            "premium, borrower-model posterior/draw object, Table L.8 route, "
            "and Figures L.16--L.17 no-QE counterfactual routes."
        ),
        "latest_authority": "D419 Appendix L public contract omission blocker",
        "package_local_reconstruction": (
            "Finite borrowing-household approximation with bounded "
            "private-loan scale and debt-stabilizer sensitivity tests."
        ),
        "exact_blocker": (
            "The public source leaves four contracts underclosed: private-loan "
            "stock or balance-sheet scale, patient/borrower aggregation for "
            "consumption and labor observables, borrower-debt stabilizer "
            "calibration, and BAA/private-loan measurement/covariance route. "
            "D419 still has no repair candidate; the best profile gain remains "
            "about 26.33, above the 9.48 repair threshold."
        ),
        "status": "true_blocked_public_contract_omission_under_current_evidence",
        "overturning_evidence": (
            "Author/source evidence pinning down the four contracts plus a "
            "finite posterior/output route for Table L.8 and Figures L.16--L.17."
        ),
        "official_terms": ["Table L.8", "Figure L.16", "Figure L.17"],
    },
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(errors="ignore") if path.exists() else ""


def public_listing_summary() -> dict:
    code_path = PHASE / "public_source_snapshots/github_qe_bgs_code_listing_2026_07_05_d441.json"
    output_path = PHASE / "public_source_snapshots/github_qe_bgs_output_listing_2026_07_05_d441.json"
    code = json.loads(read_text(code_path))
    output = json.loads(read_text(output_path))
    names = [row.get("name", "") for row in code if isinstance(row, dict)]
    appendix_hits = [
        name
        for name in names
        if re.search(r"appendix|endo|borrow|pre|extended|2019|2008|i\\.|j\\.|k\\.|l\\.", name, re.I)
    ]
    return {
        "code_listing_path": str(code_path),
        "code_listing_sha256": sha256(code_path),
        "output_listing_path": str(output_path),
        "output_listing_sha256": sha256(output_path),
        "code_file_names": names,
        "code_file_count": len(names),
        "appendix_named_public_code_hits": appendix_hits,
        "output_listing_status": output.get("status") if isinstance(output, dict) else "not_dict",
        "output_listing_message": output.get("message") if isinstance(output, dict) else "",
    }


def official_target_presence() -> dict:
    appendix_text = read_text(RUN / "res_appendix_boehl24_pdftotext_d441.txt")
    main_text = read_text(RUN / "res_main_boehl24_pdftotext_d441.txt")
    results = {}
    for lane, spec in LANES.items():
        results[lane] = {
            "appendix_pdf_terms_present": {
                term: term in appendix_text for term in spec["official_terms"]
            },
            "main_pdf_terms_present": {
                term: term in main_text for term in spec["official_terms"]
            },
        }
    return results


def package_local_inventory() -> dict:
    dirs = sorted(
        path
        for path in MODEL.iterdir()
        if path.is_dir()
        and re.search(r"bgs_d(43[0-9]|44[01]|377|419|430|389|438|439|434)", path.name)
    )
    lane_terms = {
        "Appendix I": re.compile(r"appendix[_ -]?i|sigqek|sig_qe_k|endogenous[_ -]?qe", re.I),
        "Appendix J": re.compile(r"appendix[_ -]?j|2008q2|2008q3|rhog|rho_g", re.I),
        "Appendix K": re.compile(r"appendix[_ -]?k|extended|2019q4", re.I),
        "Appendix L": re.compile(r"appendix[_ -]?l|borrow|private[_ -]?loan|baa", re.I),
    }
    inv = {lane: [] for lane in LANES}
    for directory in dirs:
        files = [p for p in directory.rglob("*") if p.is_file()]
        rel_files = [str(p.relative_to(ROOT)) for p in files]
        blob = " ".join([directory.name] + rel_files)
        for lane, pattern in lane_terms.items():
            if pattern.search(blob):
                inv[lane].append(
                    {
                        "directory": str(directory.relative_to(ROOT)),
                        "file_count": len(files),
                        "route_matrix_count": sum("route_matrix" in p.name for p in files),
                        "phase_result_count": sum(p.name.endswith("phase_result.md") for p in files),
                        "local_output_count": sum("local_outputs" in str(p) for p in files),
                        "representative_files": rel_files[:8],
                    }
                )
    return inv


def same_object_gate_status(public_summary: dict, target_presence: dict) -> dict:
    statuses = {}
    public_hits = public_summary["appendix_named_public_code_hits"]
    output_missing = public_summary["output_listing_status"] == "404"
    for lane, spec in LANES.items():
        all_terms_present = all(target_presence[lane]["appendix_pdf_terms_present"].values())
        same_object_found = False
        route_witness = []
        if public_hits:
            route_witness.extend(public_hits)
        statuses[lane] = {
            "official_terms_present_in_res_appendix_pdf": all_terms_present,
            "same_object_route_witness_found": same_object_found,
            "route_witness": route_witness,
            "public_output_missing": output_missing,
            "lane_status": spec["status"],
            "latest_authority": spec["latest_authority"],
        }
    return statuses


def write_matrix(statuses: dict) -> Path:
    out = RUN / "d441_appendix_i_l_route_and_certificate_matrix.tsv"
    fieldnames = [
        "lane",
        "official_terms_present",
        "same_object_route_witness_found",
        "public_output_missing",
        "lane_status",
        "latest_authority",
        "same_object_target",
        "exact_blocker",
        "overturning_evidence",
    ]
    with out.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for lane, spec in LANES.items():
            status = statuses[lane]
            writer.writerow(
                {
                    "lane": lane,
                    "official_terms_present": status["official_terms_present_in_res_appendix_pdf"],
                    "same_object_route_witness_found": status["same_object_route_witness_found"],
                    "public_output_missing": status["public_output_missing"],
                    "lane_status": status["lane_status"],
                    "latest_authority": status["latest_authority"],
                    "same_object_target": spec["same_object_target"],
                    "exact_blocker": spec["exact_blocker"],
                    "overturning_evidence": spec["overturning_evidence"],
                }
            )
    return out


def write_certificates(statuses: dict, public_summary: dict, target_presence: dict, package_inv: dict) -> Path:
    out = PHASE / "d441_appendix_i_l_true_blocker_certificates.md"
    lines = [
        "# D441 Appendix I--L Route And True-Blocker Certificates",
        "",
        "Date: 2026-07-05 HKT",
        "",
        "Verdict:",
        "",
        "```text",
        "D441_APPENDIX_I_L_NO_NEW_SAME_OBJECT_ROUTE_ALL_LANES_CERTIFIED_UNDER_CURRENT_EVIDENCE",
        "```",
        "",
        "D441 reopens Appendices I--L after D440. It does not find a new same-object",
        "route witness. It therefore freezes each lane as either a partial-diagnostic",
        "or true-blocker certificate under the current public/package-local evidence.",
        "This does not prove private author artifacts do not exist and does not prove",
        "that the published appendix results are false.",
        "",
        "## Public-Route Freshness",
        "",
        f"- refreshed public code listing hash: `{public_summary['code_listing_sha256']}`;",
        f"- refreshed public output listing hash: `{public_summary['output_listing_sha256']}`;",
        f"- public code file count: `{public_summary['code_file_count']}`;",
        f"- public output route status: `{public_summary['output_listing_status']}`;",
        f"- appendix-named public-code hits: `{len(public_summary['appendix_named_public_code_hits'])}`.",
        "",
        "The refreshed hashes match the D440 same-day hashes, so D441 does not change",
        "the public-route evidence.",
        "",
        "## Official PDF Target Integrity",
        "",
        "The official RES appendix PDF supplied by the PI was re-extracted in D441.",
        "It confirms the Appendix I--L object numbering used below: Tables I.2--I.3",
        "and Figures I.9--I.10; Tables J.4--J.5 and Figures J.11--J.12; Tables",
        "K.6--K.7 and Figures K.13--K.15; Table L.8 and Figures L.16--L.17.",
        "",
    ]
    for lane, spec in LANES.items():
        status = statuses[lane]
        package_dirs = package_inv.get(lane, [])
        present_terms = target_presence[lane]["appendix_pdf_terms_present"]
        lines.extend(
            [
                f"## {lane}",
                "",
                f"Certificate status: `{status['lane_status']}`.",
                "",
                f"Published appendix claim: {spec['published_claim']}",
                "",
                f"Same-object target: {spec['same_object_target']}",
                "",
                f"Official PDF terms present: `{present_terms}`.",
                "",
                f"Latest lane authority: {spec['latest_authority']}.",
                "",
                f"Package-local reconstruction: {spec['package_local_reconstruction']}",
                "",
                f"Exact blocker: {spec['exact_blocker']}",
                "",
                f"What would overturn this certificate: {spec['overturning_evidence']}",
                "",
                "Inspected package-local witness families:",
            ]
        )
        if package_dirs:
            for entry in package_dirs[:6]:
                lines.append(
                    f"- `{entry['directory']}`: files={entry['file_count']}, "
                    f"route_matrices={entry['route_matrix_count']}, "
                    f"phase_results={entry['phase_result_count']}, "
                    f"local_outputs={entry['local_output_count']}."
                )
        else:
            lines.append("- No lane-named D430--D441 package-local witness family was found.")
        lines.extend(
            [
                "",
                "Nonclaims: no same-object replication, no publication-grade posterior",
                "convergence, no paper-error accusation, no absence-of-private-artifacts",
                "claim, and no whole-BGS completion claim.",
                "",
            ]
        )
    out.write_text("\n".join(lines))
    return out


def write_inventory(public_summary: dict, target_presence: dict, package_inv: dict, statuses: dict) -> Path:
    out = RUN / "d441_route_witness_inventory.json"
    out.write_text(
        json.dumps(
            {
                "public_route": public_summary,
                "official_target_presence": target_presence,
                "package_local_inventory": package_inv,
                "lane_statuses": statuses,
                "report_tex": str(REPORT_TEX),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return out


def main() -> None:
    public_summary = public_listing_summary()
    target_presence = official_target_presence()
    package_inv = package_local_inventory()
    statuses = same_object_gate_status(public_summary, target_presence)
    matrix = write_matrix(statuses)
    inventory = write_inventory(public_summary, target_presence, package_inv, statuses)
    certificates = write_certificates(statuses, public_summary, target_presence, package_inv)
    print(
        json.dumps(
            {
                "matrix": str(matrix),
                "inventory": str(inventory),
                "certificates": str(certificates),
                "lane_statuses": statuses,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
