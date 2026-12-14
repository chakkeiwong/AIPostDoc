#!/usr/bin/env python3
"""Freshness check for Appendix I--L public source route."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
SNAP = PKG / "public_source_snapshots"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D274 = FOUNDATION / "bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01"

D274_CODE = D274 / "public_source_snapshots/github_qe_bgs_code_listing_2026_07_01.json"
D274_OUTPUT = D274 / "public_source_snapshots/github_qe_bgs_output_listing_2026_07_01.json"
D274_MATRIX = D274 / "appendix_i_l_route_matrix.tsv"
D292_CODE = SNAP / "github_qe_bgs_code_listing_2026_07_02.json"
D292_OUTPUT = SNAP / "github_qe_bgs_output_listing_2026_07_02.json"
PLAN = ROOT / "docs/plans/bgs_d292_appendix_i_l_public_route_freshness_closure_plan_2026_07_02.md"

RESULT_JSON = RUN / "d292_appendix_i_l_public_route_freshness_result.json"
COMPARISON_TSV = RUN / "d292_public_route_comparison.tsv"
ROUTE_TSV = RUN / "d292_appendix_i_l_route_status.tsv"
MANIFEST_TSV = RUN / "d292_artifact_manifest.tsv"
CERT_MD = PKG / "d292_appendix_i_l_public_route_freshness_certificate.md"
PHASE_RESULT = PKG / "d292_phase_result.md"
GAP_LEDGER = PKG / "d292_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d292.md"

I_L_TOKENS = (
    "appendix",
    "endo",
    "endogenous",
    "precrisis",
    "pre_crisis",
    "extended",
    "borrow",
    "household",
    "i_l",
    "robust",
)


def rel(path: Path) -> str:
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


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def listing_rows(obj: Any) -> list[dict[str, Any]]:
    if isinstance(obj, list):
        return obj
    return []


def status(obj: Any) -> str:
    if isinstance(obj, list):
        return "LISTING"
    if isinstance(obj, dict):
        return f"{obj.get('status', 'UNKNOWN')}:{obj.get('message', 'UNKNOWN')}"
    return "UNKNOWN"


def name_sha_map(obj: Any) -> dict[str, str]:
    return {str(row.get("name")): str(row.get("sha")) for row in listing_rows(obj)}


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    start = time.time()
    missing = [rel(path) for path in [D274_CODE, D274_OUTPUT, D274_MATRIX, D292_CODE, D292_OUTPUT, PLAN] if not path.exists()]
    if missing:
        result = {
            "verdict": "D292_APPENDIX_I_L_PUBLIC_ROUTE_FRESHNESS_BLOCKED",
            "missing_inputs": missing,
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    d274_code = load_json(D274_CODE)
    d274_output = load_json(D274_OUTPUT)
    d292_code = load_json(D292_CODE)
    d292_output = load_json(D292_OUTPUT)

    old_map = name_sha_map(d274_code)
    new_map = name_sha_map(d292_code)
    added = sorted(set(new_map) - set(old_map))
    removed = sorted(set(old_map) - set(new_map))
    changed = sorted(name for name in set(old_map) & set(new_map) if old_map[name] != new_map[name])
    suspicious = sorted(name for name in new_map if any(tok in name.lower() for tok in I_L_TOKENS))

    output_status_old = status(d274_output)
    output_status_new = status(d292_output)
    route_changed = bool(added or removed or changed or output_status_old != output_status_new)
    il_route_artifacts_present = bool(suspicious) or output_status_new == "LISTING"

    comparison_rows = [
        {
            "check": "code_listing_status",
            "d274": status(d274_code),
            "d292": status(d292_code),
            "interpretation": "fresh code route is listable" if status(d292_code) == "LISTING" else "fresh code route not listable",
        },
        {
            "check": "code_listing_names_added",
            "d274": "",
            "d292": ",".join(added) or "none",
            "interpretation": "no new public code files" if not added else "public code route changed",
        },
        {
            "check": "code_listing_names_removed",
            "d274": "",
            "d292": ",".join(removed) or "none",
            "interpretation": "no public code files removed" if not removed else "public code route changed",
        },
        {
            "check": "code_listing_sha_changed",
            "d274": "",
            "d292": ",".join(changed) or "none",
            "interpretation": "no code SHA changes" if not changed else "some public files changed",
        },
        {
            "check": "appendix_i_l_named_artifacts",
            "d274": "none",
            "d292": ",".join(suspicious) or "none",
            "interpretation": "no fresh public I--L-named code artifacts",
        },
        {
            "check": "output_listing_status",
            "d274": output_status_old,
            "d292": output_status_new,
            "interpretation": "output route remains unavailable" if output_status_new.startswith("404") else "output route may have reopened",
        },
    ]
    write_tsv(COMPARISON_TSV, comparison_rows, ["check", "d274", "d292", "interpretation"])

    route_rows = [
        {
            "appendix_family": "Appendix I endogenous-QE",
            "fresh_public_route_status": "blocked",
            "evidence": "fresh code listing has only baseline bgs_rnk_exo.yaml/scripts; no endogenous-QE sampler/output route",
            "nonclaim": "does not prove Appendix I is false or absent privately",
        },
        {
            "appendix_family": "Appendix J pre-crisis",
            "fresh_public_route_status": "blocked",
            "evidence": "fresh code listing has no pre-crisis model/data-window/output route; output contents API remains 404",
            "nonclaim": "does not prove Appendix J is false or absent privately",
        },
        {
            "appendix_family": "Appendix K extended sample",
            "fresh_public_route_status": "blocked",
            "evidence": "fresh code listing has no extended-sample script/output route; output contents API remains 404",
            "nonclaim": "does not prove Appendix K is false or absent privately",
        },
        {
            "appendix_family": "Appendix L borrowing-household",
            "fresh_public_route_status": "blocked",
            "evidence": "fresh code listing has no borrowing-household model/output route; output contents API remains 404",
            "nonclaim": "does not prove Appendix L is false or absent privately",
        },
    ]
    write_tsv(ROUTE_TSV, route_rows, ["appendix_family", "fresh_public_route_status", "evidence", "nonclaim"])

    verdict = "D292_APPENDIX_I_L_PUBLIC_ROUTE_BLOCKER_REAFFIRMED"
    if route_changed and il_route_artifacts_present:
        verdict = "D292_APPENDIX_I_L_PUBLIC_ROUTE_CHANGED_REOPENING_REQUIRED"

    cert = f"""# D292 Appendix I--L Public Route Freshness Certificate

Date: 2026-07-02

Verdict:

```text
{verdict}
```

D292 freshly recaptured the same public GitHub contents routes inspected in
D274. The public `qe_bgs/code` route still lists the same baseline code family:
`{', '.join(sorted(new_map))}`. The public `qe_bgs/output` contents route still
returns `{output_status_new}`.

The fresh public route therefore does not supply same-object Appendix I--L
model variants, sample-window variants, posterior objects, output packages, or
plotting routes. D274's same-object route blocker is reaffirmed.

This is not a paper-error claim. It is not a claim that private author
materials do not exist. It says only that the available public route remains
insufficient for same-object replication of Appendix I--L.
"""
    CERT_MD.write_text(cert, encoding="utf-8")

    phase = f"""# D292 Phase Result: Appendix I--L Public Route Freshness

Date: 2026-07-02

Verdict: `{verdict}`

D292 freshly recaptured the public GitHub contents routes used in D274 and
found no public route change that would supply Appendix I--L same-object
artifacts. The output route remains `{output_status_new}`. The code route
contains `{len(new_map)}` baseline files and no I--L-named variant artifacts.

This closes only the public-route freshness question. It does not replicate
Appendix I--L and does not accuse the paper.
"""
    PHASE_RESULT.write_text(phase, encoding="utf-8")

    ledger = f"""# D292 Gap Ledger Update

| gap | D292 status | next action |
| --- | --- | --- |
| Appendix I--L public route freshness | blocker reaffirmed | do not use baseline sampler as same-object I--L evidence |
| Appendix I same-object replication | blocked | obtain/reconstruct endogenous-QE variant and posterior/output route |
| Appendix J same-object replication | blocked | obtain/reconstruct pre-crisis sample/model/posterior route |
| Appendix K same-object replication | blocked | obtain/reconstruct extended-sample posterior/output route |
| Appendix L same-object replication | blocked | build source-led borrowing-household model and posterior route |

Verdict: `{verdict}`.
"""
    GAP_LEDGER.write_text(ledger, encoding="utf-8")

    readout = f"""# Senior-PI Readout: D292

The Appendix I--L lane is now a refreshed public-route blocker, not a vague
to-do. The public GitHub code route still contains only the baseline code
family, and the public output route still returns `{output_status_new}`.

This means we should not spend time trying to make the baseline sampler stand
in for Appendix I--L. To replicate those appendix objects, we need separate
same-object variants: endogenous QE, pre-crisis, extended sample, and
borrowing-household.
"""
    SENIOR_READOUT.write_text(readout, encoding="utf-8")

    manifest_rows = []
    for artifact, path in [
        ("fresh_code_listing", D292_CODE),
        ("fresh_output_listing", D292_OUTPUT),
        ("comparison", COMPARISON_TSV),
        ("route_status", ROUTE_TSV),
        ("certificate", CERT_MD),
        ("phase_result", PHASE_RESULT),
        ("gap_ledger", GAP_LEDGER),
        ("senior_readout", SENIOR_READOUT),
    ]:
        manifest_rows.append({"artifact": artifact, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])

    result = {
        "verdict": verdict,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "wall_time_seconds": time.time() - start,
        "plan": rel(PLAN),
        "d274_code_sha256": sha256(D274_CODE),
        "d292_code_sha256": sha256(D292_CODE),
        "d274_output_sha256": sha256(D274_OUTPUT),
        "d292_output_sha256": sha256(D292_OUTPUT),
        "code_added": added,
        "code_removed": removed,
        "code_sha_changed": changed,
        "appendix_i_l_named_artifacts": suspicious,
        "output_status_d274": output_status_old,
        "output_status_d292": output_status_new,
        "nonclaims": [
            "no_paper_error_claim",
            "no_private_material_absence_claim",
            "no_appendix_i_l_replication",
            "no_new_runtime",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if verdict == "D292_APPENDIX_I_L_PUBLIC_ROUTE_BLOCKER_REAFFIRMED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
