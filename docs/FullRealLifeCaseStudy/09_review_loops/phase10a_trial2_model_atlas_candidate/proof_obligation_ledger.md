# Phase 10a Trial-2 Model Atlas Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence | Limit |
| --- | --- | --- | --- | --- |
| `ATLAS-P1` | A branch-conditioned equation atlas exists and is durable. | `proved_by_artifact` | integrated atlas markdown/json, rendered witness manifest | not corrected model |
| `ATLAS-P2` | The atlas can classify equation families by source, derivation, diagnostic, fork, and blocker status. | `proved_by_taxonomy` | status dictionary and atlas rows | classification is current-state, not final truth |
| `ATLAS-P3` | Accepted narrow packages add real local research substance but do not close the parent model. | `proved_by_gate_logic` | accepted package closeouts and live blockers | no full-model promotion |
| `ATLAS-P4` | A singleton corrected BGS model is not yet justified. | `proved_by_unclosed_gates` | unresolved C.57/C.75/C.77, Calvo/investment, data/likelihood gates | not evidence against economic idea |
| `ATLAS-P5` | The right next object is a ranked candidate-world portfolio. | `proved_by_research_logic` | surviving fork families and diagnostic branches | needs future pruning tests |

## Proof Sketch For `ATLAS-P3`

Let `S_i` denote accepted narrow subclaims for blocks such as household habit, banking C.71/C.76,
real-side local identities, OBC semantics, and final-data facts. A full corrected model claim
requires a closed set:

```text
M = {all behavioral equations, closures, timing conventions, calibration/status, data/measurement
     contract, runtime semantics}.
```

The union of local subclaims,

```text
S = union_i S_i,
```

is useful but does not equal `M` because known missing elements remain: full household Euler and
aggregation derivation, investment/Calvo coefficient proofs, C.75/C.77 settlement, OBC runtime
semantics, state-space order, covariance, and raw-source parity. Therefore local acceptance of `S`
does not imply full model acceptance.

## Proof Sketch For `ATLAS-P4`

A singleton corrected-model claim would require selecting one world for every unresolved fork and
showing consistency across the combined model. The current evidence leaves multiple surviving
worlds for C.57, C.77, C.75 sign/timing, and data/measurement use. At least one required gate is
unclosed in each family. Therefore no singleton corrected BGS model is justified now.

## Research Implication

The blocker is not "cannot continue." The blocker is "cannot promote a unique final model." The
postdoc behavior should continue by constructing and testing candidate worlds until the budget or a
true veto is reached.

## Tool-Design Obligation

DynareMCP/MathDevMCP/ResearchAssistant should eventually expose a model-atlas API that can:

- ingest paper/YAML/Dynare branch witnesses;
- type each equation row by source and status;
- attach proof obligations and branch hypotheses;
- prevent singleton promotion while still enabling exploration;
- generate reader-facing atlas chapters from accepted local packets.

