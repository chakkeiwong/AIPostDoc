# Blocked Versus Hypothesis-Family Clarification

Date: 2026-05-17
Trigger: user review after final full-program audit

## Clarification

In this program, `blocked` must never mean "the agent stops thinking." It means:

```text
blocked from singleton promotion or final claim.
```

For forensic macro-finance work, a blocked singleton claim should normally become a hypothesis
family:

```text
candidate worlds -> assumptions -> derivations -> witness tests -> rejected worlds -> surviving
worlds -> ranked model portfolio.
```

## Correct Interpretation Of Current Status

| Phrase | Wrong interpretation | Correct interpretation |
| --- | --- | --- |
| full household C.52-C.57 blocked | cannot continue household work | cannot promote one full household chapter yet; build multiple household worlds |
| full BGS model blocked | no model can be written | no single corrected model is admitted; build a portfolio of candidate models |
| final C.57 typo claim blocked | cannot discuss C.57 | cannot assert final author error; keep typo, hidden-normalization, and source-witness worlds |
| Phase 10 blocked | no report work can continue | no final thesis assembly; Phase 10a chapter/candidate-world research should continue |

## New Governance Rule

Whenever a phase labels a research item `blocked`, it must also say one of:

- `blocked_from_final_claim_but_candidate_worlds_remain`;
- `blocked_after_all_safe_candidate_worlds_rejected`;
- `blocked_by_permission_or_safety`;
- `blocked_by_missing_private_or_large_evidence`;
- `blocked_by_tool_absence_with_tool_requirement_recorded`.

The default should be:

```text
blocked_from_final_claim_but_candidate_worlds_remain
```

unless the evidence proves otherwise.

## Required Future Behavior

For full household C.52-C.57:

- formulate `HH-DIVIDE-GAMMA`, `HH-MULTIPLY-GAMMA`, `HH-HIDDEN-NORMALIZATION`,
  `HH-RANK-H2M-SPLIT`, and `HH-REPRESENTATIVE-REDUCTION` worlds;
- derive each feasible world from primitives;
- compare each world to C.52-C.57, YAML, diagnostic branches, and literature templates;
- admit local propositions and reject impossible worlds.

For the full BGS model:

- maintain a model-world portfolio rather than waiting for a single corrected model;
- each world must list equations, closures, excluded blocks, assumptions, pros, cons, diagnostics,
  data implications, and TFP implications.

For C.57:

- keep `C57-TYPO-HGAMMA`, `C57-DIFFERENT-NORMALIZATION`, `C57-GAMMA-ONE-APPROXIMATION`, and
  `C57-SOURCE-WITNESS-ERROR` as explicit worlds until tested or rejected.

## Tool-Design Lesson

The AI-postdoc toolchain needs a status schema that distinguishes:

- "not final-claimable";
- "candidate worlds remain";
- "world rejected";
- "world survived";
- "portfolio ready for next diagnostics";
- "human judgment needed after evidence memo."

Without this distinction, agents overuse "blocked" and accidentally behave like auditors rather
than forensic researchers.

## Automatic Continuation Clarification

The same distinction applies to execution control. A statement such as "next best move: continue
Phase 10a" is not a stopping point. It is the next action in the active research loop. The agent
should continue automatically until the stated iteration budget is exhausted or a true veto fires.

For the current Trial-2 Phase 10a loop, the max computation iteration is ten. A single accepted
narrow household package uses one substantive iteration; it does not exhaust the budget and does
not authorize Phase 10 final assembly. The next safe action is therefore another Phase 10a
candidate-world package, with banking C.71/C.76 as the current highest-value target because it is
central to the QE mechanism.

Stopping after writing a "recommended next prompt" is allowed only for a status-only user request,
for budget exhaustion, or for a veto. Otherwise the recommendation must be executed.
