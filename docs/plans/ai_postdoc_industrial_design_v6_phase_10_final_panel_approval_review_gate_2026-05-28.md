# V6 Phase 10 Final Panel Approval Review Gate

Output artifact:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/v6_panel_readable_product_proposal_review_prompt.md
```

Unit contract:

Review the future proposal/PDF under the actual panel-comprehension and approval-probability target.

Required content:

- review prompt that names the fresh critical panel reviewer target;
- comparison against the v5 PDF and human-readability diagnosis;
- checks for product clarity, user, pain, value, MVP, non-MVP, workflow, build path,
  differentiation, evidence, risks, non-claims, no appendix, and internal-term demotion;
- requirement to estimate approval probability using the v6 rubric;
- requirement to block if probability is below 75 percent;
- requirement to classify named weaknesses as proposal-blocking, comprehension-blocking,
  approval-probability-blocking, polish-only, or out-of-scope.
- fixed comparison template against v5:
  - opening comprehension;
  - main-path vocabulary;
  - product value;
  - low-context workflow;
  - MVP/build path;
  - doc-generator distinction;
  - approval probability;
  - non-claims.
- live-inspection evidence table with artifact, inspected section heading, line range or excerpt
  anchor, claim checked, and PASS/BLOCK verdict;
- exact Phase 08 scoring table inherited by copy or direct citation, not summarized.
- confirmation that Phase 06 proposal-form sufficiency passed;
- confirmation that Phase 07 contiguous opening-slice coherence passed;
- confirmation that Phase 08 deterministic probability calculation was used;
- adversarial objection table with at least one substantial skeptical panel objection per relevant
  phase and proposal-grounded answer.

Required v5 comparison template:

| comparison item | v5 quote or diagnosis | v6 quote | why v6 is materially more understandable/approvable | verdict |
| --- | --- | --- | --- | --- |
| opening comprehension | required | required | required | PASS/BLOCK |
| main-path vocabulary | required | required | required | PASS/BLOCK |
| product value | required | required | required | PASS/BLOCK |
| low-context workflow | required | required | required | PASS/BLOCK |
| MVP/build path | required | required | required | PASS/BLOCK |
| doc-generator distinction | required | required | required | PASS/BLOCK |
| approval probability | required | required | required | PASS/BLOCK |
| non-claims | required | required | required | PASS/BLOCK |

Required review evidence table:

| artifact | inspected section heading | line range or exact excerpt anchor | gate claim checked | verdict |
| --- | --- | --- | --- | --- |
| v6 master program | required | required | required | PASS/BLOCK |
| Phase 07 comprehension test | required | required | required | PASS/BLOCK |
| Phase 08 approval probability estimate | required | required | required | PASS/BLOCK |
| proposal/PDF under review | required | required | required | PASS/BLOCK |
| v5 comparator evidence | required | required | required | PASS/BLOCK |

Required adversarial objection table:

| phase/artifact | skeptical panel objection | approval/comprehension risk if unanswered | proposal-grounded answer | verdict |
| --- | --- | --- | --- | --- |
| plain-language narrative | required | required | required | PASS/BLOCK |
| two-minute explanation | required | required | required | PASS/BLOCK |
| vocabulary demotion | required | required | required | PASS/BLOCK |
| walkthrough | required | required | required | PASS/BLOCK |
| value/risk/proposal form | required | required | required | PASS/BLOCK |
| comprehension test | required | required | required | PASS/BLOCK |
| approval probability | required | required | required | PASS/BLOCK |

Veto diagnostics:

- review target only checks traceability or correctness;
- review can accept with approval probability below 75 percent;
- review does not compare against v5 readability failure;
- review lacks the fixed v5 comparison template or allows any template row to remain BLOCK;
- review lacks live-inspection evidence table with section/excerpt anchors;
- v5 comparison template lacks side-by-side quotes or a material-understandability verdict;
- review summarizes Phase 08 scoring instead of inheriting the exact table;
- review omits Phase 06 proposal-form sufficiency;
- review omits Phase 07 contiguous opening-slice coherence;
- review omits deterministic Phase 08 probability calculation;
- review lacks substantial skeptical objections per relevant phase;
- review ignores hidden jargon or private vocabulary;
- review treats Claude acceptance as actual panel approval;
- implementation readiness is claimed.

Same-artifact repair rule:

Repair the review prompt until it can reject a technically correct but panel-unreadable proposal.

Pass condition:

The final review gate has authority to accept or block only under the v6 panel-comprehension target.
Every fixed v5 comparison-template row must pass.
Every live-inspection evidence-table row must pass. The exact Phase 08 scoring table must be
present by copy or direct citation.

Integration condition:

No future final verdict may claim panel approval unless explicitly accepted under this target.

Non-claims:

This gate does not itself approve a proposal; it defines the future approval review.
