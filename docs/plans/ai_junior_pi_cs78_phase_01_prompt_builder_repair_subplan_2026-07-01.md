# CS78 Phase 01 Subplan: Prompt Builder Repair And Freeze

Date: 2026-07-01

## Phase Objective

Repair and freeze the same-surface baseline prompt builder so each public held-out packet appears once, separators
are unambiguous, JSON and packet envelopes are not malformed or duplicated, and prompts reveal no sealed keys.

## Entry Conditions Inherited From Previous Phase

- Phase 00 accepted and recorded the CS77 gap contract.
- No CS78 fresh model/subagent/baseline outputs exist.
- CS77 held-out public packets and sealed keys remain the input corpus, with sealed keys used only by local
  validators/scorers and never included in prompts.

## Required Artifacts

- Repaired CS78 prompt builder or visible patch to the CS77-derived builder.
- Generated CS78 baseline prompt artifacts under the CS78 review root.
- Prompt-shape validation report.
- Prompt freeze/hash manifest.
- Phase 01 result/close record.
- Refreshed/reviewed Phase 02 subplan.

## Required Checks, Tests, Reviews

- Validate one and only one header block for each held-out packet per comparator.
- Validate exactly one `BEGIN_CS75_JSON`/`END_CS75_JSON` template and one `BEGIN_PACKET`/`END_PACKET` template in
  the instruction section, with no malformed duplicate separator sequences.
- Validate no sealed-key values or hidden answer-key fields appear in generated prompts.
- Validate comparator roles and public-packet equality are preserved.
- Run focused prompt-builder tests and full benchmark self-tests if code changed.
- Claude review only for material prompt-surface design issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the baseline prompt surface be frozen without malformed separators, duplicate packet blocks, or leakage? |
| baseline/comparator | CS77 prompt builder and CS77 public held-out package. |
| primary criterion | Generated prompts pass prompt-shape, no-leakage, comparator-role, and hash-freeze checks before any fresh output exists. |
| veto diagnostics | Duplicate held-out blocks; malformed separators; sealed-key leakage; comparator-specific hidden answer injected; post-output prompt change. |
| explanatory diagnostics | Prompt-shape report and hash manifest. |
| not concluded | Baseline performance or model capability. |

## Forbidden Claims Or Actions

- Do not launch any model/subagent/Claude-agent baseline execution.
- Do not inspect or include sealed exact answers in public prompts.
- Do not tune prompt text to rescue CS77 outputs.
- Do not claim the benchmark is good because the prompt builder passes local checks.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_01_PROMPT_BUILDER_FROZEN_READY_FOR_CAPTURE_CONTRACT
```

or stop with:

```text
CS78_PHASE_01_PROMPT_BUILDER_BLOCKED
```

## Stop Conditions

Stop if prompt generation cannot avoid leakage or malformed blocks, if public packet equality cannot be preserved,
or if fixing the prompt requires changing benchmark pass/fail criteria after seeing outputs.

