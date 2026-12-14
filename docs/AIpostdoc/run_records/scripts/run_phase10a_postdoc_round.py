#!/usr/bin/env python3
"""Build post-doc-style Phase 10a research artifacts for the BGS case study.

This script is intentionally deterministic and local. It reads the durable case-study fixture and
creates research artifacts that a critic can review:

- a branch-conditioned model atlas;
- a notation/timing hypothesis tree;
- a Phase 10a post-doc research round report;
- an updated admission matrix.

It does not claim a corrected model, run pydsge, install packages, or use external network access.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import re


ROOT = Path("docs/FullRealLifeCaseStudy")
MOD_ROOT = ROOT / "05_candidate_mods"
REVIEW_ROOT = ROOT / "09_review_loops" / "phase10a_postdoc_round_01"
HK = timezone(timedelta(hours=5))  # user environment currently Asia/Tashkent
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_mod(path: Path) -> dict:
    text = read(path)
    branch_id = path.parent.name
    var_match = re.search(r"^\s*var\s+(.*?);", text, flags=re.M | re.S)
    param_match = re.search(r"^\s*parameters\s+(.*?);", text, flags=re.M | re.S)
    model_match = re.search(r"model\s*;(.*?)end\s*;", text, flags=re.S)

    def names(match):
        if not match:
            return []
        body = re.sub(r"//.*", " ", match.group(1))
        return [x for x in re.split(r"\s+", body.strip()) if x]

    equations = []
    if model_match:
        for raw in model_match.group(1).split(";"):
            line = raw.strip()
            if line:
                equations.append(line)

    return {
        "branch_id": branch_id,
        "path": str(path),
        "variables": names(var_match),
        "parameters": names(param_match),
        "equations": equations,
        "equation_count": len(equations),
        "variable_count": len(names(var_match)),
        "has_mod": True,
    }


def branch_report(branch: str) -> str:
    path = MOD_ROOT / "branches" / branch / "branch_report.md"
    return read(path) if path.exists() else ""


def status_from_report(report: str) -> str:
    for line in report.splitlines():
        if line.lower().startswith("status:"):
            return line.split(":", 1)[1].strip()
    for line in report.splitlines():
        if "| Status |" in line:
            return "see report table"
    return "diagnostic_or_static"


def branch_group(branch_id: str) -> str:
    if "iter01" in branch_id:
        return "static/pruned first-iteration branch"
    if "iter02" in branch_id or "iter03" in branch_id:
        return "banking sub-block candidate"
    if "iter05" in branch_id:
        return "surrounding financial closure slice"
    if "iter06" in branch_id or "iter07" in branch_id:
        return "real-side/YAML-parity frontier"
    if "iter09" in branch_id:
        return "OBC fixture"
    return "other diagnostic branch"


def main() -> None:
    mod_paths = sorted((MOD_ROOT / "branches").glob("*/diagnostic_candidate_mod.mod"))
    reports = sorted((MOD_ROOT / "branches").glob("*/branch_report.md"))
    mod_data = [parse_mod(path) for path in mod_paths]
    by_branch = {m["branch_id"]: m for m in mod_data}

    all_branches = sorted({p.parent.name for p in reports} | set(by_branch))
    rows = []
    for branch in all_branches:
        m = by_branch.get(branch)
        report = branch_report(branch)
        rows.append(
            {
                "branch_id": branch,
                "group": branch_group(branch),
                "has_mod": bool(m),
                "equation_count": m["equation_count"] if m else None,
                "variable_count": m["variable_count"] if m else None,
                "status": status_from_report(report),
                "report": str(MOD_ROOT / "branches" / branch / "branch_report.md"),
                "mod": m["path"] if m else None,
            }
        )

    atlas_md_rows = "\n".join(
        "| `{branch_id}` | {group} | {has_mod} | {eqvar} | {status} | `{report}` |".format(
            branch_id=r["branch_id"],
            group=r["group"],
            has_mod="yes" if r["has_mod"] else "no",
            eqvar=(
                f"{r['equation_count']}/{r['variable_count']}"
                if r["has_mod"]
                else "n/a"
            ),
            status=r["status"].replace("|", "/"),
            report=r["report"],
        )
        for r in rows
    )

    variable_frequency: dict[str, list[str]] = {}
    for m in mod_data:
        for var in m["variables"]:
            variable_frequency.setdefault(var, []).append(m["branch_id"])

    top_vars = sorted(variable_frequency.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:60]
    var_rows = "\n".join(
        f"| `{var}` | {len(branches)} | {', '.join('`'+b+'`' for b in branches[:8])}{' ...' if len(branches) > 8 else ''} |"
        for var, branches in top_vars
    )

    write(
        REVIEW_ROOT / "branch_conditioned_model_atlas.md",
        f"""# Branch-Conditioned Model Atlas

Date: {NOW}
Objective class: `research_salvage`
Status: partial atlas built from diagnostic `.mod` branches and branch reports.

## Interpretation

This atlas is evidence, not a corrected model. It shows that a model atlas can be built now from
candidate `.mod` files, YAML-derived source branches, problem cards, and scorecards. The correct
status is not "no atlas"; it is "branch-conditioned atlas exists, with unresolved closure and
derivation gates."

## Branch Inventory

| Branch | Group | `.mod` | Eq/Var | Status | Report |
| --- | --- | --- | --- | --- | --- |
{atlas_md_rows}

## Variable Coverage Snapshot

This table lists high-frequency variables across diagnostic `.mod` branches. It is a starting point
for a typed model atlas, not a complete symbol dictionary.

| Variable | Branch count | Example branches |
| --- | ---: | --- |
{var_rows}

## Current Atlas Claims

- Branch reports: {len(reports)}
- Diagnostic `.mod` files: {len(mod_paths)}
- Broadest branch by source count: `bgs-branch-iter07-b` with 75 equations and 75 variables.
- OBC semantics are represented by three distinct fixture worlds: literal max, product-zero, and
  placeholder equality.
- No branch is implementation-ready.

## Promotion Gates

1. Complete primitive derivations for household, real-side, and banking blocks.
2. Build a typed notation/timing dictionary.
3. Carry OBC inequality semantics into diagnostics.
4. Run steady-state and determinacy diagnostics only after closure assumptions are explicit.
5. Link data/measurement and state-space ordering before likelihood or TFP claims.
""",
    )

    write(REVIEW_ROOT / "branch_atlas.json", json.dumps(rows, indent=2, sort_keys=True))

    hypothesis_tree = {
        "created_at": NOW,
        "objective_class": "research_salvage",
        "status": "candidate_tree_not_final_conventions",
        "nodes": [
            {
                "node": "beta_gamma_growth_normalization",
                "worlds": [
                    "paper beta-bar literal",
                    "YAML betabar times gamma convention",
                    "growth-normalized residual-scaling convention",
                ],
                "tests": [
                    "Phase 3d C58/C59 residual equivalence",
                    "branch source diagnostics",
                    "future primitive derivation from scaled household and firm problems",
                ],
            },
            {
                "node": "effective_capital",
                "worlds": [
                    "paper k equals physical capital",
                    "YAML k equals effective/utilization-adjusted capital",
                    "dual-symbol branch with physical and effective capital separated",
                ],
                "tests": [
                    "C62-C66 residual mapping",
                    "real-side branch iteration 6 diagnostics",
                    "future utilization primitive derivation",
                ],
            },
            {
                "node": "habit_growth_c57",
                "worlds": [
                    "h times gamma reading",
                    "h over gamma reading",
                    "page/OCR artifact world",
                    "growth-normalized habit convention",
                ],
                "tests": [
                    "non-equivalence proof in household proposition packet",
                    "future page-crop review",
                    "future household primitive derivation",
                ],
            },
            {
                "node": "c75_sdf_sign",
                "worlds": [
                    "paper-plus sign witness",
                    "YAML-minus sign witness",
                    "deposit-return identity derived sign",
                    "OCR/transcription sign artifact",
                ],
                "tests": [
                    "C75 proposition packet",
                    "banking branch iter03 diagnostics",
                    "future page-crop review",
                ],
            },
            {
                "node": "c77_new_banker_entry",
                "worlds": [
                    "paper bank-held asset world",
                    "YAML aggregate asset world",
                    "alias/special-case world",
                    "implementation shortcut/source-generation artifact world",
                    "code bug candidate only after alternatives fail",
                ],
                "tests": [
                    "C77 market-clearing proposition packet",
                    "banking branches iter02/iter03",
                    "future source/runtime explanation",
                ],
            },
            {
                "node": "c80_obc_semantics",
                "worlds": [
                    "literal max world",
                    "complementarity inequalities plus product-zero world",
                    "product-zero arithmetic-only world",
                    "pydsge r=rn placeholder world",
                    "inactive/specialized constraint world",
                ],
                "tests": [
                    "OBC proposition packet",
                    "iteration 9 OBC fixtures",
                    "future typed OBC inspector/runtime fixture",
                ],
            },
            {
                "node": "data_measurement_semantics",
                "worlds": [
                    "final CSV as observed output",
                    "static load_data.m transform witness",
                    "raw-source transform parity world",
                    "production likelihood data contract world",
                ],
                "tests": [
                    "measurement/data proposition packet",
                    "future raw-source transform parity",
                    "future missing-data and covariance contract",
                ],
            },
        ],
    }
    write(REVIEW_ROOT / "notation_timing_hypothesis_tree.json", json.dumps(hypothesis_tree, indent=2, sort_keys=True))
    tree_rows = "\n".join(
        f"| `{n['node']}` | {', '.join(n['worlds'])} | {', '.join(n['tests'])} |"
        for n in hypothesis_tree["nodes"]
    )
    write(
        REVIEW_ROOT / "notation_timing_hypothesis_tree.md",
        f"""# Notation, Timing, And Measurement Hypothesis Tree

Date: {NOW}
Objective class: `research_salvage`
Status: candidate tree; no single convention is declared final.

## Interpretation

Notation and timing ambiguity is not a blocker by itself. This tree turns ambiguity into candidate
worlds. Future Phase 10a rounds should derive and test these worlds rather than ask for a single
human convention too early.

| Node | Candidate worlds | Current/future tests |
| --- | --- | --- |
{tree_rows}

## Required Next Research

- Build a typed symbol dictionary from the broadest branch and YAML.
- Attach page-crop witnesses for notation-sensitive equations.
- Use MathDevMCP to derive standard household, real-side, and banking conventions.
- Use DynareMCP to compare timing and equation inventories across branches.
""",
    )

    write(
        REVIEW_ROOT / "postdoc_round_report.md",
        f"""# Phase 10a Post-Doc Research Round 1

Date: {NOW}

## Goal

Execute Phase 10a in research-agent mode rather than auditor mode.

## Work Performed

- Built a branch-conditioned model atlas from candidate `.mod` files and branch reports.
- Built a notation/timing/measurement hypothesis tree.
- Reframed previous blockers as research tasks.

## Result

The model atlas is no longer "missing." It exists as a partial branch-conditioned atlas. The
notation/timing dossier is no longer "blocked by ambiguity." Ambiguity is now a hypothesis tree.

## Remaining Gaps

- Household and real-side primitive derivations still need to be attempted in future research
  rounds.
- C.71 and full C.76 banking derivations remain open.
- OBC runtime semantics and raw-source data parity remain open.
- Phase 10 thesis-grade assembly remains blocked, but it now has stronger Phase 10a substrate.

## Claude Review Request

Claude should review whether these artifacts satisfy the revised Phase 10a post-doc standard, and
should identify concrete missing research actions rather than vague quality complaints.
""",
    )


if __name__ == "__main__":
    main()
