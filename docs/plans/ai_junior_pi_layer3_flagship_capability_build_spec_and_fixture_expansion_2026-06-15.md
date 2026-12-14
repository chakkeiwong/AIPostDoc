# AI Junior PI Layer 3 Flagship Capability Build Spec And Fixture Expansion Plan

Date: 2026-06-15

Master frontier:

```text
AI_JUNIOR_PI_LAYER3_FLAGSHIP_CAPABILITY_BUILD_SPEC_AND_FIXTURE_EXPANSION
```

Antecedent:

```text
0.859BS. completed AI Junior PI full proposal v0
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Objective

Patch the current AI Junior PI full proposal v0 so the two flagship capabilities no longer rely
mainly on high-level object names. Add Layer 3 construction detail: self-contained fixtures,
expected inputs and outputs, first build sequence, gate behavior, direct-agent failure comparison,
and first acceptance tests.

This is a proposal-writing frontier, not product implementation. The goal is to make the proposal
feel buildable and nontrivial to a serious reviewer while preserving the product boundary.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| more prose without more substance | add concrete fixture scenes, object contents, and gate traces |
| writing becomes dry implementation spec | keep sections reader-facing, with product purpose before component detail |
| BGS assumed as known | use self-contained bad-paper fixture language; BGS remains founding benchmark, not assumed knowledge |
| proposal lane claims implementation | explicitly state these are design/fixture specifications, not executed product |
| weekend-CLI objection remains alive | show stateful protected transitions and multi-month integration burden |
| appendix/evidence dump returns | keep evidence drawers question-organized; do not add raw filenames or ledgers to body |
| direct prompt/skill baseline treated unfairly | name the strong baseline and explain exactly where it can fail |

Audit verdict:

```text
PASS_FOR_LAYER3_PROPOSAL_PATCH
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the full proposal v0 be strengthened with concrete Layer 3 construction detail for the two flagship capabilities? |
| baseline | 34-page full proposal v0 from 0.859BS |
| primary criterion | patched proposal includes self-contained bad-paper and proposal-development fixtures, expected packet contents, gate behavior, first build sequence, and acceptance tests |
| veto diagnostics | still feels handwavy; still reads like text files plus LLM; no first build path; no baseline failure example; no direct action changed by state; evidence drawers become filename ledgers; proposal claims product capability |
| explanatory diagnostics | PDF page count, extracted text section map, local reader/build-substance review |
| not concluded | product capability, implementation readiness, funding readiness, proposal acceptance, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy |

## Planned Patch

Add same-artifact sections:

```text
Capability 1: Layer 3 Construction For Bad-Paper Reading
Capability 2: Layer 3 Construction For Proposal And Paper Development
First Integrated Fixture Suite
```

The sections should answer:

- what the first fixture contains;
- what the user command or ordinary PI instruction is;
- what state objects are created;
- what the direct-agent baseline is expected to do;
- what the AI Junior PI gate changes;
- what the PI receives;
- what a first-year PhD student or engineer would build first;
- what would make the fixture fail.

## Verification

After patching:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Layer 3|First Integrated Fixture Suite|Bad-Paper|Proposal And Paper Development|Weekend CLI" ai_junior_pi_full_proposal_v0.txt
rg -n "Overfull|Underfull|Warning|Error" ai_junior_pi_full_proposal_v0.log
```

## Stop Conditions

Stop if:

```text
the patch would require product implementation
the patch would authorize runtime/model-file/.mod/YAML work
the proposal needs new scientific direction about BGS rather than a generic bad-paper fixture
the document becomes less human-readable or more ledger-like
```

## Non-Claims

This plan authorizes proposal text repair only. It does not authorize product implementation,
runtime/model-file work, `.mod`/YAML work, BGS correctness claims, product capability,
implementation readiness, funding readiness, proposal acceptance, thesis progress, or unsupervised
autonomy.
