# AI Junior PI Final Main-Proposal Extraction Plan

Date: 2026-06-20

Frontier:

```text
FINAL_MAIN_PROPOSAL_EXTRACTION_FROM_V0_WITH_EVIDENCE_SUPPLEMENT_SKELETON
```

Master-program row:

```text
0.859CS49
```

## Purpose

Execute the default safe local path opened by CS48: extract and rewrite a reader-first main proposal
candidate from the 94-page v0, while preserving the dense proof material as an evidence supplement
path. This step does not seek external review, does not call Claude, does not run web search, and
does not authorize runtime/model-file/YAML work.

The target is not to make a shorter document by removing substance. The target is to make a main
proposal that a skeptical senior reviewer can keep reading: clear product, human pain, two flagship
capabilities, concrete architecture, prior-art integration, benchmark contract, evidence route, and
memorable close.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| short pitch replaces serious proposal | `ACTIVE_RISK`: retain build detail, benchmark detail, prior-art detail, and proof-ladder substance in main |
| 94-page v0 overwritten | `REJECTED`: create a new candidate artifact; keep v0 intact as source/evidence-rich draft |
| evidence supplement becomes file dump | `ACTIVE_RISK`: write supplement skeleton around reviewer questions, not filenames |
| page count treated as quality | `PASS_WITH_LIMIT`: target 45-60 pages, but reader pull and build specificity dominate |
| final proposal overclaim | `PASS_WITH_LIMIT`: label as main-proposal candidate, not final dossier or funding-ready package |
| external disclosure drift | `PASS`: local-only; no Claude, web, or external service |
| product/benchmark overclaim | `PASS`: preserve missing held-out benchmark, baseline, adoption, and production-readiness limits |
| stale plan drift | `PASS`: CS49 is active and CS48 explicitly selected this safe local default |

Audit verdict:

```text
PASS_FOR_LOCAL_MAIN_PROPOSAL_CANDIDATE_EXTRACTION_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the 94-page evidence-rich v0 be transformed into a reader-first main proposal candidate without losing the product substance? |
| comparator | The current v0 as a strong but dense first-draft source; failure modes are "too short and trivial" or "still an artifact wall" |
| primary criterion | New TeX/PDF main proposal candidate exists, builds, has extracted text, states the product and requested decision, includes build/benchmark/prior-art substance, and points to a purposeful supplement skeleton |
| veto diagnostics | document claims final status; hides missing proof; omits build path; omits baselines/prior art; evidence supplement is only a file registry; PDF fails to build |
| explanatory diagnostics | TeX/PDF/text, page count, marker scan, packet index patch, master-row close |
| non-claims | not final proposal, not final submission dossier, not external review, not funding readiness, not product-ready, not benchmark-complete, not AI Junior PI win |
| artifact targets | `final_main_proposal_candidate_2026_06_20.tex/pdf/txt`, evidence supplement skeleton, packet index, master plan, close record |

## Planned Work

1. Create a new main-proposal candidate TeX file under the existing rendered-artifact directory.
2. Write the proposal as a reader-first Russian-doll document:
   - opening and requested decision;
   - human supervision-interval problem;
   - product definition;
   - flagship capability 1: bad-paper reading and BGS-style reconstruction;
   - flagship capability 2: proposal/paper development;
   - architecture and build plan;
   - prior art and integration;
   - benchmark and proof ladder;
   - adoption, roadmap, evidence guide, and closing.
3. Create an evidence-supplement skeleton whose drawers answer reviewer questions.
4. Build the new PDF, extract text, scan log markers, and check rendered markers.
5. Patch packet index and master plan with honest status and next frontier.

## Closure Standard

This frontier closes as:

```text
CLOSED_PASS_FINAL_MAIN_PROPOSAL_CANDIDATE_AND_SUPPLEMENT_SKELETON_WITH_LIMITS
```

only if the new PDF builds, extracted text confirms the core markers, the supplement skeleton exists,
the packet index points to both, and the next frontier remains explicit.

## Result

Completed 2026-06-20.

Verdict:

```text
CLOSED_PASS_FINAL_MAIN_PROPOSAL_CANDIDATE_AND_SUPPLEMENT_SKELETON_WITH_LIMITS
```

Created reader-first main proposal candidate:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_details_2026_06_20.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_interfaces_2026_06_20.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.txt
```

Created companion evidence supplement skeleton:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/final_evidence_supplement_skeleton_2026_06_20.md
```

Patched packet index:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

Focused checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error final_main_proposal_candidate_2026_06_20.tex
pdftotext final_main_proposal_candidate_2026_06_20.pdf final_main_proposal_candidate_2026_06_20.txt
pdfinfo final_main_proposal_candidate_2026_06_20.pdf
rg -n "Warning|Error|Overfull|Underfull|undefined|Citation|multiply defined|Fatal" final_main_proposal_candidate_2026_06_20.log
rg -n "Main Proposal Candidate|Detailed Product Walkthrough|Interfaces And Data Contracts|Implementation Kernel A Builder Can Picture|Gate Algorithm|First Acceptance Test|Scoring And Review Rubrics|First-Use Readout Example|not the final submission dossier|Bad-Paper Reading|Proposal Development" final_main_proposal_candidate_2026_06_20.txt
```

Check results:

- PDF builds at 47 pages, inside the CS48 45-60 page target.
- Text extraction succeeded.
- Log marker scan found no matches for warnings, errors, overfull/underfull boxes, undefined
  references, citation markers, multiply defined markers, or fatal markers.
- Rendered text confirms main-candidate status, detailed product walkthrough, interface/data
  contracts, implementation kernel, gate algorithm, first acceptance test, scoring rubrics,
  first-use readout, and the non-final-dossier status.

Material delta:

- Preserved the 94-page v0 as evidence-rich source instead of overwriting it.
- Extracted a 47-page reader-first main candidate with opening decision ask, human supervision
  problem, two flagship capabilities, architecture, detailed product walkthrough, interfaces/data
  contracts, implementation kernel, benchmark contract, existing-tool integration, roadmap,
  evidence guide, and closing.
- Added the implementation-kernel layer requested by the skeptical-reviewer standard: package
  layout, core classes, deterministic gate algorithm, first acceptance test, adapter rule, and
  first-demo acceptance criteria.
- Created an evidence supplement skeleton organized by reviewer questions rather than filenames.

Next required frontier:

```text
TARGET_READER_REVIEW_AND_PACKET_POINTER_REPAIR_OF_FINAL_MAIN_PROPOSAL_CANDIDATE
```

No final proposal status, final submission dossier, external independent review, external
disclosure, runtime/model-file work, `.mod`/YAML authoring, benchmark completion, product
capability, AI Junior PI win, funding readiness, proposal acceptance, BGS correctness, thesis
progress, or unsupervised-autonomy claim.
