# Non-BGS Fixture Proposal Integration Subplan

Date: 2026-06-13

Status: active same-proposal integration pass

Master row:

```text
0.859AQ same-proposal integrate non-BGS fixture as short proof story
```

Predecessor:

```text
0.859AO completed distinct non-BGS proof fixture
```

## Objective

Patch the live six-primitives proposal so it includes the grant-abstract/internal-review fixture as
a short proof story. The integration should answer the skeptical "why not just a prompt and skill
file?" objection without adding ledger burden to the proposal body.

## Live Proposal Artifact

Source:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

PDF:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.pdf
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal integrate the non-BGS fixture as a short, memorable proof story without turning the proposal into a ledger or overclaiming generality? |
| baseline/comparator | Current six-primitives proposal has BGS-heavy proof stories and lists a distinct non-BGS proof fixture as missing proof. |
| primary criterion | Proposal contains one concise non-BGS proof story explaining that a polished grant abstract can fool a prompt/checklist but Workbench blocks internal-review packet preparation/submission. |
| veto diagnostics | proof story absent; proof story too long/table-heavy; fixture overclaimed as product capability or general proof; missing-proofs section still says no non-BGS fixture exists; BGS remains the only concrete proof story. |
| explanatory diagnostics | PDF build, text extraction, required phrase checks, local common-sense review, optional compact Claude review. |
| result artifact | patched TeX/PDF/text plus local checks and close record. |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: baseline is the current six-primitives proposal after 0.859AO, not the older eight-function proposal. |
| proxy metric | PASS: page count is diagnostic only; reader-facing proof clarity matters. |
| hidden BGS dependence | PASS_WITH_CHECK: the new story must be understandable without BGS context. |
| ledger creep | PASS_WITH_CHECK: integrate the lesson, not the full fixture. |
| overclaim drift | PASS_WITH_CHECK: preserve proposal-proof limits and no product/funding/build readiness claims. |
| stale missing-proof language | PASS_WITH_CHECK: update Missing Proofs and next-frontier language to reflect that one non-BGS fixture now exists. |

Pre-run verdict:

```text
PASS_TO_SAME_PROPOSAL_NON_BGS_FIXTURE_INTEGRATION_WITH_LIMITS
```

## Required Patch

Add a new proof story near the start of `Proof Stories`, preferably before the BGS stories:

```text
Proof Story 1: The Grant Abstract That Sounded Nearly Ready
```

Required content:

- polished grant abstract;
- strong prompt/skill/checklist baseline notices blockers;
- baseline still recommends internal review;
- Workbench blocks preparing/submitting the packet;
- missing specific aims alone is a hard blocker;
- allowed action is repair aims/feasibility/missing evidence;
- this is one non-BGS proof fixture, not product capability or broad generality.

## Non-Claims

```text
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_MOD_OR_YAML_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```
