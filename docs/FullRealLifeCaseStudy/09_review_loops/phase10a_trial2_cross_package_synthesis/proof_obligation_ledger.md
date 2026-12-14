# Phase 10a Trial-2 Cross-Package Synthesis Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence | Limit |
| --- | --- | --- | --- | --- |
| `SYN-P1` | Trial-2 now has eight accepted narrow packages. | `proved_by_round_closes` | round-close files listed in source packet | not full thesis acceptance |
| `SYN-P2` | Older acceptance matrices are stale but historically useful. | `proved_by_date_and_status_comparison` | old matrix plus newer round closes | requires updated current-state matrix |
| `SYN-P3` | A frontier synthesis is now justified. | `proved_by_package_mosaic` | accepted local packages | must preserve limits |
| `SYN-P4` | Full thesis assembly is still not automatically justified. | `proved_by_live_blockers` | each package closeout records blockers | future chapter-depth audit may promote |
| `SYN-P5` | Each blocked gate can be converted into an upstream-discharge research task. | `proved_by_dependency_map` | gate dictionary | not all tasks have been executed |

## Proof Sketch For `SYN-P3`

A frontier synthesis requires enough local substance to explain what has been learned and what
remains unresolved. The accepted packages cover household, banking, real-side, OBC, data, atlas,
Dynare portfolio, and TFP contract fronts. Each package has source witnesses, hypotheses, proof
obligations, forbidden claims, and Claude acceptance. Therefore a frontier synthesis is justified.

## Proof Sketch For `SYN-P4`

Thesis-grade final assembly requires chapter-depth exposition for all central claims. The accepted
packages are narrow and preserve live blockers: full household derivation, full banking settlement,
investment/Calvo derivations, OBC runtime, raw data parity, state-space ordering, likelihood
readiness, and TFP readiness. Therefore the existence of eight accepted narrow packages does not
automatically justify final thesis assembly.

## Tool-Design Requirement

The AI-postdoc workflow needs a synthesis controller that:

- reads round closes;
- builds a current-state matrix;
- detects stale acceptance matrices;
- maps every blocked gate to an upstream-discharge witness;
- decides whether to continue research, assemble a frontier monograph, or request a different
  budget.

