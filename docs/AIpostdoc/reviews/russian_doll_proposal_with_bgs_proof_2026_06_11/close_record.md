# Russian-Doll Proposal With BGS Proof Close Record

Date: 2026-06-11

Status:

```text
CLOSED_PASS_RUSSIAN_DOLL_PROPOSAL_FOR_MEETING_USE_AFTER_TABLE_READABILITY_RECALIBRATION
```

## Objective

Produce a serious layered AI-PostDoc Workbench proposal PDF that treats the short proposal as only
Layer 1, then adds adoption, build/evaluation, evidence, and due-diligence layers. The artifact was
not allowed to collapse back into a short pitch deck or an internal evidence dump.

## Plan

```text
docs/plans/ai_postdoc_russian_doll_proposal_with_bgs_proof_2026-06-11.md
```

Plan audit verdict:

```text
PASS_TO_CREATE_LAYERED_RUSSIAN_DOLL_PROPOSAL_PDF
```

## Produced Artifacts

| artifact | path |
| --- | --- |
| TeX source | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.tex` |
| PDF | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.pdf` |
| PDF-derived text | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt` |
| local persona review | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/local_persona_review.md` |
| Claude persona review prompt | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/claude_persona_review_prompt.md` |
| Claude persona review result | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/claude_persona_review.md` |
| close record | `docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/close_record.md` |

## Build And Extraction Evidence

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_russian_doll_proposal.tex
```

Text extraction command:

```text
pdftotext ai_postdoc_workbench_russian_doll_proposal.pdf ai_postdoc_workbench_russian_doll_proposal.txt
```

Build result:

```text
PASS_BUILD
PDF pages after table-readability repair: 13
PDF file size after table-readability repair: 192725 bytes
PDF-derived word count after table-readability repair: 5969
Git commit at close: d2104e73a90fbebaabb2df295fddd7a1ff59831c
```

Render limitations:

```text
No Overfull or Underfull lines found in the final build log.
No fatal LaTeX build error occurred.
```

## Review Evidence

Local persona review:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/local_persona_review.md
```

Local verdict:

```text
PASS_WITH_READER_FATIGUE_LIMITS_RUSSIAN_DOLL_PROPOSAL_LOCAL_REVIEW
LOCAL_ACCEPT_TO_EXTERNAL_PERSONA_REVIEW
```

Claude persona review:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/claude_persona_review.md
```

Claude verdict:

```text
ACCEPT_WITH_REPAIRS_FOR_RUSSIAN_DOLL_MEETING_USE
```

Personas used:

```text
skeptical PI
builder / technical lead
funder or panel reviewer
hostile anti-hype reviewer
junior postdoc / end user
```

Claude did not block the artifact. It said the Russian-doll structure is real and useful, the
proposal decision is identifiable, the evidence is structured, and BGS proof is mostly kept inside
non-overclaim boundaries.

## Repairs Applied After Claude Review

| reviewer concern | same-artifact repair |
| --- | --- |
| Opening was still too abstract for a cold reader. | Changed subtitle to "research checkpoint tool" and added a plain-language definition: checkpoint tool for deciding the next safe action after interruption or review, not a general-purpose autonomous research agent. |
| Funder/panel reader might expect a submission-ready package. | Added front-facing "pre-funding meeting dossier" status. |
| Layer 3 could be mistaken for implementation authorization. | Added a Layer 3 decision-boundary box saying the layer does not authorize implementation and only asks whether a separately gated product/build plan is justified. |
| Build components read partly like proto-spec language. | Rewrote buildable components as decision-enabled checks rather than implementation promises. |
| Missing technical proofs were not listed explicitly. | Added "What Is Not Yet Specified": CLI/API interfaces, held-out fixtures, validator controls, integration evidence, prompt/review comparator, and pilot readouts. |
| Layer 5 appendices were useful but abstract. | Added "First thing to open" guidance: start with one worked `record.md` and matching `restart.json`. |

## Target-Reader Table Recalibration

After the initial close, the target reader gave direct feedback that the tables were very hard to
understand and that their purpose was unclear. This invalidated the table/readability part of the
prior local and Claude common-sense pass. The correct label for that earlier judgment is:

```text
PRIOR_TABLE_READABILITY_PASS_WAS_TOO_PERMISSIVE
```

Repair plan:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/table_readability_recalibration_repair_plan.md
```

Focused external review:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/table_readability_claude_review.md
```

Focused review verdict:

```text
ACCEPT_WITH_REPAIRS_TABLE_READABILITY_REPAIR
```

The focused review found that the main argument no longer depended on dense tables, the ask was
identifiable, and non-claims were preserved. It requested one more repair pass on Layers 3--5.

Additional same-artifact repairs applied:

| issue | repair |
| --- | --- |
| Layer 3 gate language still sounded internal. | Added a plain-English gate meaning: should anyone start building this, and if so, what is the smallest testable slice? |
| Layer 4 evidence still led with internal trial labels. | Rewrote evidence items to lead with product lessons before naming Trial A, Trial C, validator, PI pilot, or BGS proof. |
| Layer 5 still read like an appendix catalog. | Cut it to three meeting-relevant appendix packets and explicitly deferred everything else. |

## Focused Checks After Repair

| check | result | evidence |
| --- | --- | --- |
| Layer 1-5 present in rendered text | PASS | `rg -c` found Layer 1, Layer 2, Layer 3, Layer 4, and Layer 5 |
| evidence items present | PASS | `Trial A`, `Trial C`, `PI-facing pilot`, `BGS no-run`, and `validator` present |
| product-gate boundary present | PASS | `Buildable Product Proposal` and `Artifact-First` present |
| plain-language product definition present | PASS | `Plain-language definition` and `not a general-purpose autonomous research agent` present |
| pre-funding status present | PASS | `pre-funding meeting dossier` present |
| Layer 3 implementation boundary present | PASS | `This layer does not authorize implementation` present |
| missing technical proofs present | PASS | `What Is Not Yet Specified` present |
| Layer 5 entry point present | PASS | `First thing to open` present |
| BGS overclaim blocked | PASS | `not a BGS science result` and final non-claims present |
| readiness/capability terms bounded | PASS | terms appear in non-claims, missing-evidence rows, or boundary language |
| dense table environments removed | PASS | no `longtable` or `tabularx` content environments in final proposal source/text |
| purpose cues present | PASS | `Why this guide is here`, `Why this section is here`, and `What the reader should learn` present |
| product lessons present | PASS | `Product lesson 1` through `Product lesson 6` present |
| Layer 5 shortened | PASS | final Layer 5 names three meeting-reader appendix packets and says everything else can wait |

## Decision Table

| field | verdict |
| --- | --- |
| short-pitch relapse avoided | PASS |
| Russian-doll layers used, not merely named | PASS |
| evidence dump avoided | PASS_AFTER_TABLE_READABILITY_REPAIR |
| BGS proof overclaim avoided | PASS |
| product/build path bounded by gates | PASS_AFTER_REPAIR |
| external-agent persona review obtained | PASS |
| repair applied visibly to the proposal itself | PASS |
| render/text extraction complete | PASS |
| funding/panel readiness claimed | NO |
| product capability claimed | NO |
| implementation readiness claimed | NO |
| BGS correctness claimed | NO |

## Close Verdict

```text
PASS_RUSSIAN_DOLL_PROPOSAL_WITH_BGS_PROOF_FOR_MEETING_REVIEW_AFTER_TABLE_READABILITY_RECALIBRATION
```

This closes the current proposal round. The artifact is meeting-useful as a layered discussion
dossier after the table/readability recalibration. It is not a final funding submission and not a
product/prototype/readiness certificate.

## Non-Claims

```text
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_SINGLETON_OR_CORRECTED_BGS_MODEL_CLAIM
NO_MOD_OR_YAML_AUTHORIZATION
NO_PYDSGE_OR_DYNARE_RUNTIME_READINESS
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```

## Authorized Next Frontier

Use the repaired 13-page Russian-doll proposal as the current main meeting artifact. The next
frontier should be selected explicitly from the proposal's bounded options:

```text
DISTINCT_NON_BGS_PROOF_FIXTURE
or ADOPTION_CASE_LAYER_TO_FULL_PILOT_DOSSIER
or SEPARATELY_GATED_PRODUCT_BUILD_PLAN
or SAME_PROPOSAL_REPAIR_IF_A_FRESH_READER_STILL_CANNOT_NAVIGATE_THE_LAYERS
```

No `.mod`, YAML, pydsge, Dynare, runtime, model-file, funding submission, product-build execution,
or thesis-progress step is authorized by this close.
