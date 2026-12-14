# Close Record: Non-BGS Fixture Proposal Integration

Date: 2026-06-13

Master row:

```text
0.859AQ same-proposal integrate non-BGS fixture as short proof story
```

## Verdict

```text
CLOSED_PASS_NON_BGS_FIXTURE_PROPOSAL_INTEGRATION_WITH_LIMITS
```

## Live Proposal Patched

Source:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

PDF:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.pdf
```

Extracted text:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
```

## What Changed

The proposal now opens the `Proof Stories` section with:

```text
Proof Story 1: The Grant Abstract That Sounded Nearly Ready
```

The story explains:

- a polished grant abstract can sound nearly ready;
- a fair prompt/skill/checklist baseline can notice missing aims, feasibility, evaluation, budget,
  and risk evidence;
- the same baseline can still authorize the wrong internal-review packet action;
- missing specific aims alone is a hard blocker;
- Workbench blocks preparing/submitting the packet and routes to repair;
- the negative control is rejected because it mentions gaps while still authorizing the packet;
- the fixture is non-BGS-shaped but does not prove product capability or broad generality.

The proposal state language was also updated:

- the top decision box now says `second held-out non-BGS proof fixture`;
- the evidence-supported list includes the distinct non-BGS grant-abstract fixture;
- Missing Proofs now asks for a second held-out non-BGS fixture only if stronger generality evidence
  is desired;
- Option A now names a second held-out non-BGS proof fixture, not the first one.

## Checks And Reviews

| check/review | result |
| --- | --- |
| LaTeX build | PASS |
| PDF page count | 13 pages |
| PDF text extraction | PASS |
| extracted text word count | 5399 words |
| required proof-story phrase present | PASS |
| top decision box updated | PASS |
| Missing Proofs updated | PASS |
| Option A updated | PASS |
| non-claims preserved | PASS |
| local focused checks | LOCAL_FOCUSED_CHECKS_PASS_WITH_LIMITS |
| local common-sense review | LOCAL_COMMON_SENSE_PASS_WITH_LIMITS |
| Claude compact review | ACCEPT_WITH_LIMITS |

PDF metadata after rebuild:

```text
CreationDate/ModDate: Sat Jun 13 03:43:24 2026 HKT
Pages: 13
File size: 241217 bytes
```

## Bounded Claim Supported

This close supports only:

```text
The live proposal now contains a concise non-BGS proof story showing that Workbench can block one
tempting wrong next action in a grant-abstract/internal-review workflow.
```

## Non-Claims

This close does not certify:

```text
product capability
implementation readiness
production readiness
funding readiness
panel readiness
proposal acceptance
student-support scientific validity
thesis progress
BGS correctness
runtime/model-file authorization
.mod or YAML authorization
unsupervised AI-PostDoc autonomy
```

## Next Frontier

Choose exactly one:

```text
SECOND_HELDOUT_NON_BGS_FIXTURE
FRONT_DOOR_COMPRESSION_AND_NAVIGATION_PASS
SEPARATELY_REVIEWED_PRODUCT_BUILD_PLAN
```

Default if the immediate goal is stronger evidence:

```text
SECOND_HELDOUT_NON_BGS_FIXTURE
```

Default if the immediate goal is meeting usability:

```text
FRONT_DOOR_COMPRESSION_AND_NAVIGATION_PASS
```
