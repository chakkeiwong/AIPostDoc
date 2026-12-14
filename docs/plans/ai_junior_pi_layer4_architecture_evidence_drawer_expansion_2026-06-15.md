# AI Junior PI Layer 4 Architecture And Evidence Drawer Expansion Plan

Date: 2026-06-15

Master frontier:

```text
AI_JUNIOR_PI_FULL_DOSSIER_LAYER4_ARCHITECTURE_AND_EVIDENCE_DRAWER_EXPANSION
```

Antecedent:

```text
0.859BT. completed AI Junior PI Layer 3 flagship capability build-spec expansion
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Objective

Patch the current 39-page AI Junior PI proposal with Layer 4 material: a more complete and
persuasive human-readable architecture and evidence-drawer design. Layer 4 should make the reviewer
feel that the product is technically serious, buildable, and inspectable without forcing them to
read a dry implementation manual.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| architecture becomes a dry table | write as a walking tour and design argument, not a component inventory |
| evidence drawers become file dumps | each drawer must answer a reviewer question and provide reader reward |
| proposal overclaims implementation | label architecture/evidence as design and planned proof package, not executed product |
| direct-Codex objection remains alive | show where the controller owns state, authorization, and protected transitions |
| too much engineering detail kills reader pull | keep emotional/human purpose before technical detail in each section |
| no design alternatives | include architecture options and why the recommended path is chosen |
| no adoption proof | include how a PI would inspect, trust, and resume a work block |

Audit verdict:

```text
PASS_FOR_LAYER4_PROPOSAL_PATCH
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the 39-page proposal be expanded with architecture/evidence layers that are persuasive to a human reader and concrete enough for a builder? |
| baseline | 39-page Layer 3 proposal from 0.859BT |
| primary criterion | proposal gains human-readable architecture tour, design alternatives, state/control loop detail, evidence drawer purpose, reviewer questions, and adoption/trust path |
| veto diagnostics | section reads like governance; section reads like a component table; evidence drawers are filenames; no design choice is defended; no human reader reward; product capability is claimed |
| explanatory diagnostics | PDF page count, extracted text section map, local reader/build-substance review |
| not concluded | product capability, implementation readiness, executable fixture existence, funding readiness, proposal acceptance, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy |

## Planned Patch

Add or expand proposal body sections:

```text
Layer 4 Architecture: The Machine Behind The Interval
Architecture Options And Recommended Path
How A Work Block Moves Through The System
What The Evidence Drawers Must Do For The Reader
Evidence Drawer Walkthrough
Adoption And Trust Path
```

The patch should make the architecture persuasive by answering:

- what actually sits between the PI and the model worker;
- how state changes allowed actions;
- why this is more than text files plus a prompt;
- what design alternatives were considered;
- what the first MVP should choose and why;
- how evidence drawers reward curiosity rather than punish it;
- how a PI would inspect and trust a work block.

## Verification

After patching:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Layer 4 Architecture|Architecture Options|Work Block Moves|Evidence Drawer Walkthrough|Adoption And Trust Path|Machine Behind The Interval" ai_junior_pi_full_proposal_v0.txt
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

## Stop Conditions

Stop if:

```text
the patch becomes a dry implementation appendix
the patch would require product implementation or executable fixtures
the patch would authorize runtime/model-file/.mod/YAML work
the proposal loses reader pull or reverts to internal artifact language
```

## Non-Claims

This plan authorizes proposal text repair only. It does not authorize product implementation,
runtime/model-file work, `.mod`/YAML work, BGS correctness claims, product capability,
implementation readiness, executable fixture existence, funding readiness, proposal acceptance,
thesis progress, or unsupervised autonomy.
