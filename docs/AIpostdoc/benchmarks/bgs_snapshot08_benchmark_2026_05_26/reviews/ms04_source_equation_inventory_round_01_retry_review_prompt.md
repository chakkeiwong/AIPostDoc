Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS04 source equation inventory, round 01 retry after a valid narrow rejection.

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
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms04_source_equation_inventory_round_01_claude_review.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms04_source_equation_inventory_round_01_codex_response.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms04_source_equation_inventory_round_01_close.md`

Round 01 valid rejection to check:

```text
Rows BGS-SEQ-010 through BGS-SEQ-018 used weak code-caveat wording such as "no inspected
Sims-Wu code" or "no inspected SW code". They needed explicit benchmark-lane no-code/no-run and
cited-not-run caveat text.
```

Reject if:
- the round 01 defect is not fixed in rows `BGS-SEQ-010` through `BGS-SEQ-018`;
- any of those rows still lacks explicit text saying no benchmark code-block witness is available;
- any of those rows still lacks explicit cited-source-only support text;
- any of those rows still lacks explicit benchmark-lane no-code/no-run/cited-not-run caveat text;
- any of those rows still lacks explicit non-certification of local execution or executable
  alignment;
- the retry patch changes stable benchmark IDs, inherited source IDs, source locations, notation
  IDs, derivation obligation IDs, row roles, or extension gap IDs incorrectly;
- the inventory hides MS01/MS02 caveats, especially cited-not-run and no-run caveats;
- inherited v2 substrate acceptance is treated as current benchmark micro-step acceptance without
  this review;
- derivation obligations, notation linkage, code execution, or equation correctness are treated as
  already complete;
- the artifact authorizes foundation prose, Snapshot 08, BGS correctness, local execution, BGS
  benchmark success, product capability, or unseen-paper benchmark acceptance;
- the next safe frontier is anything other than MS05 notation contract.

If accepting, state what MS04 certifies and what it does not certify, confirm the round 01 defect
was fixed, and name the next safe frontier. If rejecting, identify the specific row IDs or missing
artifact fields that must be patched before rerun.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### Round 01 Review Status

```text
Round 01 verdict: REJECT.
Defect: BGS-SEQ-010 through BGS-SEQ-018 needed explicit benchmark-lane no-code/no-run/cited-not-run
caveat text instead of weak "no inspected code" wording.
Round 01 close status: valid_micro_step_reject_patch_required.
```

### Patched Extension Rows

```text
BGS-SEQ-010 | SEQ-010 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.1) | extension | NOT-005, NOT-007, NOT-011, NOT-013, NOT-022 | DER-010 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-004
BGS-SEQ-011 | SEQ-011 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.3) | extension | NOT-005, NOT-012, NOT-014, NOT-023 | DER-011 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-005
BGS-SEQ-012 | SEQ-012 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.4) | extension | NOT-024, NOT-025, NOT-026, NOT-027 | DER-012 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-006
BGS-SEQ-013 | SEQ-013 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eqs. (3.5)-(3.6) | extension | NOT-025, NOT-026, NOT-028 | DER-013 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-007
BGS-SEQ-014 | SEQ-014 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 5, Eq. (5.1) | extension | NOT-007, NOT-011, NOT-025, NOT-028, NOT-029 | DER-014 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-008
BGS-SEQ-015 | SEQ-015 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (1) | extension | NOT-011, NOT-016, NOT-030 | DER-015 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-009
BGS-SEQ-016 | SEQ-016 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (2) | extension | NOT-001, NOT-004, NOT-005, NOT-007, NOT-031 | DER-016 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-010
BGS-SEQ-017 | SEQ-017 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (3) | extension | NOT-017, NOT-032, NOT-033 | DER-017 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-011
BGS-SEQ-018 | SEQ-018 | BGS-SRC-004 | BGS-PF-001 | SW Eqs. (10), (13), (14) | extension | NOT-005, NOT-007, NOT-011, NOT-034, NOT-035 | DER-018 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-012
```

### Preserved MS04 Bounds

```text
Authority status: audit substrate only. This inventory does not authorize notation-contract
acceptance, derivation completion, model reconstruction, foundation prose, Snapshot 08 prose, BGS
correctness claims, local execution claims, or AI-PostDoc product-capability acceptance.

Minimum floors remain:
- rows with benchmark and inherited equation IDs: 24/24;
- rows with exact source locations: 24/24;
- rows with notation IDs and derivation obligations: 24/24;
- primary-core rows remain BGS-SEQ-001 through BGS-SEQ-009;
- extension rows remain BGS-SEQ-010 through BGS-SEQ-018;
- project-mapping rows remain BGS-SEQ-019 through BGS-SEQ-024.

Correct next safe frontier if accepted:
MS05 notation contract.
```
