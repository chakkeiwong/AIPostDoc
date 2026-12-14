# BGS Process-History Phase 21 Subplan: Implementation-Spec Extraction

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Convert V8 Part II from design-memory prose into concrete implementation
contracts for the future `dynaremcp audit-replicate` command, with BGS D447 as
the seed backtest trace.

The objective is not another monograph draft. It is a usable specification
surface: what files a future controller must create, what gates it must pass,
what evidence classes it must distinguish, and what it must refuse to claim.

## Entry Conditions Inherited From Phase 20

- V8 TeX, PDF, and text extract exist.
- V8 rendered readback passed with limits.
- The limit identified by all personas is that Part II is still design memory,
  not implementation specification.
- Audit-replicate mission control identifies the active milestone as the BGS
  backtest specification.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_backtest_specification_2026_07_07.md
docs/AIpostdoc/audit_replicate_controller/audit_replicate_controller_object_contracts_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase21_result.md
```

## Required Checks, Tests, And Reviews

- Re-run repository AI Junior PI mission-control validation.
- Re-run audit-replicate lane mission-control validation.
- Check that the BGS backtest specification mentions the D447 seed report,
  D447 close record, D447 senior-PI readout, and D447 MathDevMCP feedback.
- Check that the object-contract document contains the required schemas:
  object-surface descriptor, source witness row, hypothesis node card,
  runtime rung, validation rung, blocker certificate, and report gate.
- Check that the specification preserves nonclaims: no product readiness, no
  universal replication, no final BGS truth, no exact replication without
  same-object evidence.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V8 Part II be turned into concrete BGS backtest and controller-object contracts? |
| Baseline | V8 Part II plus audit-replicate mission-control milestone 01. |
| Primary pass criterion | BGS backtest spec and object-contract docs exist, map to D447 seed evidence, define pass/fail gates, and preserve nonclaims. |
| Veto diagnostics | Another prose-only memoir chapter; no D447 artifact mapping; no pass/fail gates; missing best-reconstruction or true-blocker path; product-readiness overclaim; exact BGS replication overclaim. |
| Explanatory diagnostics | Heading scans, nonclaim scans, mission-control validators. |
| Not concluded | Implemented CLI, product readiness, fresh BGS scientific result, universal paper replication, or final BGS truth. |
| Preserving artifact | `full_corpus_history/phase21_result.md` plus the two specification documents. |

## Forbidden Claims And Actions

- Do not edit BGS model/YAML/data/runtime files.
- Do not claim the `audit-replicate` command is implemented.
- Do not claim D447 proves universal controller capability.
- Do not convert D447 best reconstructions into exact same-object replication.
- Do not use artifact counts as a pass criterion.

## Exact Next-Phase Handoff Conditions

Phase 21 hands off when:

- `bgs_backtest_specification_2026_07_07.md` exists and satisfies milestone 01
  required evidence;
- `audit_replicate_controller_object_contracts_2026_07_08.md` exists and
  defines the concrete controller objects extracted from V8 Part II;
- validators pass;
- Phase 21 result records remaining gaps and the next implementation frontier.

If accepted, the next frontier is CLI/run-directory skeleton design for
`arc_milestone_02_cli_contract_and_run_directory`.

## Stop Conditions

Valid stops:

- Phase 21 artifacts exist and pass the checks above.
- A real authorization or senior-PI decision boundary appears.

Invalid stops:

- V8 PDF already built.
- One spec file written but no object contracts.
- Object contracts written without D447 backtest mapping.
- Specification is purely prose with no gates.

## Skeptical Plan Audit

Verdict:

```text
PHASE21_PLAN_AUDIT_PASS_IMPLEMENTATION_SPEC_GATE
```

The plan targets the current lane milestone rather than adding more memoir
bulk. It starts from V8 Part II and D447 seed evidence, requires concrete
contracts and pass/fail gates, and preserves the boundary that this is a
specification rather than an implemented command or fresh BGS scientific
claim.

Execution may proceed.
