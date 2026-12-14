# AI-PostDoc Master Plan Phase 0.5 Prologue Compiler Patch

Date: 2026-05-30

Status: execution patch under review

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_master_plan_phase_0_5_prologue_compiler_decision_plan_2026-05-30.json
```

## Objective

Patch the AI-PostDoc master program so the best non-authoritative Phase -1 narrative prototype can
be used as executable document-generation input. The patch adds a stage between Phase 0 and formal
governance:

```text
Phase 0.5: Prologue Integration / Reader Contract Compiler
```

This phase turns a clear outsider-facing narrative into a prologue draft, reader contract, and body
architecture. It does not certify product progress, thesis progress, BGS correctness, proposal
acceptance, implementation readiness, production readiness, product-capability acceptance, or
monograph completion.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the master program make the clear Phase -1 narrative usable as document source code without letting it become fake progress? |
| baseline/comparator | Current patched master program has Phase -1 and Phase 0 but no prologue/body compiler stage. |
| primary pass criterion | Master program contains Phase 0.5 with required outputs, pass/fail gate rows, non-authority boundaries, and controller-stage placement before Stage 1. |
| veto diagnostics | Veto if Phase 0.5 can claim progress by itself; if body architecture is not derived from the prologue/reader contract; if private vocabulary can replace reader-facing language; if Checkbox Opera is not a regression fixture for prologue-source behavior; if review order can bypass blind fresh-reader reaction. |
| explanatory diagnostics | Claude may comment on wording, naming, or whether Phase 0.5 should be called compiler or integration; these are explanatory unless they expose a bypass. |
| non-conclusions | No BGS correctness, product acceptance, implementation readiness, production readiness, thesis progress, product-capability acceptance, proposal acceptance, or monograph completion. |
| preserved artifact | This patch plan, Decision Kernel JSON, patched master program, updated regression fixture, review prompt, and Claude review result or review-pending note. |

## Skeptical Plan Audit

| risk | audit verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | baseline is the already patched Phase -1/Phase 0 master program |
| proxy metric as promotion | PASS | clarity/prologue quality cannot certify formal progress |
| missing stop condition | PASS | stop after validation, patch, fixture update, review prompt, and Claude review/result |
| unfair comparison | PASS | compares formal body to its own selected narrative prototype, not to a generic funny essay |
| hidden assumption | PASS with control | assumes a Phase -1 prototype exists or is produced; Phase 0.5 must name selected source |
| stale context | PASS | uses the 2026-05-30 master program and accepted Phase -1 review |
| artifact would not answer question | PASS | master-program patch changes controller behavior directly |

The plan survives audit because it changes the executable controller, not merely the prose around
the controller.

## Required Patch

Patch `docs/plans/ai_postdoc_master_program_2026-05-25.md` to add:

- Phase 0.5 after Phase 0 and before formal governance.
- Required outputs:
  - selected narrative prototype;
  - prologue draft;
  - reader contract;
  - body architecture derived from the prologue;
  - trace/evidence demotion map;
  - formal-body clarity comparison;
  - prologue-to-body consistency gate.
- Hard rule:

```text
The formal body must answer the questions raised by the prologue in the same reader-facing
language. If the body requires private vocabulary to understand the prologue thesis, the body
fails.
```
- A live Prologue-to-Body Consistency Gate with filled rows for prologue questions, body answer
  locations, same-language answers, private-vocabulary veto, evidence placement, old-scaffold
  drift, and unresolved-question verdicts.

Patch the Checkbox Opera regression fixture so future reviews must test whether the clear
narrative can be used as prologue source and whether the formal body rebuilds around it.

## Execution Plan

1. Add the Decision Kernel JSON and validate it.
2. Patch the master program.
3. Update the Checkbox Opera fixture.
4. Create a hostile Claude review prompt asking Claude to reject the patch before accepting it.
5. Run Claude review autonomously under the repo review policy.
6. Patch and rerun within budget if Claude finds a material bypass.

## Review Budget

Maximum Claude rounds: 2.

Review target:

```text
master_plan_phase_0_5_prologue_compiler_review
```

Stop conditions:

- `ACCEPT` under governance-patch-only scope;
- `REJECT` after round 2 with no safe same-turn repair;
- review infrastructure unavailable after retry, recorded as `review_pending`.

## Non-Claims

This patch is planning/governance repair only. It does not claim:

- BGS correctness;
- product proposal acceptance;
- implementation readiness;
- production readiness;
- thesis progress;
- AI-PostDoc product-capability acceptance;
- monograph completion.
