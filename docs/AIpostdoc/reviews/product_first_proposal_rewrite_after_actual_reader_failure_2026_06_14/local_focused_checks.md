# Local Focused Checks: Product-First Proposal Rewrite

Date: 2026-06-14

Master frontier:

```text
SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE
```

Live artifacts:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.pdf
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
```

## Commands

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg -n "The product in one sentence|The Five-Minute Product Experience|What This Proposal Asks|The concrete output|Decision requested|0\\.859|docs/plans|artifact pack|row ID|governance|product capability|implementation readiness|funding readiness|BGS correctness|model-file/runtime" ai_postdoc_workbench_six_primitives_proposal.txt ai_postdoc_workbench_six_primitives_proposal.tex
```

## Build Checks

| check | verdict | evidence |
| --- | --- | --- |
| PDF rebuilds | PASS | `latexmk` exited 0 and wrote `ai_postdoc_workbench_six_primitives_proposal.pdf` |
| PDF text extracted | PASS | `pdftotext` exited 0 and refreshed `ai_postdoc_workbench_six_primitives_proposal.txt` |
| page count recorded | PASS | `pdfinfo` reports 18 pages |

## First-Reader-Path Checks

| check | verdict | evidence |
| --- | --- | --- |
| product sentence appears first | PASS | extracted text begins with `The product in one sentence` |
| first user appears before internal artifacts | PASS | first page names PI/senior researcher/industrial research lead |
| concrete output appears before due diligence | PASS | first page names decision card, allowed next action, forbidden next action, evidence gap, restart instruction |
| five-minute workflow appears before prologue | PASS | extracted text page 1 contains `The Five-Minute Product Experience` |
| prompt/checklist distinction appears before architecture | PASS | first page states a prompt can mention blockers but Workbench changes allowed actions |
| requested decision appears by page 2 | PASS | page 2 section `What This Proposal Asks` asks for one bounded next step |
| filenames/row IDs absent from first two-page path | PASS_WITH_LIMITS | no `0.859`, `docs/plans`, or raw row IDs appear in the extracted first two pages; the word `artifact` appears as a reader-facing work-product term |
| due-diligence package references demoted | PASS | detailed support pack is described later as due diligence, not the lead product |

## Failure-Mode Checks

| prior failure | current status |
| --- | --- |
| purpose unclear | REPAIRED_LOCALLY: purpose now stated as checkpoint system returning safe next decision packet |
| filenames confusing | REPAIRED_LOCALLY: filenames/row IDs not needed for first two pages |
| unclear achievement target | REPAIRED_LOCALLY: choose one bounded next proof/design step |
| handwavy substance | PARTLY_REPAIRED: first page names concrete packet fields; deeper build details remain design/proposal proof, not implementation proof |
| governance-without-product feel | REPAIRED_LOCALLY_WITH_REVIEW_RISK: opening now sells product workflow, but later sections still contain governance language for non-claims and limits |
| negative rejection emotion | NEEDS_REVIEW: local author cannot certify emotional reception |

## Non-Claims Preserved

| non-claim | verdict |
| --- | --- |
| no proposal acceptance | PASS |
| no product capability | PASS |
| no implementation readiness | PASS |
| no funding readiness | PASS |
| no BGS correctness | PASS |
| no runtime/model-file authorization | PASS |
| no `.mod`/YAML authorization | PASS |
| no thesis progress | PASS |
| no unsupervised autonomy | PASS |

## Local Focused Verdict

```text
LOCAL_FOCUSED_CHECKS_PASS_WITH_REVIEW_RISK
```

The rendered proposal now has a materially product-first front door. It still needs fresh
human-readability and negative-emotion review because the author cannot self-certify whether the
proposal now feels clear and worth reading to the target reader.
