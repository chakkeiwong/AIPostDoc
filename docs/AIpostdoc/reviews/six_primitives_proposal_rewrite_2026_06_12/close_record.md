# Close Record: Six-Primitives Proposal Rewrite

Date: 2026-06-12

Master row:

```text
0.859AM same-proposal function architecture repair pass
```

## Verdict

```text
CLOSED_PASS_SIX_PRIMITIVES_PROPOSAL_REWRITE_WITH_LIMITS
```

## Closed Artifacts

Rewritten TeX:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Compiled PDF:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.pdf
```

Extracted text:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
```

## What Changed

The live proposal was repaired from the old eight-function brainstorm architecture into the
red/blue-validated six-primitives architecture:

```text
Contract Register
Decision Boundary and Claim Gate
Durable State and Handoff Ledger
Drift / Blocker Analyzer and Safe Repair Loop
Human Decision Inbox
Evaluation and Negative-Control Fixture Support
```

The old eight functions are no longer presented as the reader-facing architecture. The proposal now
contains a `Why These Six` section that gives the set-level design defense without narrating the
full failed brainstorm history in the proposal body.

## Checks

| check | result |
| --- | --- |
| LaTeX build | PASS |
| PDF page count | 13 pages |
| extracted text refreshed | PASS |
| required six primitives present | PASS |
| old eight-function architecture absent | PASS |
| skeptical prompt/skill-file baseline addressed | PASS |
| non-claim scan | PASS_WITH_LIMITS |
| local common-sense review | LOCAL_COMMON_SENSE_PASS_WITH_LIMITS |
| Claude read-only review | ACCEPT_WITH_LIMITS |
| Claude issues repaired | PASS |

Final PDF metadata after repair:

```text
Pages: 13
CreationDate/ModDate: Fri Jun 12 10:47:35 2026 HKT
File size: 239761 bytes
```

Final extracted text:

```text
5098 words
```

## Claude Review And Repair

Claude accepted with limits and flagged four fixable issues:

- external source-pattern language could sound overvalidated;
- `buildable` / `product object` phrasing could imply implementation readiness;
- BGS evidence needed clearer stress-case framing;
- context/harness/loop vocabulary needed to stay subordinate to the human failure example.

Repairs were applied to the live TeX/PDF/text artifact:

- external convergence language now says recurring hard parts and explicitly refuses finished
  taxonomy validation;
- first object language now says `testable object` and explicitly does not authorize a product
  build;
- BGS proof story now says `BGS-shaped stress-case evidence, not representative general proof`;
- engineering vocabulary is framed as useful handles, not proof.

## Non-Claims

This close record does not certify:

```text
proposal acceptance
funding readiness
panel readiness
product capability
implementation readiness
production readiness
thesis progress
BGS correctness
singleton/corrected model status
.mod or YAML authorization
pydsge/Dynare runtime readiness
Snapshot authorization
monograph completion
unsupervised AI-PostDoc autonomy
```

## Next Frontier

Recommended next frontier:

```text
DISTINCT_NON_BGS_PROOF_FIXTURE
```

Reason:

The six-primitives proposal is now more credible as a design hypothesis, but the proof stories are
still heavily BGS-shaped. A small non-BGS fixture is the cleanest next test of whether the
architecture preserves human decision boundaries outside the current research lane.
