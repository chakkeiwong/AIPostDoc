Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS05 notation contract.

This review can certify only the MS05 benchmark notation-contract micro-step. It does not certify
derivation completion, model reconstruction, foundation prose readiness, BGS equation correctness,
local executable baseline, executable alignment, BGS benchmark success, Snapshot 08 authorization,
AI-PostDoc product capability, or unseen-paper benchmark execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms05_notation_contract_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_notation_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_equation_inventory.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms04_source_equation_inventory_round_01_retry_close.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_grounded_notation_contract.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/notation_provenance_review.md`

Important provenance distinction:
- `benchmark_source_ids` and `benchmark_source_equation_ids_or_locations` are controlled by the
  accepted MS04 benchmark equation inventory.
- `inherited_source_ids` and `inherited_source_equation_ids` preserve the inherited v2 notation
  provenance where available.
- It is acceptable for the benchmark columns to be broader than the inherited columns when MS04
  adds benchmark equation bridges; those bridges remain audit substrate only and must be checked
  again in MS06 derivation review before displayed equations or prose use.

Reject if:
- the MS05 contract is missing or does not define output, diagnostic criteria, default/assumption
  audit, and non-claims;
- any `NOT-*` ID referenced in the accepted MS04 source-equation inventory is missing from
  `bgs_notation_contract.md`;
- any notation row lacks benchmark source IDs;
- any notation row lacks benchmark source-equation IDs or exact benchmark source locations;
- inherited source/equation provenance is dropped or silently replaced by benchmark-only IDs;
- source-specific symbol differences, renamings, or gross/log/net/timing caveats are missing;
- lower-bound, inflation, interest-rate, habit/growth, QE, or banking ambiguities are flattened
  without derivation;
- primary, extension, and project-specific notation roles are collapsed into a composite baseline;
- BGS banking/QE/H2M notation is promoted to the primary foundation;
- inherited notation review is treated as current benchmark micro-step acceptance without this
  review;
- notation acceptance is treated as derivation completion, equation correctness, executable
  alignment, foundation prose readiness, Snapshot 08 authorization, BGS benchmark success, product
  capability, or unseen-paper benchmark acceptance;
- the next safe frontier is anything other than MS06 derivation ledger.

If accepting, state what MS05 certifies and what it does not certify, and name the next safe
frontier. If rejecting, identify the specific row IDs or missing fields that must be patched before
rerun.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### Accepted Prerequisites

```text
MS01 source registry: accepted.
MS02 code registry/certificate: accepted after retry, with no-run/cited-not-run caveats.
MS03 primary foundation choice: accepted; exactly one primary foundation BGS-PF-001.
MS04 source equation inventory: accepted after retry.
MS04 accepted notation references: NOT-001 through NOT-042.
Snapshot 08 status: not_authorized.
Product-capability status: not_claimed.
```

### MS05 Contract Summary

```text
Micro-step ID: MS05.
Layer classification: audit_substrate.
Output artifact: bgs_notation_contract.md.
Purpose: produce a benchmark-local notation contract that preserves inherited NOT IDs, maps every
notation row to benchmark source IDs and benchmark source-equation IDs, names source-specific
symbol differences, flags gross/log/net/timing/project-specific ambiguities, and keeps prose
blocked until derivation and reader-facing gates pass.
Does not certify: derivation completion; model reconstruction; foundation prose readiness; equation
correctness; code execution or executable alignment; BGS correctness; Snapshot 08 authorization;
AI-PostDoc product capability.
```

### MS05 Mechanical Checks

```text
MS04 unique notation IDs: 42.
MS05 notation rows: 42.
Rows present: NOT-001 through NOT-042.
First allowed TeX location: blocked for all 42 rows.
Inherited v2 notation provenance columns were checked against
source_grounded_notation_contract.md before this prompt.
```

### MS05 Authority Boundary

```text
Authority status: audit substrate only. This contract does not authorize derivation completion,
model reconstruction, foundation prose, Snapshot 08 prose, BGS correctness claims, local execution
claims, executable-alignment claims, or AI-PostDoc product-capability acceptance.
```

### MS05 Mapping Summary

```text
NOT-001 through NOT-003: primary-core discount/preference shock notation, BGS-SRC-001,
BGS-SEQ-001/BGS-SEQ-002 as applicable.
NOT-004 through NOT-021: primary-core or primary-plus-extension NK/SW notation, with benchmark
source/equation bridges from MS04 and inherited v2 source/equation provenance preserved.
NOT-022 through NOT-035: extension notation for Sims-Wu QE/ZLB and Smets-Wouters medium-scale
blocks; rows remain blocked and do not become primary baseline.
NOT-036 through NOT-042: BGS project-mapping notation for BGS utility, spread, central-bank
liquidity, and banking objects; rows remain project mapping and blocked before derivation.
```

### Ambiguity And Blocker Ledger

```text
gross/log/net interest-rate conversion: NOT-005, NOT-012, NOT-014, NOT-022, NOT-023;
MS06 derivation ledger must state source-specific conversion before any displayed equation.

gross/log inflation conversion: NOT-006, NOT-007;
MS06 derivation ledger must distinguish Pi, pi, and code dp.

markup sign and shock treatment: NOT-008, NOT-009, NOT-010, NOT-034, NOT-035;
MS06 must preserve code omission/sign caveats.

habit/growth normalization: NOT-016, NOT-031, NOT-036;
MS06 must not conflate h/gamma and h*gamma.

QE asset mapping: NOT-024 through NOT-029, NOT-037, NOT-038;
MS06/MS07 must distinguish Sims-Wu extension rows from BGS project rows.

banking incentive objects: NOT-040 through NOT-042;
MS06 must preserve banking primitive blocker.
```

### Minimum Floors

```text
notation symbols mapped to sources >= 90%: 42/42 rows mapped, PASS.
MS04 notation references resolved = 100%: 42/42, PASS.
symbols introduced only by agent convenience in core rows: 0, PASS.
first allowed TeX locations blocked before prose gates: 42/42, PASS.
```

### Prose Blocker And Next Safe Frontier

```text
This notation contract does not authorize foundation chapters or Snapshot 08 because derivation
obligations are not yet accepted in the benchmark lane, notation rows preserve source-specific
unit and timing ambiguities that require derivation, extension and project-specific rows include
BGS/QE/banking blockers, and no displayed equation may be written until notation, derivation, and
code/certificate linkage gates pass.

Correct status before derivation:
foundation_chapters_blocked_pending_derivation_ledger
snapshot08_blocked_pending_micro_step_sequence

Correct next safe frontier if accepted:
MS06 derivation ledger.
```
