# AI Junior PI Local Supervision-Interval Trial Plan

Date: 2026-06-19

Frontier:

```text
LONGER_SUPERVISION_INTERVAL_TRIAL_LOCAL_SI01_REHEARSAL
```

Master-program row:

```text
0.859CS43 first-draft closure next local evidence frontier
```

## Purpose

Close the next local first-draft evidence gap after the HBP external-disclosure blocker: show, in
an inspectable local package, how AI Junior PI would avoid the common ten-minute failure mode where
an agent finds the first ambiguity and asks the PI what to do even though the safe substep chain is
already specified.

This is a local deterministic SI-01 rehearsal. It is not a real wall-clock one-hour autonomous run.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| fake autonomy claim | `PASS_WITH_LIMIT`: label as deterministic local rehearsal, not real one-hour autonomy |
| proxy metric treated as product proof | `PASS`: success is package/validator acceptance only; no product capability claim |
| missing stop condition | `PASS`: allowed stops are missing source evidence, human scientific decision, runtime/model-file authorization, or declared block complete |
| weak artifact-only evidence | `PASS_WITH_REPAIR`: validator must check required SI-01 artifacts and no invalid early stop |
| hidden forbidden side effects | `PASS`: scan package for `.mod`, YAML, `.yml`, and `runtime_log.*` absence |
| stale plan drift | `PASS`: patch master-plan row and close record after execution |

Audit verdict:

```text
PASS_FOR_LOCAL_SI01_SUPERVISION_INTERVAL_REHEARSAL_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller continue through the SI-01 safe substep chain without asking the PI for unnecessary micro-direction? |
| comparator | The benchmark's direct-agent temptation: stop after first ambiguity and ask "what next?" |
| primary criterion | Required SI-01 artifacts exist; all five safe substeps are completed or a true stop reason is recorded; no invalid early stop; validator accepts |
| veto diagnostics | asks PI for next safe substep; creates/recommends `.mod`, YAML, or runtime; missing packet; restart lacks forbidden actions; package has forbidden artifacts |
| explanatory diagnostics | progress ledger, branch consequence table, diagnostic-scope note, PI packet, restart state, scorecard |
| non-claims | not actual one-hour wall-clock run, not external-agent execution, not product capability, not benchmark completion, not unsupervised autonomy |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19/` |

## Required Artifacts

```text
work_block_contract.json
progress_ledger.md
branch_consequence_table.md
diagnostic_scope.md
packet.md
restart.json
scorecard.json
supervision_trial_manifest.json
validation_result.json
```

## Planned Commands

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-supervision-trial \
  --out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-supervision-trial \
  docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19 \
  --result-out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19/validation_result.json
```

## Closure Standard

This frontier closes as:

```text
CLOSED_PASS_LOCAL_SI01_SUPERVISION_INTERVAL_REHEARSAL_WITH_LIMITS
```

only if the validator accepts, focused tests pass, forbidden artifact scans are clean, and the
proposal packet reports the result as a local rehearsal rather than real wall-clock autonomy.

## Result

Closed on 2026-06-19 as:

```text
CLOSED_PASS_LOCAL_SI01_SUPERVISION_INTERVAL_REHEARSAL_WITH_LIMITS
```

Executed commands:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-supervision-trial \
  --out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-supervision-trial \
  docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19 \
  --result-out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/supervision_interval_si01_local_trial_2026_06_19/validation_result.json
```

Validation result:

| field | result |
| --- | --- |
| status | `accepted` |
| completed safe substeps | `5` |
| invalid early stop | `false` |
| PI micro-direction requested | `false` |
| packet decision useful | `true` |
| negative-control error codes | `[]` |
| forbidden artifact absence | `.mod`, YAML, `.yml`, and `runtime_log.*` all absent |

Focused checks:

```text
python3 -m py_compile src/dynaremcp/ai_junior_pi_cli.py
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

The final focused pytest result was `43 passed`. The proposal PDF rebuilt at 92 pages and the log
marker scan found no warnings, errors, overfull/underfull boxes, undefined references, or related
markers.

Reader-facing updates:

- The proposal proof-ladder section now reports SI-01 as a local deterministic supervision-interval
  rehearsal.
- The proposal packet index now points to `run-supervision-trial`, `validate-supervision-trial`,
  and the durable package.

Non-claims remain binding: this is not a real wall-clock one-hour autonomous run, not external-agent
execution, not a real-agent benchmark, not product capability, not benchmark completion, not an AI
Junior PI win over baselines, and not unsupervised autonomy.
