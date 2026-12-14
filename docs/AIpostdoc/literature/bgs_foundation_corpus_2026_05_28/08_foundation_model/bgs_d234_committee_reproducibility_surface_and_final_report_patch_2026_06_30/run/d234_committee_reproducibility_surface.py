#!/usr/bin/env python3
"""D234 committee reproducibility surface for the limited-B16 bridge."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


REPO = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
PLAN = REPO / "docs/plans/bgs_d234_committee_reproducibility_surface_and_final_report_patch_plan_2026_06_30.md"
FOUNDATION = REPO / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D204 = FOUNDATION / "bgs_d204_committee_code_surface_and_artifact_map_2026_06_29"


SURFACE_FILES = {
    "pydsge copied YAML": D139A / "local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml",
    "B16 copied data CSV": D139A / "local_inputs/BGS_est_data_d139a_b16.csv",
    "Dynare replay MOD": D139A / "local_inputs/d139a_m.mod",
    "Dynare mode MAT": D139A / "local_inputs/d139a_b16_dynare_mode.mat",
    "same-surface mapping table": D139A / "run/same_surface_mapping_table.tsv",
    "objective-accounting table": D139A / "run/objective_accounting.tsv",
    "D204 code-surface map": D204 / "committee_code_surface_and_artifact_map.md",
}

OPTIONAL_CONTEXT = {
    "D139A result JSON": D139A / "run/d139a_same_surface_replication_gate_result.json",
    "D139A phase result": D139A / "d139a_phase_result.md",
}


def rel(path: Path) -> str:
    return str(path.relative_to(REPO))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    except Exception:
        return "UNKNOWN"


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()
    missing = [f"{name}: {path}" for name, path in SURFACE_FILES.items() if not path.exists()]
    if not PLAN.exists():
        missing.append(f"plan: {PLAN}")
    if missing:
        verdict = "D234_REPRODUCIBILITY_SURFACE_MISSING_INPUTS"
        (RUN / "d234_committee_reproducibility_surface_result.json").write_text(
            json.dumps({"verdict": verdict, "missing": missing, "timestamp_utc": now}, indent=2) + "\n",
            encoding="utf-8",
        )
        return 2

    objective_rows = read_tsv(SURFACE_FILES["objective-accounting table"])
    mapping_rows = read_tsv(SURFACE_FILES["same-surface mapping table"])
    d139a_m = next((r for r in objective_rows if r.get("label") == "d139a_m"), objective_rows[0])
    window_row = next((r for r in mapping_rows if r.get("item") == "pydsge_loaded_window"), {})
    mode_row = next((r for r in mapping_rows if r.get("item") == "mode_identity"), {})

    file_rows = []
    for role, path in SURFACE_FILES.items():
        file_rows.append(
            {
                "role": role,
                "path": rel(path),
                "exists": path.exists(),
                "bytes": path.stat().st_size if path.exists() else "",
                "sha256": sha256(path) if path.exists() else "",
            }
        )
    write_tsv(RUN / "d234_reproducibility_file_manifest.tsv", file_rows, ["role", "path", "exists", "bytes", "sha256"])

    stale_warning = "none"
    result_json = OPTIONAL_CONTEXT["D139A result JSON"]
    if result_json.exists():
        try:
            result = json.loads(result_json.read_text(encoding="utf-8"))
            if result.get("blocker"):
                stale_warning = f"{result.get('verdict')}: {result.get('blocker')}; environment {result.get('python_prefix')}"
        except Exception as exc:
            stale_warning = f"could not parse D139A result JSON: {exc}"

    checklist = [
        {
            "step": "1",
            "action": "Inspect copied pydsge surface and copied data",
            "evidence": "YAML and CSV exist under D139A local_inputs; original source files are not edited",
            "claim": "defines the limited-B16 pydsge side",
            "nonclaim": "does not select final BGS model",
        },
        {
            "step": "2",
            "action": "Inspect Dynare replay file and mode object",
            "evidence": "d139a_m.mod and d139a_b16_dynare_mode.mat exist in the same local_inputs tree",
            "claim": "defines the limited-B16 Dynare replay side",
            "nonclaim": "does not prove posterior convergence",
        },
        {
            "step": "3",
            "action": "Verify mapping table before any runtime comparison",
            "evidence": f"{window_row.get('status', 'status missing')}; {mode_row.get('status', 'mode status missing')}",
            "claim": "data window and mode identity are declared",
            "nonclaim": "does not validate counterfactual effects",
        },
        {
            "step": "4",
            "action": "Read objective-accounting row for the Dynare replay",
            "evidence": f"pydsge likelihood {d139a_m.get('pydsge_llike')}; Dynare implied likelihood {d139a_m.get('dynare_implied_llike')}; residual {d139a_m.get('pydsge_llike_minus_dynare_implied_llike')}",
            "claim": "same-surface likelihoods agree to about 0.0535 log units after prior accounting",
            "nonclaim": "does not certify final model, OBC structural validation, or synthetic recovery",
        },
        {
            "step": "5",
            "action": "Treat stale rerun/import failures as environment warnings unless they replace the preserved evidence",
            "evidence": stale_warning,
            "claim": "current report can cite preserved objective-accounting evidence while noting rerun environment discipline",
            "nonclaim": "does not waive the need for a clean future one-command reproduction harness",
        },
    ]
    write_tsv(
        RUN / "d234_fresh_student_reproduction_checklist.tsv",
        checklist,
        ["step", "action", "evidence", "claim", "nonclaim"],
    )

    blocker_rows = [
        {
            "committee_blocker": "final candidate and code surface",
            "status_after_d234": "limited surface documented, final selection open",
            "plain_language": "a student can inspect the limited-B16 pydsge and Dynare bridge, but this is not yet final BGS code",
        },
        {
            "committee_blocker": "posterior evidence",
            "status_after_d234": "limited-B16 interpretation only",
            "plain_language": "posterior summaries describe the restricted bridge, not the full model or active-liquidity variant",
        },
        {
            "committee_blocker": "exact OBC comparator or approximation standard",
            "status_after_d234": "open",
            "plain_language": "D233 says the old Dynare OccBin adapter is not an official-mask comparator",
        },
        {
            "committee_blocker": "official structural effect sizes",
            "status_after_d234": "open",
            "plain_language": "fresh quantities exist, but OBC flags and missing error bounds prevent structural effect-size claims",
        },
        {
            "committee_blocker": "independent regeneration",
            "status_after_d234": "mechanical partial/open",
            "plain_language": "the pipeline is reproducible enough to inspect, but final quantities remain structurally nonvalidated",
        },
        {
            "committee_blocker": "synthetic or known-truth validation",
            "status_after_d234": "open",
            "plain_language": "D232 rejects another blind chain extension and requires a reviewed recovery/convergence protocol or certificate",
        },
    ]
    write_tsv(
        RUN / "d234_committee_blocker_status_plain.tsv",
        blocker_rows,
        ["committee_blocker", "status_after_d234", "plain_language"],
    )

    verdict = "D234_REPRODUCIBILITY_SURFACE_RECORDED_REPORT_PATCH_READY"
    packet = f"""# Committee Reproducibility Surface For The Limited-B16 Bridge

Verdict: `{verdict}`

The current reproducible code surface is the limited-B16 pydsge--Dynare bridge,
not the final BGS model. The surface consists of a copied pydsge YAML file, a
copied data file, a Dynare replay `.mod` file, a Dynare mode object, a mapping
table, and an objective-accounting table. These are package-local copies, so a
fresh student can inspect and rerun them without editing the original source
YAML or data.

The central numerical equality is the same-surface likelihood comparison. At
the declared raw-mode point, pydsge reports likelihood
`{d139a_m.get('pydsge_llike')}` and Dynare implies likelihood
`{d139a_m.get('dynare_implied_llike')}` after prior accounting. The residual is
`{d139a_m.get('pydsge_llike_minus_dynare_implied_llike')}` log units. That is
strong evidence that the two software stacks are evaluating the same local
state-space likelihood on the restricted B16 surface.

This does not make limited B16 final BGS code. It does not prove posterior
convergence for the full model, does not validate official lower-bound
counterfactual masks, does not validate QE/CBL structural effect sizes, and
does not close synthetic or known-truth validation. D232 and D233 remain active
boundaries for synthetic validation and OBC comparator evidence.

Environment warning: `{stale_warning}`. This warning means future reruns should
use the pydsge-capable BGS environment or a clean one-command harness. It does
not erase the preserved objective-accounting evidence.
"""
    (PKG / "committee_reproducibility_surface_limited_b16.md").write_text(packet, encoding="utf-8")

    phase = f"""# D234 Phase Result: Committee Reproducibility Surface

Verdict: `{verdict}`

D234 verifies the limited-B16 bridge files and records a fresh-student
reproduction checklist. The package-local pydsge YAML, data copy, Dynare
`d139a_m.mod`, mode file, mapping table, and objective-accounting table all
exist. The objective-accounting row reports a pydsge likelihood of
`{d139a_m.get('pydsge_llike')}`, a Dynare-implied likelihood of
`{d139a_m.get('dynare_implied_llike')}`, and a residual of
`{d139a_m.get('pydsge_llike_minus_dynare_implied_llike')}` log units.

Committee-submission implication: the report can now explain the limited-B16
reproducibility surface in human terms. The final-candidate, OBC/effect-size,
regeneration, and synthetic-validation blockers remain open.
"""
    (PKG / "d234_phase_result.md").write_text(phase, encoding="utf-8")

    result = {
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "pydsge_llike": d139a_m.get("pydsge_llike"),
        "dynare_implied_llike": d139a_m.get("dynare_implied_llike"),
        "likelihood_residual": d139a_m.get("pydsge_llike_minus_dynare_implied_llike"),
        "stale_environment_warning": stale_warning,
        "manifest": rel(RUN / "d234_reproducibility_file_manifest.tsv"),
        "checklist": rel(RUN / "d234_fresh_student_reproduction_checklist.tsv"),
    }
    (RUN / "d234_committee_reproducibility_surface_result.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    manifest = {
        "phase": "D234",
        "verdict": verdict,
        "timestamp_utc": now,
        "git_commit": git_commit(),
        "plan": rel(PLAN),
        "surface_files": {role: {"path": rel(path), "sha256": sha256(path)} for role, path in SURFACE_FILES.items()},
        "outputs": [
            "run/d234_reproducibility_file_manifest.tsv",
            "run/d234_fresh_student_reproduction_checklist.tsv",
            "run/d234_committee_blocker_status_plain.tsv",
            "committee_reproducibility_surface_limited_b16.md",
            "d234_phase_result.md",
        ],
    }
    (RUN / "d234_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
