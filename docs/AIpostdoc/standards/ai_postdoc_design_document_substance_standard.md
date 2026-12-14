# AI-PostDoc Design-Document Substance Standard

Date: 2026-05-21
Target class: `serious_academic_professional_design_document`

## Purpose

This standard defines the minimum reader-facing substance required for serious
AI-PostDoc design-document chapters. It exists to block thin-PDF/checklist
convergence, design-outline substance gaps, case-study label substitution,
verbosity-as-substance, and review-target transfer.

## Required Chapter Elements

Every major chapter must contain these elements unless a reviewed
not-applicable certificate is accepted.

| Element | Required content | Veto if missing |
| --- | --- | --- |
| Objective tie | Names the real product, research, or design objective advanced by the chapter. | Chapter is only background, roadmap, or coverage. |
| Case evidence | Cites the case-study artifact family or prior failure motivating the design point. | BGS or another case appears only as a slogan or label. |
| Failure anatomy | Explains the old behavior, why it passed local checks, and why it failed the real goal. | Failure is named but not analyzed. |
| Design mechanism | Proposes the system behavior, policy, schema, validator, review, or workflow that prevents recurrence. | Advice appears without a mechanism. |
| Worked scenario | Walks through a concrete agent/action/artifact scenario. | The reader cannot see how the mechanism runs. |
| Tradeoff analysis | Names at least one cost, risk, or edge case and how the design handles it. | The design sounds costless or universal. |
| Enforcement hook | Maps the mechanism to a gate, replay fixture, validator behavior, review question, or stop condition. | The chapter is descriptive only. |
| Claim boundary | States what is and is not certified by the mechanism. | Review acceptance or artifact existence can be overpromoted. |
| Reader-facing synthesis | Teaches a domain reader how to reason about the design without reading raw logs. | The chapter is a matrix, checklist, or artifact list in prose form. |

## Minimum Review Questions

| Element | Review question |
| --- | --- |
| Objective tie | What real design/research product does this chapter advance? |
| Case evidence | Which case artifact family or prior failure forces this chapter to exist? |
| Failure anatomy | What old behavior passed local checks but failed the real objective? |
| Design mechanism | What system behavior, schema, validator, review, or workflow changes because of this chapter? |
| Worked scenario | What concrete agent/action/artifact path shows the mechanism operating? |
| Tradeoff analysis | What does the mechanism cost, delay, exclude, or risk? |
| Enforcement hook | Which gate, replay fixture, validator behavior, or stop condition would catch recurrence? |
| Claim boundary | What does acceptance of this chapter still not certify? |
| Reader-facing synthesis | Could a domain reader understand the design without reading raw logs? |

## Binary Vetoes

The artifact fails this target class if any of these are used as sufficient
evidence of substance:

- paragraph-scale chapter;
- heading or section coverage;
- matrix/checklist coverage;
- compiled PDF existence;
- artifact count;
- review record under a weaker target class;
- long prose without mechanism, tradeoff, and enforcement hook;
- case-study labels without worked design translation.

## Per-Chapter Acceptance Matrix Template

| Chapter | Target class | Required elements present? | Missing elements | Reviewer verdict | Unresolved blockers | Non-transfer note |
| --- | --- | --- | --- | --- | --- | --- |
| `<chapter>` | `serious_academic_professional_design_document` | `<yes/no>` | `<elements>` | `<ACCEPT/BLOCK>` | `<blockers>` | Acceptance does not certify rewrite, implementation, production, thesis progress, or BGS scientific correctness. |

## Not-Applicable Certificate

A required element may be marked not applicable only if the certificate names:

- element;
- chapter;
- reason it is genuinely not applicable;
- false-success risk if omitted silently;
- reviewer target class;
- reviewer verdict.

## Non-Claims

This standard does not certify any existing PDF, implementation, production
readiness, BGS scientific claim, or thesis progress. It defines a gate future
design documents must pass.
