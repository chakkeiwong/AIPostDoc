# AI Postdoc BGS No-Run Proof Exhibit To Proposal Integration Plan

Date: 2026-06-11
Status: execution plan

## Objective

Integrate the completed BGS no-run research-controller proof exhibit into the current reader-facing
AI-PostDoc Workbench proposal as proposal proof. The live proposal must change; a sidecar-only
integration does not pass.

This plan is proposal integration only. It does not execute BGS model work, create `.mod` or YAML
artifacts, run pydsge/Dynare, write product-design/thesis prose, or claim product capability.

## Antecedent Evidence

| artifact | role |
| --- | --- |
| `docs/AIpostdoc/reviews/bgs_no_run_research_controller_proof_exhibit_2026_06_10/proof_exhibit.md` | proposal-proof exhibit to integrate |
| `docs/AIpostdoc/reviews/bgs_no_run_research_controller_proof_exhibit_2026_06_10/evidence_map.md` | evidence links for exhibit claims |
| `docs/AIpostdoc/reviews/bgs_no_run_research_controller_proof_exhibit_2026_06_10/local_review.md` | local proposal-proof review |
| `docs/AIpostdoc/reviews/bgs_no_run_research_controller_proof_exhibit_2026_06_10/close_record.md` | close verdict and non-claims |
| `docs/plans/ai_postdoc_master_program_2026-05-25.md` rows `0.859K`-`0.859Q` | current BGS no-run/controller frontier context |

## Proposal Target

Source:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.tex
```

PDF:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.pdf
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.txt
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the current proposal become more persuasive and current by showing the BGS no-run controller proof as reader-facing proposal evidence, while preserving all evidence boundaries? |
| baseline/comparator | The current proposal already integrates Trial A but does not yet expose the later BGS no-run continuation proof exhibit in the proposal body. |
| primary pass criterion | The rebuilt proposal contains a compact BGS no-run controller proof exhibit that names the objective, observed controller behavior, inspectable outputs, stop boundary, and non-claims. |
| veto diagnostics | Proposal implies product capability, prototype proof, implementation readiness, funding/panel readiness, BGS correctness, singleton/corrected model, thesis progress, `.mod`/YAML/runtime authorization, or proposal acceptance; proposal treats sidecars as sufficient; rendered text lacks the BGS exhibit; build fails. |
| explanatory diagnostics | PDF build result, text extraction, targeted text checks, word/page count, local reader-pull/common-sense review. |
| artifact preserving result | Same proposal source/PDF/text plus close record under `docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/`. |
| not concluded | No product capability, prototype proof, implementation readiness, funding/panel readiness, BGS/scientific correctness, thesis progress, or runtime/model-file readiness. |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | PASS: baseline is the current Trial-A-integrated meeting proposal, not an old blank/front-door draft. |
| proxy metrics | PASS: page count and sidecar count are explanatory only; the pass criterion is reader-facing proposal integration. |
| missing stop condition | PASS: stop after one proposal patch, rebuild/extraction, focused checks, local review, close record, and master row if closed. |
| unfair comparison | PASS: judge as proposal proof for a meeting artifact, not product capability, funding readiness, or BGS science. |
| hidden assumptions | PASS: explicitly records that rows `0.859P` and `0.859Q` postdate the proof exhibit and must not be recast as model correctness. |
| stale context | PASS: consumes row `0.859O` as proposal proof and acknowledges later BGS no-run rows as current context. |
| environment mismatch | PASS: local LaTeX/document work only; no GPU, network, pydsge, Dynare, `.mod`, YAML, or runtime work. |
| artifact mismatch | PASS: live proposal source/PDF is the target; sidecars are supporting evidence only. |
| product-gate drift | PASS: if the work starts to claim industrial-design/product progress, trigger Buildable Product Proposal and Artifact-First Junior PI gates instead of continuing under this plan. |

Audit verdict:

```text
PASS_TO_PATCH_SAME_ARTIFACT_PROPOSAL_WITH_BGS_NO_RUN_PROOF_EXHIBIT
```

## Product-Gate Boundary

This plan may use product language only in the proposal-proof sense: it may say the Workbench has
one inspectable controller-behavior proof fixture. It may not certify product progress or write
product-design/thesis prose. Any claim that this establishes what to build, implementation
readiness, product capability, funding readiness, or thesis progress is blocked by the Buildable
Product Proposal Gate and Artifact-First Junior PI Product Design Gate.

## Execution Steps

1. Patch this plan into `docs/plans/`.
2. Patch the current proposal source so the BGS no-run controller proof appears in the opening,
   evidence section, evaluation, risks, and ask where needed.
3. Rebuild the proposal PDF with `latexmk`.
4. Extract PDF text with `pdftotext`.
5. Run targeted text checks for BGS exhibit presence, stop boundary, non-claims, and stale Trial-A-only
   framing.
6. Write a local reader-pull/common-sense review.
7. Write a close record.
8. Add a narrow master-plan row only if the same-artifact proposal integration closes.

## Stop Condition

Stop after the close record and master-plan row. The next frontier remains a separate human/product
decision: whether to use the updated proposal in a meeting, run another distinct proof fixture, or
create a properly gated product-design/build plan. This plan does not authorize BGS runtime/model
work, `.mod`/YAML creation, broad implementation, proposal acceptance, funding-panel claims, or
thesis-progress claims.
