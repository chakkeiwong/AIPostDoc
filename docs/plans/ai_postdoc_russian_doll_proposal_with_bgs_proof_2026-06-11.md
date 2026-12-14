# AI Postdoc Russian-Doll Proposal With BGS Proof Plan

Date: 2026-06-11
Status: execution plan

## Objective

Produce one serious layered AI-PostDoc Workbench proposal PDF that uses the prior short proposal as
the outer shell, but does not mistake brevity for proposal quality. The artifact should behave like a
Russian-doll proposal: each inner layer gives a more specific reader more of what they need.

The new PDF must integrate:

- front-door proposal logic from the accepted meeting proposal;
- Russian-doll layer architecture from the accepted panel architecture packet;
- Trial A real-artifact restart-boundary evidence;
- Trial C adoption-case dossier slice;
- supervised PI-facing pilot evidence;
- restart-record validator evidence;
- BGS no-run controller proof exhibit;
- explicit non-claims and product-gate boundaries.

## Artifact To Produce

Rendered proposal package:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/
```

Required files:

```text
rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.tex
rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.pdf
rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt
local_persona_review.md
claude_persona_review_prompt.md
claude_persona_review.md
close_record.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we produce a more proposal-like PDF by layering the current evidence into a navigable Russian-doll structure, rather than compressing it into a short handout? |
| baseline/comparator | Current 12-page BGS-integrated proposal is evidence-current but not cleanly layered; older 5-page meeting proposal is cleaner but stale and too short for a serious proposal. |
| primary criterion | Rendered PDF has explicit Layer 1-5 structure, with deeper layers providing adoption, build, evidence, and due-diligence content while preserving non-claims. |
| veto diagnostics | PDF is just a short pitch; PDF is an unstructured evidence dump; BGS proof is treated as BGS correctness/product capability; product/build plan claims readiness without gate; persona review says a serious reviewer cannot navigate the layers or identify the decision. |
| explanatory diagnostics | Page count, PDF text extraction, layer coverage checks, evidence/non-claim checks, local persona review, external-agent persona review. |
| not concluded | No proposal acceptance, funding readiness, panel readiness, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, runtime/model-file readiness, or unsupervised autonomy. |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: baseline is two flawed artifacts: stale short meeting proposal and evidence-current 12-page proposal. |
| proxy metrics | PASS: page count is not a promotion criterion; navigability and layer fit are primary. |
| missing stop condition | PASS: stop after one rendered PDF, text extraction, local persona review, external-agent persona review, one bounded repair if needed, and close record. |
| unfair comparison | PASS: judge as proposal/dossier draft for PI/funder/working-group discussion, not as final funding submission. |
| hidden assumption | PASS: the artifact must say that the short front door is only Layer 1, not the whole proposal. |
| stale context | PASS: consumes June 10-11 evidence including BGS no-run proof integration and later BGS non-overclaim boundaries. |
| environment mismatch | PASS: local LaTeX/document work plus read-only external-agent review; no BGS runtime, `.mod`, YAML, GPU, pydsge, or Dynare work. |
| artifact mismatch | PASS: output is the proposal PDF itself; sidecars only review and close it. |
| product-gate drift | PASS: build/product claims are routed through Buildable Product Proposal and Artifact-First Junior PI gates; this proposal may describe a build path but not certify readiness. |

Pre-run verdict:

```text
PASS_TO_CREATE_LAYERED_RUSSIAN_DOLL_PROPOSAL_PDF
```

## Required Layer Structure

| layer | required content | failure mode to avoid |
| --- | --- | --- |
| Layer 1: front door | big idea, pain, ask, current honest status, evidence boundary | compressed pitch deck substituting for proposal |
| Layer 2: adoption case | PI/user workflow, supervision loss, pilot decision, why not prompting/checklist | internal governance instead of user value |
| Layer 3: build/test plan | component map, record/restart objects, validator role, MCP/tool boundaries, MVP options, product-gate boundary | implementation readiness implied without evidence |
| Layer 4: evidence dossier | Trial A, Trial C, PI pilot, validator trial, BGS no-run proof, evidence-to-claim table, risks and non-claims | artifact dump without claim map |
| Layer 5: due-diligence appendices | appendix utility map, review/persona map, reproducibility pointers, negative controls, next evidence ladder | appendix bloat or hidden evidence |

## Review Personas

Local and external-agent review must use at least these personas:

```text
skeptical PI
builder/technical lead
funder or panel reviewer
hostile anti-hype reviewer
junior postdoc/end user
```

Each persona must answer:

1. What is the proposal asking for?
2. Is the Russian-doll structure useful, or just long?
3. Which layer is strongest and weakest?
4. What claim is actually supported?
5. What overclaim or confusion would block meeting use?
6. What one repair would most improve fit to the goal?

## Execution Steps

1. Create the rendered-artifact/review directory.
2. Write one layered TeX proposal with sections matching Layer 1-5.
3. Build with `latexmk -pdf`.
4. Extract PDF text with `pdftotext`.
5. Run local text checks for all layers, evidence items, non-claims, and forbidden claims.
6. Write local persona review.
7. Run Claude/external-agent read-only persona review with the rendered text.
8. If review blocks on a fixable same-artifact issue, patch once and rerun focused render/text checks.
9. Write close record and master-plan row.

## Stop Condition

Stop after the close record. This plan does not authorize a full funding submission, product build,
implementation spec, BGS runtime/model-file work, `.mod`/YAML artifact creation, approval-probability
estimate, thesis-progress claim, or product-capability claim.

## Allowed Verdicts

```text
PASS_RUSSIAN_DOLL_PROPOSAL_WITH_BGS_PROOF_FOR_MEETING_REVIEW
PASS_WITH_READER_FATIGUE_LIMITS_RUSSIAN_DOLL_PROPOSAL
BLOCK_RUSSIAN_DOLL_PROPOSAL_REPAIR_REQUIRED
```

Failure labels:

```text
compressed_pitch_deck_substituted_for_panel_dossier
unstructured_evidence_dump_substituted_for_proposal
russian_doll_layers_named_but_not_used
bgs_proof_overclaimed_as_product_or_science
product_build_path_claimed_without_product_gate
personas_cannot_identify_decision
```
