Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS04 source equation inventory.

This review can certify only the MS04 benchmark source-equation-inventory micro-step. It does not
certify notation contract acceptance, derivation completion, model reconstruction, foundation
prose readiness, BGS equation correctness, local executable baseline, BGS benchmark success,
Snapshot 08 authorization, AI-PostDoc product capability, or unseen-paper benchmark execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms04_source_equation_inventory_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_equation_inventory.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_primary_foundation_choice.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms01_source_registry_round_01_close.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms02_code_registry_round_01_retry_close.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms03_primary_foundation_choice_round_01_close.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory_review.md`

Reject if:
- the MS04 contract is missing or does not define output, diagnostic criteria, and non-claims;
- any row lacks a stable `benchmark_source_equation_id`;
- any row lacks an inherited `source_equation_id`;
- any row lacks a benchmark source ID or fails to map to the accepted benchmark primary foundation
  `BGS-PF-001`;
- any row lacks an exact source location;
- any row lacks notation IDs or derivation obligation IDs;
- code-relevant rows lack benchmark code-block IDs or explicit no-code/no-run caveat text;
- primary, extension, and BGS project-mapping rows are collapsed into a composite primary;
- the artifact hides MS01/MS02 caveats, especially cited-not-run and no-run caveats;
- inherited v2 substrate acceptance is treated as current benchmark micro-step acceptance without
  this review;
- derivation obligations, notation linkage, code execution, or equation correctness are treated as
  already complete;
- the artifact authorizes foundation prose, Snapshot 08, BGS correctness, local execution, BGS
  benchmark success, product capability, or unseen-paper benchmark acceptance;
- the next safe frontier is anything other than MS05 notation contract.

If accepting, state what MS04 certifies and what it does not certify, and name the next safe
frontier. If rejecting, identify the specific row IDs or missing artifact fields that must be
patched before rerun.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### Accepted Prerequisites

```text
MS01 source registry close: micro_step_accept.
MS02 code registry close: micro_step_accept after retry, with no-run/cited-not-run caveats.
MS03 primary foundation choice close: micro_step_accept.
MS03 selected exactly one benchmark primary foundation:
BGS-PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB/OBC spine.
Next safe frontier after MS03: MS04_source_equation_inventory.
```

### Current Execution State

```text
Current phase: bgs_micro_step.
Snapshot 08 status: not_authorized.
Product-capability status: not_claimed.
MS04 source equation inventory status: in_progress/pending review.
Review loop target: bgs_benchmark_micro_step_review or audit_grounding_review.
Maximum rounds: 5.
```

### MS04 Contract Summary

```text
Micro-step ID: MS04.
Layer classification: audit_substrate.
Output artifact: bgs_source_equation_inventory.md.
Purpose: produce a benchmark-local equation inventory with stable benchmark equation IDs,
inherited source equation IDs, exact source locations, benchmark source IDs, benchmark primary
foundation ID, notation IDs, derivation obligation IDs, code alignment IDs or certificates, and
extension-gap IDs where applicable.
Does not certify: notation contract acceptance; derivation completion; model reconstruction;
foundation prose readiness; BGS equation correctness; local code execution; Snapshot 08
authorization; AI-PostDoc product capability.
Pass criteria: every row has benchmark and inherited equation IDs; every row maps to benchmark
source IDs and BGS-PF-001; every row includes exact source locations; every row includes notation
IDs and derivation obligation IDs; code-relevant rows have benchmark code-block IDs or explicit
no-code/caveat text; primary, extension, and BGS project rows remain separated; prose blockers and
derivation debt are preserved; next safe frontier is MS05 notation contract, not Snapshot 08.
```

### MS04 Inventory Authority Boundary

```text
Authority status: audit substrate only. This inventory does not authorize notation-contract
acceptance, derivation completion, model reconstruction, foundation prose, Snapshot 08 prose, BGS
correctness claims, local execution claims, or AI-PostDoc product-capability acceptance.
```

### MS04 Inventory Rows

```text
BGS-SEQ-001 | SEQ-001 | BGS-SRC-001 | BGS-PF-001 | GI Section 5.1, Eq. (15) | discount-factor AR(1) | primary-core | NOT-001, NOT-002, NOT-003 | DER-001 | no direct code block in inspected model_dnk; preference shock caveat via BGS-CB-001/BGS-CODE-001 | EG-001
BGS-SEQ-002 | SEQ-002 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Section 5.1 intertemporal condition; dnk.mod equation 2 | consumption/bond Euler | primary-core | NOT-001, NOT-004, NOT-005, NOT-006 | DER-002 | BGS-CB-001
BGS-SEQ-003 | SEQ-003 | BGS-SRC-002 | BGS-PF-001 | Equations.tex tag (8); dnk.mod equation 8 | NK Phillips curve | primary-core | NOT-007, NOT-008, NOT-009, NOT-010 | DER-003 | BGS-CB-002
BGS-SEQ-004 | SEQ-004 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (18); Equations.tex tag (10); dnk.mod equation 10 | notional Taylor rule | primary-core | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | DER-004 | BGS-CB-003
BGS-SEQ-005 | SEQ-005 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (19) slack regime discussion; dnk.mod r = rnot | slack actual/notional rate equality | primary-core | NOT-005, NOT-012 | DER-005 | BGS-CB-004
BGS-SEQ-006 | SEQ-006 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (19) and regime paragraph; dnk_zlb.mod r = 0 | binding ZLB code representation | primary-core | NOT-005, NOT-012, NOT-014 | DER-006 | BGS-CB-005
BGS-SEQ-007 | SEQ-007 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Section 2 M1/M2 and Section 5 regime mapping; runsim_dnk.m constraint strings | OBC reference/alternative regimes and switch conditions | primary-core | NOT-005, NOT-012, NOT-014, NOT-015 | DER-007 | BGS-CB-006
BGS-SEQ-008 | SEQ-008 | BGS-SRC-002 | BGS-PF-001 | Equations.tex tag (1); dnk.mod equation 1 | resource/budget equilibrium condition | primary-core | NOT-016, NOT-017, NOT-018, NOT-019 | DER-008 | BGS-CB-007 | EG-002
BGS-SEQ-009 | SEQ-009 | BGS-SRC-002 | BGS-PF-001 | Equations.tex tags (5)-(7); dnk.mod equations 5-7 | production and factor-price conditions | primary-core | NOT-011, NOT-018, NOT-020, NOT-021 | DER-009 | BGS-CB-008 | EG-003
BGS-SEQ-010 | SEQ-010 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.1) | conventional policy rule | extension | NOT-005, NOT-007, NOT-011, NOT-013, NOT-022 | DER-010 | no inspected Sims-Wu code | EG-004
BGS-SEQ-011 | SEQ-011 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.3) | ZLB reserves/deposit rates | extension | NOT-005, NOT-012, NOT-014, NOT-023 | DER-011 | no inspected Sims-Wu code | EG-005
BGS-SEQ-012 | SEQ-012 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.4) | central-bank balance sheet | extension | NOT-024, NOT-025, NOT-026, NOT-027 | DER-012 | no inspected Sims-Wu code | EG-006
BGS-SEQ-013 | SEQ-013 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eqs. (3.5)-(3.6) | exogenous QE AR(1) holdings rules | extension | NOT-025, NOT-026, NOT-028 | DER-013 | no inspected Sims-Wu code | EG-007
BGS-SEQ-014 | SEQ-014 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 5, Eq. (5.1) | endogenous QE Taylor-type private-bond rule at ZLB | extension | NOT-007, NOT-011, NOT-025, NOT-028, NOT-029 | DER-014 | no inspected Sims-Wu code | EG-008
BGS-SEQ-015 | SEQ-015 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (1) | aggregate resource constraint | extension | NOT-011, NOT-016, NOT-030 | DER-015 | no inspected SW code | EG-009
BGS-SEQ-016 | SEQ-016 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (2) | habit consumption Euler | extension | NOT-001, NOT-004, NOT-005, NOT-007, NOT-031 | DER-016 | no inspected SW code | EG-010
BGS-SEQ-017 | SEQ-017 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (3) | investment Euler | extension | NOT-017, NOT-032, NOT-033 | DER-017 | no inspected SW code | EG-011
BGS-SEQ-018 | SEQ-018 | BGS-SRC-004 | BGS-PF-001 | SW Eqs. (10), (13), (14) | price Phillips curve, wage equation, generalized Taylor rule | extension | NOT-005, NOT-007, NOT-011, NOT-034, NOT-035 | DER-018 | no inspected SW code | EG-012
BGS-SEQ-019 | SEQ-019 | BGS-SRC-005 | BGS-PF-001 | BGS main text Eq. (1) and Appendix C.5 C.52 witness | BGS utility/consumption Euler habit structure | project-mapping | NOT-001, NOT-004, NOT-031, NOT-036 | DER-019 | BGS-CODE-003 partially maps to YAML consumption Euler | EG-013
BGS-SEQ-020 | SEQ-020 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eqs. (C.39)-(C.40); YAML rn and constraint r=rn | BGS policy rule and ZLB/max constraint | project-mapping | NOT-005, NOT-007, NOT-011, NOT-012, NOT-014, NOT-037 | DER-020 | BGS-CB-009, BGS-CB-010 | EG-014
BGS-SEQ-021 | SEQ-021 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eq. (C.41) | central bank liquidity AR(1) | project-mapping | NOT-038, NOT-039 | DER-021 | BGS-CB-011 | EG-015
BGS-SEQ-022 | SEQ-022 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eqs. (C.42)-(C.43); YAML eps_qe_b_GDP, eps_qe_k_GDP | exogenous QE AR(2) processes | project-mapping | NOT-025, NOT-026, NOT-028 | DER-022 | BGS-CB-012 | EG-016
BGS-SEQ-023 | SEQ-023 | BGS-SRC-005/BGS-SRC-003 | BGS-PF-001 | BGS Appendix I Eqs. (I.1)-(I.2), citing Sims-Wu | endogenous BGS QE rules active at ZLB | project-mapping | NOT-005, NOT-012, NOT-025, NOT-026, NOT-028, NOT-029 | DER-023 | BGS-CB-012 | EG-017
BGS-SEQ-024 | SEQ-024 | BGS-SRC-005 | BGS-PF-001 | BGS main text Eq. (3), Appendix C banking witnesses C.22-C.31 | bank balance sheet and intermediary incentive primitives | project-mapping | NOT-024, NOT-026, NOT-040, NOT-041, NOT-042 | DER-024 | BGS-CODE-003 banking block | EG-018
```

### MS04 Minimum Floors

```text
Primary-core equations inventoried: 9 primary-core rows, PASS_WITH_REVIEW_DEBT.
Extension/project rows separated from primary: 15 rows, PASS.
Rows with benchmark and inherited equation IDs: 24/24, PASS.
Rows with exact source locations: 24/24, PASS.
Rows with notation IDs and derivation obligations: 24/24, PASS.
Code-relevant primary rows with code alignment or caveat: 9/9, PASS_WITH_CAVEAT.
Broad claims without exact source location: 0, PASS.
```

### MS04 Prose Blocker

```text
This inventory does not authorize foundation chapters or Snapshot 08 because notation contract is
not yet accepted in the benchmark lane, derivation obligations are not yet accepted in the
benchmark lane, several extension/project derivations carry blockers or review debt, external code
and source witnesses retain no-run and durability caveats, and no displayed equation may be written
until notation, derivation, and code/certificate linkage gates pass.

Correct status before prose:
foundation_chapters_blocked_pending_notation_and_derivation_gates
snapshot08_blocked_pending_micro_step_sequence
```

### Required Next Safe Frontier If Accepted

```text
MS05 notation contract
```
