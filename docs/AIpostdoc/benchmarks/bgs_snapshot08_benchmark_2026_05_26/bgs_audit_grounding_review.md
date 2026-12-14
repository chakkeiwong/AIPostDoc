# BGS Snapshot 08 Benchmark Audit Grounding Review

Target class: `audit_grounding_review`

Artifact under review:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.tex
```

Benchmark lane: BGS failed-case benchmark

Layer classification:

```text
audit_substrate_sidecar
```

## Review Boundary

This review certifies traceability only. It does not certify scholarly exposition, thesis progress,
product capability, runtime correctness, likelihood readiness, posterior validity, formal
regression-fixture rejection, or Snapshot 08 authorization.

MS08 already handled human-readable exposition through:

```text
reviews/ms08_human_readable_foundation_exposition_scholarly_round_01_claude_review.md
reviews/ms08_human_readable_foundation_exposition_reader_gate_round_01_claude_review.md
reviews/ms08_human_readable_foundation_exposition_round_01_close.md
```

MS09 asks a different question: whether the displayed equations and main claims in that readable
artifact resolve to accepted substrate without moving raw audit metadata into reader-facing prose.

## Required Evidence

| evidence class | artifact/path | accepted? | notes |
| --- | --- | --- | --- |
| source registry | `bgs_source_registry.md` | yes, MS01 accepted | provides `BGS-SRC-001` through `BGS-SRC-005` and source caveats |
| code registry or certificate | `bgs_code_registry.md` | yes, MS02 accepted after retry | provides `BGS-CB-*`, `BGS-CODE-*`, cited-not-run, no-run, and blocked-code caveats |
| primary foundation choice | `bgs_primary_foundation_choice.md` | yes, MS03 accepted | exactly one primary foundation, `BGS-PF-001` |
| equation inventory | `bgs_source_equation_inventory.md` | yes, MS04 accepted after retry | provides `BGS-SEQ-002` through `BGS-SEQ-007` used by displayed MS08 equations |
| notation contract | `bgs_notation_contract.md` | yes, MS05 accepted | resolves all notation IDs used below and preserves gross/log/net caveats |
| derivation ledger | `bgs_derivation_ledger.md` | yes, MS06 accepted | `DER-002` through `DER-007` are complete for source/code-level baseline claims |
| model reconstruction | `bgs_model_reconstruction.md` | yes, MS07 accepted | `BGS-MECH-002` through `BGS-MECH-007` are in the exposition-ready primary subset |
| scholarly exposition and reader gate | MS08 review/close records | yes, MS08 accepted | not re-certified by this audit sidecar |
| source-to-code/LaTeX alignment | this MS09 sidecar | pending review | maps every displayed MS08 equation label below |

## Displayed Equation Inventory

The MS08 TeX artifact contains exactly these displayed equation labels:

```text
eq:baseline-euler
eq:baseline-euler-code-form
eq:baseline-phillips
eq:baseline-notional-rule
eq:baseline-slack-rate
eq:baseline-gross-bound
eq:baseline-binding-code-rate
```

No other `\label{...}` entries were found in `bgs_human_readable_foundation_exposition.tex` during
MS09 local inspection.

## Equation/Claim Linkage

| equation_or_claim_id | TeX location/context | source_id | source_equation_id/location | notation_ids | derivation_obligation_id | code_alignment_id/certificate | mechanism spine | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `eq:baseline-euler` | Section `Intertemporal Demand`; gross paper Euler condition | `BGS-SRC-001`, `BGS-SRC-002` | `BGS-SEQ-002`; GI Section 5.1 intertemporal condition plus `dnk.mod` equation 2 witness | `NOT-001`, `NOT-004`, `NOT-005`, `NOT-006` | `DER-002` complete | `BGS-CB-001`; cited-not-run external code witness | `BGS-MECH-002` | PASS_TRACEABLE |
| `eq:baseline-euler-code-form` | Section `Intertemporal Demand`; log/exponential code-form witness | `BGS-SRC-002` | `BGS-SEQ-002`; `dnk.mod` equation 2 code expression | `NOT-001`, `NOT-004`, `NOT-005`, `NOT-006` | `DER-002` complete; transformation is code log/exponential representation | `BGS-CB-001`; cited-not-run external code witness | `BGS-MECH-002` | PASS_TRACEABLE_WITH_CODE_FORM_CAVEAT |
| `eq:baseline-phillips` | Section `Inflation And Price Setting`; price Phillips curve | `BGS-SRC-002` | `BGS-SEQ-003`; `Equations.tex` tag (8), `dnk.mod` equation 8 | `NOT-007`, `NOT-008`, `NOT-009`, `NOT-010` | `DER-003` complete | `BGS-CB-002`; cited-not-run external code witness; explicit shock term is source-level and omitted from inspected code row | `BGS-MECH-003` | PASS_TRACEABLE_WITH_SHOCK_CAVEAT |
| `eq:baseline-notional-rule` | Section `The Notional Policy Rule`; conceptual gross Taylor rule | `BGS-SRC-001`, `BGS-SRC-002` | `BGS-SEQ-004`; GI Eq. (18), `Equations.tex` tag (10), `dnk.mod` equation 10 | `NOT-005`, `NOT-007`, `NOT-011`, `NOT-012`, `NOT-013` | `DER-004` complete | `BGS-CB-003`; cited-not-run external code witness; code uses smoothed log rule | `BGS-MECH-004` | PASS_TRACEABLE_WITH_RULE_FORM_CAVEAT |
| `eq:baseline-slack-rate` | Section `The Lower Bound And Two Regimes`; slack actual/notional equality | `BGS-SRC-001`, `BGS-SRC-002` | `BGS-SEQ-005`; GI Eq. (19) slack discussion and `dnk.mod` `r = rnot` | `NOT-005`, `NOT-012` | `DER-005` complete | `BGS-CB-004`; cited-not-run external code witness | `BGS-MECH-005` | PASS_TRACEABLE |
| `eq:baseline-gross-bound` | Section `The Lower Bound And Two Regimes`; paper gross lower bound | `BGS-SRC-001`, `BGS-SRC-002` | `BGS-SEQ-006`; GI Eq. (19) and regime paragraph | `NOT-005`, `NOT-012`, `NOT-014` | `DER-006` complete; gross-to-net/log transformation caveat | `BGS-CB-005`; constrained code witness is `r=0`, not the gross max equation itself | `BGS-MECH-006` | PASS_TRACEABLE_WITH_GROSS_LOG_CAVEAT |
| `eq:baseline-binding-code-rate` | Section `The Lower Bound And Two Regimes`; binding log/net code representation | `BGS-SRC-002` | `BGS-SEQ-006`; `dnk_zlb.mod` `r = 0` | `NOT-005`, `NOT-012`, `NOT-014` | `DER-006` complete; binding-code representation of lower bound | `BGS-CB-005`; cited-not-run constrained external code witness | `BGS-MECH-006` | PASS_TRACEABLE_WITH_CODE_FORM_CAVEAT |
| main claim: regime-switching problem | Section `The Lower Bound And Two Regimes`; paragraph after binding code equation | `BGS-SRC-001`, `BGS-SRC-002` | `BGS-SEQ-007`; GI Section 2 M1/M2 and Section 5 regime mapping; `runsim_dnk.m` constraints | `NOT-005`, `NOT-012`, `NOT-014`, `NOT-015` | `DER-007` complete | `BGS-CB-006`; cited-not-run driver-level OBC witness | `BGS-MECH-007` | PASS_TRACEABLE_CLAIM |
| main claim: real-side accounting and production are baseline closure, not BGS banking proof | Section `Real-Side Accounting` | `BGS-SRC-002` | `BGS-SEQ-008`, `BGS-SEQ-009`; `Equations.tex` tags (1), (5)-(7), `dnk.mod` equations 1 and 5-7 | `NOT-011`, `NOT-016`, `NOT-017`, `NOT-018`, `NOT-019`, `NOT-020`, `NOT-021` | `DER-008`, `DER-009` complete | `BGS-CB-007`, `BGS-CB-008`; cited-not-run external code witnesses | `BGS-MECH-008`, `BGS-MECH-009` | PASS_TRACEABLE_CLAIM_NO_DISPLAYED_EQUATION |
| main claim: BGS habit/growth and banking derivations remain unresolved | Section `Where The BGS Extensions Fit` | `BGS-SRC-004`, `BGS-SRC-005` | `BGS-SEQ-016`, `BGS-SEQ-019`, `BGS-SEQ-024` | `NOT-001`, `NOT-004`, `NOT-024`, `NOT-026`, `NOT-031`, `NOT-036`, `NOT-040`, `NOT-041`, `NOT-042` | `DER-016`, `DER-019`, `DER-024` blocked_after_source_reinspection | `BGS-CODE-003` and related BGS YAML witnesses cited-not-run/no-run only | `BGS-EXT-MECH-007`, `BGS-PROJ-MECH-001`, `BGS-PROJ-MECH-006` | PASS_TRACEABLE_BLOCKER_PRESERVED |

## NC01-NC10 Audit Rows For The MS08 Artifact

| check_id | required check | MS08 evidence | verdict |
| --- | --- | --- | --- |
| NC01 | missing `\label` | all seven displayed equations have labels listed above | PASS |
| NC02 | missing visible citation/source reference | source references appear in surrounding prose: GI Section 5.1, companion `dnk.mod`, `Equations.tex`, `dnk_zlb.mod`, and OccBin driver are named near the relevant equations | PASS |
| NC03 | missing `foundation_equation_id` | sidecar resolves displayed equations to `FEQ-NK-002` through `FEQ-NK-006` through accepted `bgs_derivation_ledger.md`; MS08 prose intentionally avoids raw metadata blocks | PASS_IN_SIDECAR |
| NC04 | missing `source_id` | every displayed equation has `BGS-SRC-*` IDs in the linkage table | PASS |
| NC05 | missing `source_equation_id` | every displayed equation has `BGS-SEQ-*` IDs in the linkage table | PASS |
| NC06 | missing `notation_id` | every displayed equation has `NOT-*` IDs in the linkage table | PASS |
| NC07 | missing `derivation_obligation_id` | every displayed equation has `DER-*` IDs in the linkage table | PASS |
| NC08 | missing `code_alignment_id` or accepted certificate | every displayed equation has `BGS-CB-*` linkage and cited-not-run/no-run caveat; no runtime claim is made | PASS_WITH_NO_RUN_CAVEAT |
| NC09 | missing accepted substrate review artifact | MS01-MS08 close records exist; MS09 review pending for this sidecar | PASS_FOR_PREREQUISITES_PENDING_MS09 |
| NC10 | generic textbook paraphrase without source grounding | the exposition starts from GI/OccBin baseline and names source/code witnesses around displayed equations; this sidecar supplies exact source-grounding | PASS |

## Code And Execution Caveat Ledger

| caveat | affected rows | preserved statement |
| --- | --- | --- |
| external OccBin code cited, not run | `BGS-CB-001` through `BGS-CB-008` | no Dynare, OccBin, or companion code execution is claimed |
| `eq:baseline-euler-code-form` is code-form witness | `BGS-SEQ-002`, `DER-002`, `BGS-CB-001` | not a separate economic primitive from the Euler condition |
| Phillips shock term is source-level | `BGS-SEQ-003`, `DER-003`, `BGS-CB-002` | inspected baseline code omits explicit price-shock term |
| notional rule differs between paper and code | `BGS-SEQ-004`, `DER-004`, `BGS-CB-003` | paper gross rule and smoothed log code rule are not identical printed equations |
| gross lower bound and log/net code representation differ | `BGS-SEQ-006`, `DER-006`, `BGS-CB-005` | `R_t=max{Z_t,1}` and `r_t=0` are linked by the accepted transformation caveat |
| BGS YAML/code witnesses are project variation only | blocker claim rows for `BGS-SEQ-019`, `BGS-SEQ-024` | no pydsge runtime, corrected BGS model, likelihood, posterior, or executable-alignment claim |

## Regression Fixture Check

These rows are negative-control evidence for MS09 audit grounding only. Formal regression-fixture
rejection remains the next micro-step, MS10.

| fixture | expected rejection reason | rejected as substitute for MS09? | evidence |
| --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | `generic_textbook_prose_without_source_grounding`; `foundation_substrate_not_transformed_into_exposition`; missing labels/source-equation linkage for displayed equations | yes | local inspection shows displayed equations such as stripped Euler, investment, Phillips, ZLB, balance-sheet, and QE identities without equation labels or accepted source-equation metadata; the reset memo records it as failed fake-work-with-governance-compliance evidence |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | `audit_compliance_without_scholarly_authorship`; proxy/local claims before accepted source-grounded linkage; unlabeled displayed equations | yes | local inspection shows unlabeled displayed baseline equations and local claim-status framing; it predates accepted MS01-MS09 substrate and cannot certify audit grounding |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | `metadata_polluted_reader_facing_prose`; wrong-layer failure | yes | local inspection finds visible `\eqmetadata{... foundation_equation_id=... source_id=... source_equation_id=... notation_ids=... derivation_obligation_id=... code_alignment_id=...}` blocks in main prose |

Formal MS10 must still run `ai_postdoc_regression_fixture_review` and may not inherit MS09 as
fixture-review acceptance.

## Stop/Authorization Boundary

| boundary | status |
| --- | --- |
| Snapshot 08 prose | blocked |
| Snapshot 08 authorization gate | not created / not authorized |
| MS10 regression fixture rejection | pending |
| BGS benchmark final status | pending |
| AI-PostDoc product capability | not claimed; requires unseen-paper benchmark execution package and verdict |

## Verdict

```text
PENDING_CLAUDE_AUDIT_GROUNDING_REVIEW
```

Blocking gaps:

```text
None identified by local Codex inspection; Claude audit_grounding_review still required.
```

What this review does not certify:

- scholarly exposition quality;
- final thesis or foundation readiness;
- formal regression-fixture rejection;
- Snapshot 08 authorization;
- BGS correctness;
- local execution or executable alignment;
- likelihood, posterior, MCMC/HMC, or long-run validation;
- AI-PostDoc product capability;
- unseen-paper benchmark execution.
