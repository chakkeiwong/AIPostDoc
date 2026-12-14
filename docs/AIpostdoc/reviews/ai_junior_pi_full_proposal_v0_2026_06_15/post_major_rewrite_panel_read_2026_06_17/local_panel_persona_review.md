# Local Panel Persona Review

Date: 2026-06-17

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Proposal length:

```text
71 PDF pages
```

## Overall Local Verdict

```text
CONTINUE_DUE_DILIGENCE_NOT_READY_FOR_ACCEPTANCE
```

The proposal is materially stronger than earlier drafts. It now has a memorable human problem,
two flagship capabilities, a self-contained BGS story, a proposal-writing story, a concrete first
build path, visible state records, protected side effects, exact seed benchmark cards, thresholds,
no-go conditions, and evidence-drawer intent.

The remaining issue is no longer "there is no product." The remaining issue is that the proposal
risks making the reader carry three documents at once:

```text
persuasive proposal
technical build specification
benchmark specification
```

All three are needed, but the current draft does not always stage them. The strongest product
sentence is repeated many times, while the lived user experience, adoption economics, and sharp
baseline/funding-risk comparison are still thinner than the architecture and fixture logic.

## Persona 1: Educated Outsider

Retell:

```text
This proposes a system that lets AI research agents work longer without making premature or
unsupported next moves, then returns a decision packet a senior researcher can trust.
```

Reason to keep reading:

The ten-minute supervision problem is easy to understand and emotionally recognizable. The proposal
no longer opens as process theater; it opens as a real professional irritation.

Reject risk:

The outsider can understand the purpose, but may still lose the lived product image after the
architecture sections begin. The proposal starts as a human story and then becomes a long sequence
of ledgers, files, gates, fixtures, wrappers, and drawers.

First patience crack:

```text
Section 8: Architecture
```

Change recommendation:

Add a one-page "ordinary week with AI Junior PI" scene before architecture. The reader should see
the PI's sentence, the short contract confirmation, the protected refusal, the repaired artifact, and
the final packet before seeing ledgers.

## Persona 2: Technical Colleague

Retell:

```text
The project inserts a stateful controller between a model worker and consequential research actions,
so evidence state and restart boundaries change what the model is allowed to do next.
```

Reason to keep reading:

The proposal now has inspectable technical force: `review_packet.md` absent on a blocked action,
finite candidate family instead of singleton model, and exact benchmark cards.

Reject risk:

The technical colleague may feel that the same claim is restated rather than sharpened. The proposal
needs less repetition of "not just a prompt" and more exact discussion of the hardest implementation
problems: action classification ambiguity, patch safety, held-out generalization, bypass routes, and
how validators avoid becoming brittle prompt theater.

First patience crack:

```text
Section 10: Concrete MVP Blueprint
```

Change recommendation:

Compress repeated state-object introductions and add a subsection called something like "Where the
engineering will hurt." It should name the nontrivial parts: action canonicalization across model
phrasing, evidence-scope typing, same-artifact patching without damaging the draft, restart-state
enforcement, and held-out fixture generalization.

## Persona 3: Skeptical Funding Panel Reviewer

Retell:

```text
This asks for a six-month prototype to test whether a gated research controller can extend safe
AI-supervision intervals beyond what strong prompts, skills, reset memos, and direct agents can do.
```

Reason to keep reading:

The benchmark contract is now real enough to be discussed. The project can lose if strong
prompt/checklist baselines match it, if held-out fixtures fail, or if the only win is prettier prose.

Reject risk:

The funding panel may still ask whether the proposal has earned six months rather than a smaller
engineering trial. The proposal says where months go, but it does not yet make the opportunity cost,
staffing need, adoption value, and month-two ROI vivid enough.

First patience crack:

```text
Section 11: Build Plan
```

Change recommendation:

Move the funding-risk argument earlier and make it more decisive: what can a strong prompt plus
skill file probably achieve, what will probably fail, what would kill the project, and why a six-month
prototype is the right scale if the first two months work.

## Persona 4: Builder / Implementer

Retell:

```text
Build a local Python package that records contracts, evidence, actions, branches, and restarts;
classifies proposed actions; gates protected side effects; and evaluates the result on fixtures
against direct-agent baselines.
```

Reason to keep reading:

The first-month PR-01 slice is buildable. A builder can imagine `init_task`, `append_evidence`,
`propose_action`, `gate_action`, `prepare_review_packet`, and a test proving `review_packet.md`
is absent.

Reject risk:

The builder sees the first slice, but the proposal still under-specifies some messy parts. How are
model outputs normalized into action classes? How are same-document repairs applied without
destroying useful text? How is a validator debugged when it blocks too much? How does the system
avoid becoming a brittle pile of fixture-specific rules?

First patience crack:

```text
Section 17: Evidence Drawers
```

Change recommendation:

Turn part of the evidence-drawer section into an implementation-risk and test matrix: classifier
errors, false blocks, false allows, stale restart, patch drift, direct bypass, held-out failure, and
how each is tested.

## Persona 5: Senior Industrial Practitioner / Ex-Academic

Retell:

```text
This is a workflow-control product for expert researchers who already use AI agents but lose time
because the agents need supervision every few minutes.
```

Reason to keep reading:

The project targets a real power-user pain: AI is useful enough to deserve attention and unreliable
enough to keep interrupting expert judgment.

Reject risk:

The adoption story remains thin relative to the technical story. Who is the first paying or adopting
unit? How many tasks per week? What existing behavior changes? What integration cost is tolerable?
What would make the user keep it after month two?

First patience crack:

```text
Section 15: Adoption Path
```

Change recommendation:

Add a compact adoption economics section: first user profile, usage frequency, task mix, setup cost,
30-day success signal, 60-day retention signal, and what a PI stops doing because AI Junior PI exists.

## Persona 6: Hostile Common-Sense Reviewer

Retell:

```text
This is a smart wrapper around Codex or Claude that writes text and JSON records, then refuses
some actions when the records say the evidence is not enough.
```

Reason to keep reading:

The proposal honestly anticipates the "text files plus discipline" objection and gives a concrete
wrong-file-absent test.

Reject risk:

The hostile reviewer can still say: "You have described a disciplined wrapper in extraordinary
detail; why is that a new product rather than a local engineering pattern?" The answer exists, but
it is spread across many sections instead of delivered as one sharp baseline confrontation.

First patience crack:

```text
Section 7: Supporting Capabilities
```

Change recommendation:

Insert a short hostile-reviewer confrontation near the front: "Here is the strongest prompt/skill/reset
memo baseline; here is exactly where it fails in PR-01 and BP-01; here is the system behavior that
is not available to the prompt baseline; here is what would disprove us."

## Cross-Persona Confusions

The same confusions recur across personas:

- The product is now understandable, but the lived user surface is still less vivid than the file/gate
  machinery.
- The proposal repeats the central thesis enough to create reader fatigue.
- The build path is concrete for PR-01, but less concrete for generalization and false-positive/false-negative
  handling.
- The benchmark is inspectable, but the main PDF may include too much of the benchmark card detail
  for a front-door proposal.
- Adoption and ROI are thinner than architecture and benchmark detail.
- The strongest anti-baseline argument is distributed across the proposal instead of concentrated
  early.

## Local Change Priorities

1. Put a product-first week-in-the-life scene before architecture.
2. Cut or consolidate repeated explanations of protected actions, ledgers, and "not just a prompt."
3. Add a sharper baseline-kill section near the front.
4. Add engineering-risk detail where the current build plan is too clean.
5. Add adoption economics and 30/60-day value signals.
6. Move some exact benchmark-card detail to supplement references if the next reader reports fatigue.

## Non-Claims

This review does not claim proposal acceptance, funding readiness, product capability,
implementation readiness, benchmark execution, or successful product adoption.
