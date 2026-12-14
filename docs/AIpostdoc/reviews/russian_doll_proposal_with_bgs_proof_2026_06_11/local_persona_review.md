# Local Persona Review: Russian-Doll Proposal With BGS Proof

Date: 2026-06-11

Review target:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.pdf
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt
```

Plan:

```text
docs/plans/ai_postdoc_russian_doll_proposal_with_bgs_proof_2026-06-11.md
```

## Local Verdict

```text
PASS_WITH_READER_FATIGUE_LIMITS_RUSSIAN_DOLL_PROPOSAL_LOCAL_REVIEW
```

## Persona Reads

| persona | what they can say | strongest fit | weakest fit | verdict |
| --- | --- | --- | --- | --- |
| skeptical PI | The ask is to use this layered proposal for a PI/postdoc discussion and choose one bounded next frontier. | The supervision-loss and restart-boundary framing is concrete. | The proposal still carries many internal labels and may need a spoken walkthrough. | PASS_WITH_LIMITS |
| builder / technical lead | The first buildable object is a record/restart checkpoint with validator-backed fields and later CLI/library options. | Layer 3 gives components, state fields, validator role, and work packages. | It describes a build path but does not yet include a concrete sprint backlog with APIs/tests. | PASS_WITH_LIMITS |
| funder / panel reviewer | The Russian-doll structure is explicit: front door, adoption case, build plan, evidence dossier, appendices. | The proposal no longer treats a short PDF as the whole proposal. | It is not yet a funding proposal: no budget, institutional context, external validation, or milestone costs. | PASS_FOR_MEETING_NOT_PANEL_READY |
| hostile anti-hype reviewer | The document repeatedly blocks product capability, funding readiness, implementation readiness, and BGS correctness. | Non-claims are visible across layers. | The phrase "proposal proof" still needs careful oral translation for low-context funders. | PASS_WITH_LIMITS |
| junior postdoc / end user | The workflow is understandable: artifact, decision contract, block/repair, record, restart object. | The adoption section explains why this helps a PI and junior researcher. | Some evidence tables are dense and may require an example box in a later repair. | PASS_WITH_LIMITS |

## Required Checks

| check | verdict | evidence |
| --- | --- | --- |
| Layer 1 front door present | PASS | `Layer 1: Front-Door Proposal` present in rendered text |
| Layer 2 adoption case present | PASS | use cases, alternatives, adoption ladder present |
| Layer 3 build/test plan present | PASS | state/data model, evaluation ladder, work packages present |
| Layer 4 evidence dossier present | PASS | Trial A, Trial C, PI pilot, validator, BGS no-run proof present |
| Layer 5 appendices present | PASS | appendix utility map and appendix catalog present |
| Short-pitch failure avoided | PASS | document explicitly says short front door is Layer 1 only |
| Unstructured dump failure avoided | PASS_WITH_LIMITS | layer map and ToC help, though evidence tables remain dense |
| BGS proof overclaim avoided | PASS | BGS proof is framed as controller proof, not BGS model correctness |
| Product-gate boundary preserved | PASS | Buildable Product Proposal and Artifact-First gates named |
| Render success | PASS | `latexmk` output produced a 13-page PDF |

## Material Limitations

The proposal is a stronger Russian-doll attempt than the short meeting PDF and the evidence-current
12-page patch. It is still not a full panel/funding proposal. It lacks a costed budget, external
reader evidence, real deployment context, and a fully specified MVP sprint/test backlog.

The rendered artifact has many table underfull warnings and one tiny overfull code identifier warning.
No fatal build error occurred, but a future polish pass should improve table layout if the PDF is
shown beyond an internal PI/postdoc meeting.

## Local Review Decision

The artifact fits the corrected goal better than a short proposal: it treats short prose as Layer 1
and adds deeper adoption, build, evidence, appendix, and stop-rule layers. It should go to external
persona review before close.

```text
LOCAL_ACCEPT_TO_EXTERNAL_PERSONA_REVIEW
```
