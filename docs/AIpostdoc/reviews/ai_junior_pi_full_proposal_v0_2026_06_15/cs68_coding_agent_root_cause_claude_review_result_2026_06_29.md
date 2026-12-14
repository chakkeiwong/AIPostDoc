# CS68 Claude Read-Only Review Result

Date: 2026-06-29

Target:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs68_coding_agent_root_cause_theory_2026_06_29.tex`
- placement in `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`

Reviewer: Claude Code read-only reviewer, skeptical funding-panel persona.

Verdict:

```text
ACCEPT_WITH_LIMITS
```

## Review Summary

Claude judged the new CS68 material substantially better than generic governance prose. The review said
the chapter answers the panel's core question better than before by identifying the repeated failure as:

```text
the agent can say the caution without making the caution control the next action
```

The review found the placement appropriate because the main proposal asks what exactly stops recurrence
immediately before the new inserted chapter.

## Exact Review Text

```text
Verdict: ACCEPT_WITH_LIMITS

This new material is substantially better than generic agent-governance prose. It does answer the panel's
core question better than before: it identifies a repeated failure pattern as "the agent can say the
caution without making the caution control the next action" and it translates that into concrete
controller objects, gates, side-effect absences, and trap-style benchmarks. The placement also works: the
main proposal explicitly sets up the "what exactly stops recurrence?" question immediately before the
insertion, so the chapter lands where a skeptical reviewer would want it.

Top issues and repairs:

1. Root causes are good, but still partly over-generalized. Add a compact mapping table: each root cause
   to one concrete failure from the two case studies, one blocked action class, and one proposed
   controller mechanism.
2. Action authority is improved in theory, but the proposal still needs one sharper "why this cannot be
   bypassed" explanation. Add one paragraph stating the trust boundary explicitly: which outputs are
   protected, how they are routed, what counts as a consequential artifact, and what happens if a worker
   emits free text outside the protected runner.
3. Missing interfaces/tests for the hardest part: action canonicalization. Add 3-5 example paraphrase test
   cases and a fail-safe rule: uncertain classification of consequential actions defaults to
   block/narrow/ask-human.
4. Citations are directionally appropriate but still a bit thin for some claims. Tighten the
   citation-to-claim binding: this paper establishes X; our proposal extends from X to Y; Y is our
   unproven build hypothesis.
5. Reader-emotion handling is smart, but still risky. Keep the reader-emotion argument, but anchor it more
   in decision quality: misunderstanding blocks correct funding judgment, so readability is a release
   precondition.
6. The chapter is persuasive on failure prevention, less persuasive on positive capability growth. Add a
   short before/after sequence showing the same task under direct agent vs AI Junior PI, including both
   blocked side effects and the constructive allowed output that advances the project.

Is it persuasive to a skeptical seasoned technical reviewer? Partly yes.

I think this chapter would convince such a reviewer that the authors have identified a real, nontrivial
failure mode in current coding agents and that they understand why "just prompt it better" is not enough.
It would not yet fully convince them that AI Junior PI's proposed mechanisms are implemented or uniquely
sufficient, but it does cross the threshold from vaporware-ish rhetoric into a falsifiable control
architecture with concrete testable claims.

In short: the chapter now feels serious and technically inspectable, not handwavy, but it still needs one
more pass to harden the trust boundary, sharpen case-to-mechanism mapping, and make the
canonicalization/gating path feel ungameable.
```

## Top Issues Identified

1. Root causes were good but still partly over-generalized. Repair requested: add a compact mapping from
   root cause to concrete case failure, blocked action, and controller mechanism.
2. Action authority was improved in theory but needed a sharper protected-path trust boundary. Repair
   requested: explain which outputs are protected, how they are routed, and what happens to free text
   outside the protected runner.
3. Action canonicalization needed harder tests. Repair requested: add adversarial paraphrase cases and a
   fail-safe default for uncertain consequential actions.
4. Citation-to-claim binding was directionally appropriate but thin. Repair requested: state what each
   cited cluster establishes, what it does not establish, and what remains the proposal's build
   hypothesis.
5. Reader-emotion wording risked sounding persuasion-first. Repair requested: anchor the reader argument
   in decision usability.
6. The chapter explained refusal better than positive workflow. Repair requested: add a constructive
   before/after showing blocked side effects plus useful allowed work.

## Same-Artifact Repairs Applied

The proposal was patched after the review:

- Replaced the surrounding phrase "emotional reassurance dressed as engineering" with
  "decision-usability evidence."
- Tightened the citation section to distinguish established literature premises from the unproven AI
  Junior PI build hypothesis.
- Added `From Root Cause To Blocked Action`, a reader-facing crosswalk from root causes to observed
  failures, tempting actions, and mechanisms.
- Added `The Protected-Path Trust Boundary`, explaining protected consequential outputs, free-text
  non-authority, unprotected-write treatment, and wrapper-only artifact creation.
- Added adversarial action-canonicalization examples for "tiny smoke," "harmless placeholder model,"
  "caveated packet," diagnostic promotion, and phase-close language.
- Added a fail-safe rule: ambiguous consequential action classification defaults to block, narrow, or
  ask-human, not allow.
- Added `A Constructive Before-And-After`, showing that the controller blocks skeleton/runtime but still
  advances source retrieval, witness recording, candidate-family construction, diagnostic scoping, and
  PI packet creation.
- Replaced a cramped crosswalk table with a prose list after LaTeX overfull/underfull warnings showed
  the table was reader-hostile.

## Current Limits

This review and repair do not claim:

- final proposal readiness;
- funding or panel readiness;
- implemented product capability;
- benchmark victory;
- BGS correctness;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

The next frontier remains target-reader/panel review or a prototype/benchmark fixture package decision.
