# Claude Common-Sense Review Prompt: Six-Primitives Proposal Rewrite

You are a read-only reviewer. Do not edit files, run commands, create artifacts, or certify product,
implementation, funding, panel, thesis, scientific, BGS, runtime, `.mod`, YAML, or unsupervised
autonomy readiness.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Please read these files:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/execution_subplan.md
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/local_focused_checks.md
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
docs/AIpostdoc/reviews/product_function_set_red_blue_design_gate_2026_06_12/red_blue_function_set_decision.md
```

Context:

The old proposal presented eight Workbench functions that began as a plausible brainstorm. A
red/blue design gate later found convergence with independent design and external-source patterns,
but recommended repairing the top-level architecture into six primitives:

```text
Contract Register
Decision Boundary and Claim Gate
Durable State and Handoff Ledger
Drift / Blocker Analyzer and Safe Repair Loop
Human Decision Inbox
Evaluation and Negative-Control Fixture Support
```

The current proposal is a same-proposal repair. It should:

1. Present the mature six-primitives architecture rather than the old eight-function brainstorm.
2. Preserve the human, persuasive, professional voice the user wanted.
3. Answer the skeptical reviewer who says this is just a templated prompt, skill file, or checklist.
4. Include a set-level answer to "why these six?"
5. Avoid turning internal governance residue into proposal body material.
6. Avoid overclaiming product capability, implementation readiness, panel/funding readiness, BGS
   correctness, runtime/model-file authorization, or unsupervised autonomy.

Review questions:

1. Does the six-primitives rewrite improve design credibility compared with a one-off function list?
2. Does it remain human-readable and emotionally alive enough for a skeptical senior professor or
   industrial practitioner?
3. Does the proposal seriously answer "why not just Claude plus a templated prompt and skill file?"
4. Does `Why These Six` give enough set-level defense without burdening the reader with process
   residue?
5. Are there any fixable issues that should be repaired before closing row `0.859AM`?

Required response format:

```text
VERDICT: ACCEPT_WITH_LIMITS | REPAIR_REQUIRED | REJECT

Summary:
<2-5 sentences>

Strengths:
- ...

Fixable issues before close:
- ... or NONE

Overclaim or boundary risks:
- ... or NONE

Recommended next frontier:
<one bounded next action, not a broad program>
```
