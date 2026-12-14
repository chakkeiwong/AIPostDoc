#!/usr/bin/env python3
"""Phase 10a Round 3 research pass.

This pass is deliberately research-focused. It responds to Claude's final thesis-grade veto by
creating new evidence/proof work products rather than rewriting the report:

- paper text extraction witness;
- equation-by-equation atlas seed;
- household primitive derivation attempt;
- real-side primitive derivation attempt;
- banking C.71/C.76 derivation attempt;
- C.77 source/runtime hypothesis ranking;
- next research decision.
"""

from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND3 = ROOT / "09_review_loops" / "phase10a_postdoc_round_03"
PDF = ROOT / "00_sources" / "qe_bgs.pdf"
YAML = ROOT / "00_sources" / "projectlib_yamls" / "bgs_rnk_exo.yaml"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def extract_pdf_text() -> str:
    out = ROUND3 / "qe_bgs_pdftotext.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftotext", str(PDF), str(out)], check=True)
    return read(out)


def yaml_equation_lines() -> list[dict]:
    rows = []
    for idx, line in enumerate(read(YAML).splitlines(), start=1):
        raw = line.rstrip()
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if "=" in stripped and not stripped.startswith(("name:", "description:", "authors:")):
            rows.append({"line": idx, "text": stripped})
    return rows


def make_equation_atlas(text: str, yaml_rows: list[dict]) -> list[dict]:
    targets = [
        ("C52", "household Euler/SDF"),
        ("C53", "deposit/labor household condition"),
        ("C54", "household condition"),
        ("C55", "capital portfolio condition"),
        ("C56", "government-bond portfolio condition"),
        ("C57", "habit/growth normalization"),
        ("C58", "real-side normalization"),
        ("C59", "real-side normalization"),
        ("C60", "real-side equation"),
        ("C61", "real-side equation"),
        ("C62", "capital/utilization equation"),
        ("C63", "capital/utilization equation"),
        ("C64", "marginal product/factor condition"),
        ("C65", "production/factor condition"),
        ("C66", "resource/marginal-cost condition"),
        ("C67", "price Phillips curve"),
        ("C68", "wage Phillips curve"),
        ("C71", "banker incentive/leverage condition"),
        ("C75", "banker SDF sign object"),
        ("C76", "old-banker net-worth law"),
        ("C77", "new-banker entry law"),
        ("C80", "lower-bound/OBC policy condition"),
    ]
    atlas = []
    for label, obj in targets:
        nearby = []
        # pdftotext sometimes prints C.52 and sometimes C . 52; collect relaxed snippets.
        pattern = re.compile(label.replace("C", r"C\.?\s*"), re.IGNORECASE)
        for match in pattern.finditer(text):
            start = max(0, match.start() - 260)
            end = min(len(text), match.end() + 420)
            nearby.append(re.sub(r"\s+", " ", text[start:end]).strip())
            if len(nearby) >= 2:
                break
        yaml_candidates = []
        tokens = {
            "C56": ["bh", "rb(+1)", "rd"],
            "C75": ["omeg", "rd(-1)", "NU_N"],
            "C76": ["nn", "theta", "gamma"],
            "C77": ["omeg", "k", "b"],
            "C80": ["rn", "x_bar", "r"],
        }.get(label, [])
        if tokens:
            for row in yaml_rows:
                if all(tok in row["text"] for tok in tokens[:2]):
                    yaml_candidates.append(row)
        status = "paper_text_witness_found" if nearby else "paper_text_witness_not_found_by_pdftotext"
        atlas.append(
            {
                "label": label,
                "economic_object": obj,
                "paper_text_witnesses": nearby,
                "yaml_candidates": yaml_candidates[:5],
                "status": status,
                "phase10a_action": "use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions",
            }
        )
    return atlas


def write_equation_atlas(atlas: list[dict]) -> None:
    write(ROUND3 / "equation_atlas_seed.json", json.dumps(atlas, indent=2))
    rows = []
    for item in atlas:
        yaml_bits = "; ".join(f"L{r['line']}: {r['text']}" for r in item["yaml_candidates"]) or "none in seed"
        rows.append(
            f"| `{item['label']}` | {item['economic_object']} | {item['status']} | {len(item['paper_text_witnesses'])} | {yaml_bits} | {item['phase10a_action']} |"
        )
    write(
        ROUND3 / "equation_atlas_seed.md",
        f"""# Equation-By-Equation Model Atlas Seed

Date: {NOW}
Status: research seed, not complete atlas.

The seed is built from local `pdftotext` extraction of the durable BGS PDF and static YAML line
inspection. It is not a replacement for page crops. It is a research tool for deciding where page
review and primitive derivation are needed.

| Equation | Economic object | Paper text status | Text snippets found | YAML candidates | Next Phase 10a action |
| --- | --- | --- | ---: | --- | --- |
{chr(10).join(rows)}

## Interpretation

This seed demonstrates that a model atlas can be made automatic, but also why a ResearchAssistant
page-crop tool is needed: several important labels require visual witnesses rather than raw
`pdftotext`.
""",
    )


def write_household_attempt() -> None:
    write(
        ROUND3 / "household_primitive_derivation_attempt.md",
        f"""# Household Primitive Derivation Attempt

Date: {NOW}
Dossier: `household_c52_c57`
Status: attempted; parent remains blocked.

## Candidate Primitive

Let the representative household maximize

```text
E_0 sum_t beta^t [U(C_t - h C_{{t-1}}/Gamma) - V(L_t)]
```

subject to a growth-normalized budget constraint with deposits, government bonds, capital claims,
wages, profits/transfers, and quadratic portfolio adjustment costs for deviations in bond and
capital positions.

## Generic FOC Logic

1. Marginal utility defines the household stochastic discount factor.
2. A risk-free deposit Euler equation implies a product identity of the form
   `Lambda_t / Lambda_{{t-1}} * R^d_t = 1` under the local convention used in the banking SDF proof.
3. Portfolio adjustment costs generate wedge equations of the form
   `cost_scale * position = relative_return_spread`.
4. Growth normalization decides whether habit terms enter as `h*gamma`, `h/gamma`, or a distinct
   normalized habit state.

## Admitted Local Result

The C.56 YAML mapping remains locally admissible:

```text
pac * BH * bh = (RB/R) * (rb(+1) - rd)
```

This is the canonical form expected from a quadratic adjustment-cost FOC for government bond
holdings under the recorded mapping.

## Still Blocked

The attempt does not close the parent household block because the exact BGS utility, budget
constraint, growth convention, and timing of each asset return are not page-reviewed. The next
research action is to write a full symbolic household Lagrangian and derive C.52-C.57 one by one.
""",
    )


def write_real_side_attempt() -> None:
    write(
        ROUND3 / "real_side_primitive_derivation_attempt.md",
        f"""# Real-Side Primitive Derivation Attempt

Date: {NOW}
Dossier: `real_side_c58_c68`
Status: attempted; parent remains blocked.

## Standard Derivation Route

The real-side BGS block should be tested against standard DSGE primitives:

- investment adjustment costs imply a Tobin-Q/investment relation;
- capital accumulation links next-period capital to current investment and depreciation;
- variable utilization separates physical capital from effective capital services;
- Cobb-Douglas production and cost minimization imply marginal product and marginal cost equations;
- Calvo price and wage setting imply forward-looking Phillips curves.

These are literature-template routes, not BGS truth claims.

## Current Branch Evidence

Diagnostic branches `bgs-branch-iter06-*` and `bgs-branch-iter07-*` include real-side variables
such as `i`, `q`, `k`, `keff`, `u`, `y`, `mc`, `w`, `rk`, `mpk`, and flexible-output counterparts.
The broadest branch `bgs-branch-iter07-b` reaches 75 equations and 75 variables.

## Research Result

The real-side block is no longer an undifferentiated blocker. It now decomposes into five explicit
derivation targets: investment/Q, capital/utilization, production/factor pricing, resource
constraint, and Calvo price/wage equations.

## Still Blocked

No target is fully derived from BGS-specific primitives in this pass. The next Phase 10a loop
should produce proposition packets for each target and compare coefficients against paper/YAML
witnesses.
""",
    )


def write_banking_attempt() -> None:
    write(
        ROUND3 / "banking_c71_c76_derivation_attempt.md",
        f"""# Banking C.71 And C.76 Derivation Attempt

Date: {NOW}
Dossier: `banking_c71_c75_c76_c77`
Status: attempted; parent remains blocked.

## Primitive Template

A Gertler-Karadi-style intermediary block usually contains:

```text
net worth = gross returns on assets - gross deposit repayment
continuation value = expected discounted franchise value
incentive constraint = continuation value >= divertible fraction of assets
new banker entry = startup transfer tied to previous intermediated assets
```

## C.71 Target

C.71 should be derived from an incentive/leverage constraint. The required proof needs:

- precise page-image witness for the C.71 expression;
- definitions of continuation-value components;
- divertibility/leverage parameter mapping;
- timing of bank-held capital and bond assets.

Without those objects, C.71 remains blocked. The block is now precise: it is not "unknown"; it is
missing a page-reviewed incentive-constraint derivation.

## C.76 Target

C.76 is an old-banker net-worth law. A term-by-term derivation should start from:

```text
N_t^old = theta / gamma * [
  asset returns on prior bank-held capital and bonds
  - deposit repayment
  + valuation and spread terms
]
```

The earlier leading-factor conflict is closed for the tested sub-block, but the full law still
needs every return, asset, lag, and growth-normalization term derived.

## Research Result

The next proof obligations are sharper:

1. page-review C.71 and derive the incentive constraint;
2. decompose C.76 into asset-return, deposit-repayment, valuation, survival, and growth terms;
3. compare each derived term to paper and YAML witnesses;
4. keep C.75 and C.77 admitted local subclaims separate from the unresolved parent block.
""",
    )


def write_c77_ranking() -> None:
    write(
        ROUND3 / "c77_source_runtime_hypothesis_ranking.md",
        f"""# C.77 Source/Runtime Hypothesis Ranking

Date: {NOW}
Status: branch-ranking update.

## Surviving Worlds

| World | Current rank | Support | Weakness | Next test |
| --- | --- | --- | --- | --- |
| Paper bank-held primitive world | 1 | matches intermediary-entry intuition and C.77 non-equivalence proof | needs full banker primitive derivation | derive new-banker transfer from previous bank-held assets |
| YAML aggregate shortcut world | 2 | source YAML line uses aggregate variables | not generically equivalent under market clearing | inspect generation/runtime semantics |
| Alias/special-case world | 3 | possible if household/QE residuals are restricted | requires strong restrictions | test restrictions in branch diagnostics |
| Source-generation artifact world | 4 | plausible given paper/YAML mismatch | needs source generator evidence | inspect public tooling docs/code only with approval |
| Code bug candidate | 5 | possible only after alternatives fail | premature as a claim | reserve until shortcut/alias/artifact worlds rejected |

## Decision

The agent should not ask for human choice yet. The next safe action is to test the alias and
shortcut worlds by deriving restrictions and checking whether branch diagnostics or source
semantics can support them.
""",
    )


def write_round_report() -> None:
    write(
        ROUND3 / "postdoc_round3_report.md",
        f"""# Phase 10a Post-Doc Research Round 3

Date: {NOW}

## Goal

Respond to final Claude thesis-grade veto by doing research work rather than rewriting Phase 10.

## Work Completed

- Extracted local text from the durable BGS PDF with `pdftotext`.
- Built `equation_atlas_seed.json` and `equation_atlas_seed.md`.
- Created household, real-side, banking C.71/C.76, and C.77 ranking research artifacts.

## Interpretation

Round 3 does not make the report thesis-grade. It does, however, move the next Phase 10a cycle from
generic blockers to precise derivation and evidence work packages. The strongest next action is a
full equation-by-equation atlas and page-crop packet, followed by primitive derivation packets.

## Final Status

`blocked_thesis_dossier` remains the correct final status for the current report. A future
`thesis_grade_candidate` requires the Round 3 research queue to be executed materially, not just
summarized.
""",
    )


def main() -> None:
    text = extract_pdf_text()
    yaml_rows = yaml_equation_lines()
    atlas = make_equation_atlas(text, yaml_rows)
    write_equation_atlas(atlas)
    write_household_attempt()
    write_real_side_attempt()
    write_banking_attempt()
    write_c77_ranking()
    write_round_report()


if __name__ == "__main__":
    main()
