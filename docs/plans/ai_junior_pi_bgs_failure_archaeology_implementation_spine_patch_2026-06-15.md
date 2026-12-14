# AI Junior PI BGS Failure Archaeology And Implementation Spine Patch Plan

Date: 2026-06-15

Master frontier:

```text
AI_JUNIOR_PI_BGS_FAILURE_ARCHAEOLOGY_AND_IMPLEMENTATION_SPINE_PATCH
```

Antecedent:

```text
0.859BU. completed AI Junior PI Layer 4 architecture and evidence-drawer expansion
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Objective

Repair the current AI Junior PI proposal after actual-reader feedback that the bad-paper
reconstruction capability still feels superficial: fluent proposal prose, but not enough evidence
that the proposal has learned from the many BGS revisions and failures.

This plan must not write another smooth proposal layer first. It must first mine the BGS failure
trail and then patch the proposal so each Capability 1 mechanism is visibly forced by an observed
BGS failure.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | `PASS`: the baseline is the 46-page Layer 4 proposal, not the earlier Workbench proposal or BGS report |
| proxy metrics | `PASS`: page count, PDF compilation, and local review cannot substitute for insight from actual BGS failure evidence |
| stale context | `MATERIAL FLAW FOUND`: the current next frontier points to Layer 5/reader-reward appendices, but user feedback shows the proposal lacks BGS failure archaeology |
| hidden assumption | `MATERIAL FLAW FOUND`: prior proposal text assumes a generic bad-paper fixture is persuasive enough; it is not unless grounded in the actual BGS failure sequence |
| unfair comparison | `PASS`: the repair must compare against strong direct-agent/prompt/skill baselines, not strawman prompting |
| artifact mismatch | `PASS`: the artifact needed first is a failure archaeology matrix, then same-proposal repair; not a new broad appendix or governance dossier |
| missing stop condition | `PASS`: no runtime, model-file, `.mod`, YAML, product-capability, implementation-readiness, funding-readiness, or BGS-correctness claim is authorized |
| commands whose artifacts would not answer the question | `PASS`: targeted reads of BGS witness, gate, runtime-boundary, non-identifiability, and actual-reader artifacts answer the question |

Audit verdict:

```text
PASS_AFTER_PLAN_REPAIR
```

Plan repair:

```text
Layer 5 is blocked until BGS failure archaeology has been extracted and integrated into the
proposal body.
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal show that AI Junior PI's bad-paper reconstruction lane is designed from real BGS failures rather than generic agent-writing intuition? |
| baseline | 46-page proposal from 0.859BU |
| primary criterion | A sidecar matrix maps concrete BGS failures to product mechanisms, implementation objects, and acceptance tests; the proposal body then uses those mechanisms in human-readable prose |
| veto diagnostics | proposal remains generic; BGS evidence appears only as filename references; exact implementation objects are absent; prompt/skill-file objection is not answered; product capability is claimed; runtime/model-file work is authorized |
| explanatory diagnostics | PDF page count, extracted-text section map, local BGS-grounding/human-readability review |
| what is not concluded | product capability, implementation readiness, executable fixture existence, funding readiness, proposal acceptance, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy |
| result artifact | `bgs_failure_archaeology_matrix.md`, patched proposal TeX/PDF/text, local review, close record |

## Source Evidence To Inspect

Minimum BGS evidence set:

```text
bgs_line64_source_code_witness_package_2026_06_10
bgs_line68_c77_source_code_witness_package_2026_06_10
bgs_eq8_source_code_witness_package_2026_06_10
bgs_next_frontier_after_no_run_template_repair_plan/result_2026_06_10
trial_a_bgs_runtime_readiness_workbench_2026_06_08
bgs_source_guard_disposition_consolidation_gate_2026_06_12
bgs_no_runtime_mod_draft_static_validation_parser_entry_2026_06_13
bgs_first_residual_only_runtime_entry_2026_06_13
bgs_post_residual_evidence_interpretation_gate_2026_06_13
bgs_branch_stress_residual_sensitivity_portfolio_gate_2026_06_13
bgs_executable_candidate_convergence_ladder_2026_06_14
bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14
bgs_finite_family_non_identifiability_report_2026_06_14
```

## Planned Proposal Patch

Add or repair proposal body sections so the reviewer can see:

- what exactly failed in BGS;
- why a prompt, skill file, checklist, or reset memo would still be fragile;
- what product mechanism is needed;
- what module or state object a builder would implement;
- what acceptance test would catch the failure.

Priority sections:

```text
Capability 1: Bad-Paper Reading And Research Reconstruction
Layer 3 Construction: The First Bad-Paper Fixture
Architecture
Build Plan
First Integrated Fixture Suite
Evidence Drawers
```

## Verification

After patching:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "BGS Failure Archaeology|line 64|zero residual|finite family|Witness Authority|Candidate Family|YAML.*witness|actual reader" ai_junior_pi_full_proposal_v0.txt
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

## Stop Conditions

Stop if the repair would:

```text
claim BGS is solved
claim product implementation readiness
authorize or create `.mod`, YAML, runtime, pydsge, Dynare, empirical, simulation, or solver artifacts
turn BGS evidence into a filename dump
turn the proposal into governance theater
add more pages without human-readable product substance
```

## Non-Claims

This plan authorizes proposal evidence extraction and same-proposal repair only. It does not
authorize product implementation, runtime/model-file work, `.mod`/YAML work, BGS correctness
claims, product capability, implementation readiness, executable fixture existence, funding
readiness, proposal acceptance, thesis progress, or unsupervised autonomy.
