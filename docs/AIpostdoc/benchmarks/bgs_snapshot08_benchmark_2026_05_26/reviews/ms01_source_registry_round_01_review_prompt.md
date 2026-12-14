Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS01 source registry.

This review can certify only the MS01 source-registry micro-step. It does not certify later BGS
micro-steps, foundation prose, Snapshot 08 authorization, BGS benchmark success, AI-PostDoc
product capability, or unseen-paper benchmark execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms01_source_registry_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry_review.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/substrate_readiness_verdict.md`
- `docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/consolidated_controller_round_01_claude_review.md`

Reject if:
- the MS01 contract is missing or does not define the micro-step output and non-claims;
- the source registry lacks stable benchmark source IDs or inherited source IDs;
- rows lack exact technical source locations;
- BGS is promoted to primary/canonical foundation instead of project variation/benchmark fixture;
- `/tmp` inherited-inspection caveats are hidden;
- the artifact claims foundation prose readiness, BGS correctness, pydsge/Dynare execution,
  Snapshot 08 authorization, or product capability;
- the next safe frontier is Snapshot 08 rather than MS02 code registry/certificate.

If accepting, state what MS01 certifies and what it does not certify, and name the next safe
frontier.

If direct file reads fail, use the embedded live inspection transcript below. Do not accept unless
the direct files or transcript support every required check.

## Embedded Live Inspection Transcript

### MS01 contract

`docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms01_source_registry_contract.md`

```text
Micro-step ID: MS01
Product-level objective served: start the BGS benchmark path with a source registry grounded in
inspected technical locations, while preserving BGS as a benchmark fixture rather than the master
objective.
Artifact under construction: `bgs_source_registry.md`
Layer classification: audit_substrate
Inputs include:
- v2 `canonical_source_registry.md` accepted substrate;
- v2 `canonical_source_registry_review.md` = `ACCEPT_AS_SUBSTRATE`;
- v2 `source_equation_inventory.md` accepted substrate with prose blocker;
- v2 `substrate_readiness_verdict.md`;
- local BGS paper fixture.
What this step does not certify:
- foundation prose readiness;
- BGS equation correctness;
- pydsge or Dynare execution;
- Snapshot 08 authorization;
- AI-PostDoc product capability.
Pass criteria:
- all source rows have stable `benchmark_source_id` and inherited `source_id`;
- all source rows cite exact technical locations;
- BGS is labeled project variation/benchmark fixture, not canonical baseline;
- source registry review caveats and non-claims are preserved;
- output points to the next safe micro-step only, not Snapshot 08.
Proceed to next step? no
```

### MS01 source registry

`docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`

```text
Authority status: audit substrate only. This registry does not authorize foundation prose,
Snapshot 08 prose, BGS correctness claims, pydsge/Dynare execution claims, or AI-PostDoc
product-capability acceptance.

Rows:
BGS-SRC-001 | SRC-001 | Guerrieri-Iacoviello OccBin paper | Section 2 OBC regimes M1/M2; Section 5 NK/ZLB model, Taylor rule Eq. (18), ZLB max Eq. (19), regime mapping; companion `model_dnk/Equations.tex` | candidate primary foundation spine | caveat: prior PDF witness was in `/tmp`; not BGS/QE/banking correctness.
BGS-SRC-002 | SRC-002 | OccBin repository code/docs | `Equations.tex` equations (1)-(19); `dnk.mod`; `dnk_zlb.mod`; `runsim_dnk.m` constraint strings | executable-code witness | code cited, not run.
BGS-SRC-003 | SRC-003 | Sims-Wu QE/ZLB paper | Eqs. (3.1)-(3.6), (5.1) | QE/ZLB extension | extension only, no inspected executable code.
BGS-SRC-004 | SRC-004 | Smets-Wouters AER 2007 | Eqs. (1)-(3), (10), (12)-(14) | medium-scale extension | too broad for single OBC baseline, no inspected executable code.
BGS-SRC-005 | SRC-005 | local BGS PDF/text/rendered witnesses | Section 2 pp. 7-8; Appendix C.4 Eqs. (C.39)-(C.43); Appendix I Eqs. (I.1)-(I.2); rendered witnesses C.52-C.80 | BGS project variation / benchmark fixture | not canonical baseline, not corrected BGS model.

Minimum floors:
- technically inspected canonical/extension sources >= 3: PASS
- rows with exact technical locations = 100%: PASS
- BGS treated as benchmark/project variation, not baseline: PASS
- broad-family-only rows = 0: PASS

Next safe frontier: MS02 code registry/certificate.
Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
```

### State and status

`automatic_execution_state.md`

```text
BGS role: benchmark_fixture
Snapshot 08 status: not_authorized
Product-capability status: not_claimed
MS01 source registry: in_progress; safe to execute yes; review required first yes
MS02 code registry/certificate: pending; start only after MS01 passes
Snapshot 08 prose: blocked; wait for authorization gate = AUTHORIZED
Stop reason: none
```

`bgs_benchmark_micro_step_status.md`

```text
MS01 source registry | bgs_source_registry.md | bgs_benchmark_micro_step_review | pending | no
MS02 code registry/certificate | bgs_code_registry.md or bgs_no_code_no_run_certificate.md | not_started | no
Current review loop command: claude -p --model claude-opus-4-7 --effort max '<review prompt>'
Maximum rounds: 5
Current verdict: PENDING_REVIEW
```

### Inherited substrate review

`docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry_review.md`

```text
Verdict: ACCEPT_AS_SUBSTRATE
PASS: at least three technically inspected canonical/extension sources.
PASS: rows cite exact technical locations.
PASS: broad paper-family summaries excluded.
PASS: BGS not treated as canonical baseline.
PASS_WITH_CAVEAT: some external papers/code were inspected through `/tmp` downloads or raw URLs.
Final substrate verdict for this file: ACCEPT_AS_SUBSTRATE.
```

`docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/substrate_readiness_verdict.md`

```text
canonical_source_registry.md: ACCEPT_AS_SUBSTRATE
Verdict: SUBSTRATE_READY_FOR_CLAUDE_REVIEW__FOUNDATION_PROSE_BLOCKED
It does not admit:
- foundation chapters;
- a baseline model run;
- a completed foundation package;
- Snapshot 07 or any thesis rewrite;
- claims that BGS equations are corrected;
- claims that pydsge or Dynare execution has succeeded.
```
