# AI Junior PI CS53/CS54 Visible Gated Execution Runbook

Date: 2026-06-21
Status: `CS54_READY_CLAUDE_REVIEW_ACCEPTED_AFTER_EXPLICIT_DISCLOSURE_APPROVAL`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook must not launch a detached or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

## Program

Controller setup program:

```text
docs/plans/ai_junior_pi_deep_mechanism_autopsy_russian_doll_master_program_2026-06-21.md
```

Actual execution frontier:

```text
CS54_EXECUTE_DEEP_MECHANISM_AUTOPSY_PHASES_UNDER_CS53
```

Execution ledger for CS54:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_visible_execution_ledger_2026_06_21.md
```

Stop handoff:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_stop_handoff_2026_06_21.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the BGS/proposal-writing failure history be converted into buildable AI Junior PI mechanisms and Russian-doll proposal expansion substance? |
| baseline/comparator | Updated 96-page v0 after CS52 and the current proof-ladder/benchmark/tool evidence. |
| primary criterion | Phase results identify mechanisms, build objects, benchmark tests, and proposal expansion consequences. |
| veto diagnostics | Slogans, BGS lore, governance theater, weak baselines, missing tests, or no proposal consequence. |
| not concluded | No final proposal, funding readiness, product capability, benchmark win, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization. |

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, append ledger entry.
2. `EXECUTE_MINIMAL`: inspect local artifacts and write only the required result.
3. `ASSESS_GATE`: compare result with pass criterion and vetoes.
4. `REPAIR_LOOP`: patch fixable blockers in same result; use Claude review when material.
5. `ADVANCE_OR_STOP`: continue to next phase unless a valid stop appears.

## Timebox And Continuation

CS54 should execute for a target block of 2-4 hours, subject to the valid stop rules in the master
program. The phase budgets are:

```text
Phase 0: 20-30 min
Phase 1: 45-60 min
Phase 2: 45-60 min
Phase 3: 35-45 min
Phase 4: 35-45 min
Phase 5: 25-35 min
```

If the run cannot finish all phases, it must close with the exact next phase, missing artifact,
and reason. It must not stop merely because a phase result was written.

## Mandatory Output Schemas

Phase 1 and Phase 2 use the master-program mechanism card schema. Phase 3 uses the build-row schema
with object fields, transitions, invariant, input/output packets, and baseline-failure contrast.
Phase 4 uses the POC scoring schema. Phase 5 uses the same-v0 patch map and exhibit/appendix
schema.

## Claude Review Template

Use Claude only as a reviewer. The prompt must say:

```text
READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review the CS53 master program, phase subplans, and runbook.

Check:
- Does this support multi-hour progress rather than another micro-step?
- Are baselines fair?
- Do phases hand off real evidence?
- Does the plan force buildable mechanisms and benchmark tests?
- Does it avoid slogans, private BGS lore, and governance theater?
- Does it preserve v0 as canonical and avoid short-candidate regression?
- Are stop conditions valid?

Findings first. End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
```

If external Claude review is blocked by disclosure policy, record:

```text
CLAUDE_EXTERNAL_REVIEW_BLOCKED_PENDING_EXPLICIT_DISCLOSURE_APPROVAL
```

Then run Codex skeptical self-audit plus a local independent read-only review if available. Do not
claim Claude acceptance.

## Close

The CS53 setup closes after Claude review converges, after five rounds with a precise blocker, or
after the external Claude boundary is recorded and local review blockers are patched.

The CS54 execution closes only after Phase 0-5 results exist, or after a valid stop handoff names
the exact open phase and continuation frontier.
