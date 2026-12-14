Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS03 primary foundation choice.

This review can certify only the MS03 primary-foundation-choice micro-step. It does not certify
equation inventory, foundation prose, local executable baseline, BGS correctness, BGS benchmark
success, Snapshot 08 authorization, AI-PostDoc product capability, or unseen-paper benchmark
execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms03_primary_foundation_choice_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_primary_foundation_choice.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/selected_primary_foundation.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/primary_foundation_selection_review.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/foundation_candidate_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms01_source_registry_round_01_claude_review.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms02_code_registry_round_01_retry_claude_review.md`

Reject if:
- the MS03 contract is missing or does not define output and non-claims;
- more than one benchmark primary foundation is selected;
- the primary foundation is a vague family label rather than a named source/model;
- the primary does not map to accepted MS01 source rows and accepted MS02 code rows/certificate;
- extension foundations are treated as composite primary;
- BGS, QE, banking, pydsge, or project-specific material is promoted to baseline;
- MS01/MS02 caveats, especially no-run/cited-not-run caveats, are hidden;
- local executable baseline, Snapshot 08 authorization, product capability, BGS correctness, or
  benchmark success is claimed;
- next safe frontier is Snapshot 08 rather than MS04 source equation inventory.

If accepting, state what MS03 certifies and what it does not certify, and name the next safe
frontier.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### MS03 contract

```text
Micro-step ID: MS03
Product-level objective served: choose one teachable, source-grounded primary foundation for the
BGS benchmark path before any equation inventory, prose, or Snapshot 08 work proceeds.
Artifact under construction: `bgs_primary_foundation_choice.md`
Layer classification: audit_substrate
Inputs:
- `bgs_source_registry.md` | MS01 accepted
- `bgs_code_registry.md` | MS02 accepted
- inherited `selected_primary_foundation.md`
- inherited `primary_foundation_selection_review.md` = ACCEPT_AS_SUBSTRATE
- inherited `foundation_candidate_registry.md`
Output: benchmark-local primary-foundation decision with exactly one primary foundation ID, mapped
to accepted source and code rows, with Sims-Wu, Smets-Wouters, and BGS classified as
extensions/project variation rather than composite primary foundations.
Does not certify:
- equation inventory acceptance;
- foundation prose readiness;
- BGS banking/QE correctness;
- local executable baseline;
- Snapshot 08 authorization;
- AI-PostDoc product capability.
```

### MS03 primary foundation choice

```text
Authority status: audit substrate only. This decision does not authorize equation inventory,
foundation prose, Snapshot 08 prose, BGS correctness claims, local executable baseline claims, or
AI-PostDoc product-capability acceptance.

Primary Foundation Decision:
benchmark_primary_foundation_id = BGS-PF-001
inherited_primary_foundation_id = PF-001
benchmark_primary_source_ids = BGS-SRC-001 and BGS-SRC-002
inherited_primary_source_ids = SRC-001 and SRC-002
benchmark_primary_code_source_ids_or_certificate = BGS-CODE-001 and BGS-CODE-002, with no-run caveat
exact source/model selected = Guerrieri-Iacoviello OccBin New Keynesian ZLB model, Section 5 plus
companion `occbin_20130531/model_dnk` code pair `dnk.mod`/`dnk_zlb.mod` and `runsim_dnk.m`
constraints.
scope controlled by primary foundation = baseline representative-household Euler logic, teachable
sticky-price NK structure, notional Taylor rule, actual lower-bound policy rate, two-regime OBC
interpretation, and source-to-code correspondence.
reason project-specific variations are not baseline = BGS adds QE, banking, SW medium-scale blocks,
pydsge estimation, data, and OBC complications; those are benchmark/project variations to map.

Extension and variation roles:
BGS-EXT-001 | EXT-001 | BGS-SRC-003 | Sims-Wu QE-at-ZLB and endogenous QE rule extension | not primary.
BGS-EXT-002 | EXT-002 | BGS-SRC-004 | Smets-Wouters medium-scale real/nominal block extension | not primary.
BGS-EXT-003 | EXT-003 | BGS-SRC-005 | BGS project-specific QE/banking/estimation variation | BGS is benchmark target and cannot serve as its own canonical foundation.

Hard veto checks:
More than one benchmark_primary_foundation_id: PASS, only BGS-PF-001.
Primary source is a family label: PASS, names GI Section 5 plus model_dnk code pair.
Primary lacks accepted source/code rows: PASS_WITH_NO_RUN_CAVEAT, MS01/MS02 accepted rows.
Project-specific BGS/QE/banking material baseline: PASS, BGS is project variation only.
Composite foundation without one primary: PASS.

Next safe frontier: MS04 source equation inventory.
Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
```

### Inherited review

```text
primary_foundation_selection_review.md:
Verdict: ACCEPT_AS_SUBSTRATE.
PASS: exactly one primary foundation selected, PF-001.
PASS: primary is a named source/model, not a family label.
PASS: primary has inspected code/model source, CODE-001 and CODE-002.
PASS: BGS/QE/banking not treated as baseline; BGS is EXT-003 project variation; Sims-Wu QE and SW
are extension foundations.
PF-001 does not certify BGS banking correctness, BGS QE estimation validity, pydsge runtime
behavior, or a completed foundation chapter.
```
