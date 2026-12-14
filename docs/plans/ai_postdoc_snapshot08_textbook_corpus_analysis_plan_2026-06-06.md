# AI PostDoc Snapshot 08 Textbook Corpus Analysis Plan

Date: 2026-06-06

Status: governed plan plus bounded execution record. The local textbook corpus analysis
was executed on 2026-06-06 and preserved under:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/
```

Primary target:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/
```

Primary packages to repair or inform:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/
```

## Purpose

Analyze the local textbook/course-note corpus to decide whether it can remove the current
Snapshot 08 textbook-source blockers and help prioritize the separate BGS extension derivation
package.

This plan deliberately does not claim thesis progress, full first-year self-contained closure,
or BGS derivation closure. Finding textbook PDFs is only a reopened evidence opportunity. Progress
requires exact source anchors, technical reading notes, gap-level verdicts, and, if approved later,
same-artifact TeX/package repairs.

## Source-Adequacy And Copy-Discipline Gate

Initial adequacy verdict before technical reading:

```text
LIKELY_ENOUGH_LOCAL_TEXTBOOK_MATERIAL_FOR_BETTER_DERIVATION_VERSION
NOT_ENOUGH_TO_CLAIM_CLOSURE_UNTIL_EXACT_ANCHORS_AND_READING_NOTES_EXIST
```

The visible corpus appears strong enough to support a better, more detailed derivation layer for
Euler/SDF logic, recursive/envelope logic, KKT multipliers, Tobin's Q and investment adjustment
costs, CES/Calvo/New Keynesian closure, term-structure/yield interpretation, and DSGE estimation
background. This is a resource-adequacy hypothesis, not an accepted source-inspection result.

Post-execution bounded verdict:

```text
TEXTBOOK_CORPUS_ANALYSIS_DONE_PARTIAL_ANCHORS_ONLY
USABLE_TEXTBOOK_ANCHORS_FOUND_FOR_EULER_KKT_ENVELOPE_DP_Q_CALVO_NK_SDF_TERM_STRUCTURE
LIKELY_ENOUGH_LOCAL_TEXTBOOK_MATERIAL_FOR_BETTER_DERIVATION_VERSION
NOT_ENOUGH_TO_CLAIM_CLOSURE_UNTIL_EXACT_ANCHORS_AND_READING_NOTES_EXIST
MANUAL_PAGE_VERIFICATION_REQUIRED_BEFORE_FULL_TEXTBOOK_SOURCE_CLOSURE
BGS_EXTENSION_TEXTBOOK_SUPPORT_BACKGROUND_ONLY
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

The corpus is adequate for a better derivation repair pass. It is not adequate by itself to
certify full textbook-source closure, thesis progress, BGS primitive derivation closure,
executable alignment, or empirical validation.

Post-page-window verification update:

```text
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
TEXTBOOK_PACKAGE_STATUS_REPAIRED_FOR_LOCAL_CORPUS
FULL_TEXTBOOK_SOURCE_CLOSURE_STILL_NOT_CLAIMED
BGS_BANK_EXTENSION_FIRST_DERIVATION_SLICE_REQUIRED_SEPARATELY
```

The page-window verification pass rendered 62 PNG page witnesses under the package and verified
`TB-ANCH-001` through `TB-ANCH-018` at the page-window level. This repairs the stale
"no local textbook copy found" status for the selected source families. It still does not certify
full first-year closure or BGS extension closure.

Allowed copying at the study-copy and derivation-package stage:

- copy or mirror mathematical sequence, equation order, notation choices, and derivation structure
  with explicit source attribution and page/equation anchors;
- paraphrase explanatory prose in our own words;
- quote only short fragments when scholarly attribution requires it;
- keep GK2013/BGS/SW source order as the controlling model sequence when writing Snapshot 08 or
  the BGS extension package.

Forbidden:

- copying long textbook prose into the reader-facing chapter;
- substituting a generic textbook chapter for the GK2013 source-led reconstruction;
- treating textbook background as BGS primitive derivation closure;
- treating textbook or RA extraction evidence as executable or empirical BGS validation.

The next execution action is therefore not "write from memory." It is:

```text
manifest local sources
-> inspect priority textbooks for exact anchors
-> write technical reading notes and gap verdicts
-> only then decide whether same-artifact TeX/package repair is justified
```

## Current Baseline

Current bridge verdict:

```text
PASS_FOR_FIRST_TEXTBOOK_BRIDGE_LAYER_AFTER_BUILD
BLOCK_FULL_FIRST_YEAR_SELF_CONTAINED_STATUS_PENDING_FULL_BRIDGE_SOURCE_INSPECTION_AND_BGS_EXTENSION_PACKAGE
```

Current follow-up source-inspection verdict:

```text
LOCAL_PREDECESSOR_AND_EXTENSION_SOURCE_INSPECTION_DONE
TEXTBOOK_COPY_INSPECTION_REOPENED_BY_LOCAL_TEXTBOOK_CORPUS
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
BGG1999_PRESENT_BUT_TEXT_EXTRACT_UNUSABLE
DO_NOT_CLAIM_FULL_FIRST_YEAR_SOURCE_CLOSURE
```

Current BGS extension package verdict:

```text
BGS_EXTENSION_DERIVATION_PACKAGE_CREATED
BLOCK_FULL_BGS_DERIVATION_CLOSURE_PENDING_PRIMITIVE_DERIVATIONS_AND_EXECUTABLE_ALIGNMENT
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
GK2013_FOUNDATION_REMAINS_PRIMARY
```

The old textbook-copy blocker should be treated as stale-but-historical, not erased. It came before
the current `.localsources/textbooks/` path was inspected.

## Resource Path Sanity

Observed on 2026-06-06:

| item | observed status |
| --- | --- |
| user-mentioned corpus path | `/home/chakwong/python/DynareMCP/.localresources` was not present in the visible workspace |
| actual visible corpus path | `/home/chakwong/python/DynareMCP/.localsources/textbooks/` |
| tractable PDF count in actual path | 53 PDF files, excluding `:Zone.Identifier` metadata sidecars |
| ResearchAssistant checkout | `/home/chakwong/python/ResearchAssistant` exists |
| ResearchAssistant CLI | `/home/chakwong/miniconda3/envs/tfgpu/bin/ra` works |
| ResearchAssistant MCP in this Codex session | not available; use the local CLI unless a future session exposes an MCP tool |

If `.localresources` appears later, rerun the manifest step over both `.localresources` and
`.localsources` and record which path supplied each source. Do not silently merge them.

## ResearchAssistant Preflight

Commands already run as light preflight:

```text
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root /tmp/dynaremcp_textbook_ra_probe doctor --matrix
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root /tmp/dynaremcp_textbook_ra_probe parser-tool-matrix
```

Preflight result:

| item | status |
| --- | --- |
| offline mode | OK |
| default external-provider behavior | no default workflow sends papers or notes externally |
| `pdftotext` | available |
| `markitdown` | unavailable |
| `marker_single` | unavailable |
| `magic-pdf` | unavailable |
| parser status | usable with warnings; not a mathematical or extraction-quality certificate |

Implication: ResearchAssistant can help with local lifecycle, manifests, parsing attempts, and
evidence context, but every useful equation/section anchor still needs human-level technical
inspection.

## Skeptical Pre-Run Audit

| risk checked | verdict before execution |
| --- | --- |
| wrong baseline | baseline is the current Snapshot 08 bridge/source-inspection/BGS-extension packages, not a new thesis snapshot |
| proxy metrics | PDF count, RA ingest count, extracted text length, and row count are explanatory only |
| missing stop condition | stop after corpus manifest, extraction-quality gate, targeted reading notes, and gap verdicts unless a separate TeX repair plan is accepted |
| unfair comparison | compare against the current placeholder-source blockers, not against an ideal complete first-year textbook stack |
| hidden assumptions | textbook titles do not prove relevance; RA extraction does not prove equation fidelity; source anchors must be checked against rendered pages or usable text |
| stale context | previous "no textbook copy found" result is reopened because `.localsources/textbooks/` is now visible |
| artifact answerability | outputs must answer which TB gaps and BGS extension gaps are helped, blocked, or unchanged |
| copyright/source handling | notes should cite locations and paraphrase; do not paste long textbook passages into project artifacts |

The plan passes only as a bounded analysis plan. It does not authorize broad thesis prose, full
BGS extension prose, or an empirical/executable run.

## Evidence Contract

| field | value |
| --- | --- |
| scientific/document question | Which local textbooks/course notes can provide exact technical anchors for Snapshot 08 textbook-bridge gaps and BGS extension derivation obligations? |
| baseline/comparator | current source-inspection status files in `textbook_bridge_derivation_package/source_inspection_2026_06_06/` and current `bgs_extension_derivation_package/` rows |
| primary criterion | each upgraded gap has at least one local source path plus exact chapter/section/page/equation anchor and a PI-style technical reading note explaining how it supports the gap |
| veto diagnostics | unusable extraction with no manual page fallback; generic textbook relevance without exact anchors; textbook source replaces GK2013 source order; BGS empirical/executable claim promoted from textbook support |
| explanatory diagnostics | source count, extract length, RA paper IDs, term hits, source family coverage, page/section coverage |
| non-claims | no full first-year close, no thesis progress, no final foundation readiness, no BGS primitive derivation close, no executable alignment, no empirical validation |
| preserving artifacts | `textbook_corpus_analysis_2026_06_06/` package under the Snapshot 08 textbook bridge package, with BGS support rows cross-linked to the BGS extension package |

## Default And Assumption Audit

| default or choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| start from `.localsources/textbooks/` | local path scan on 2026-06-06 | only visible textbook corpus path | user may later add `.localresources` or paths may differ | `find . -maxdepth 2 -type d -name '.localresources' -o -name '.localsources'` | observed baseline |
| use RA CLI, not MCP | tool session lacks RA MCP; CLI works | keeps run local and reproducible | CLI may not expose all desired inspection operations | `ra --help`, `ra doctor --matrix` | reviewed convenience |
| parse priority sources before full corpus | 53 PDFs, some very long books | avoids bulk extraction churn and false confidence | a lower-priority text may contain the best anchor | manifest all sources first; record deferred reason | reviewed default |
| use textbooks as support, not primary source replacement | Snapshot 08 is a GK2013 source-led chapter | preserves foundation spine | generic textbook chapter drifts away from GK2013/BGS | every source note maps to TB-GAP or BGS-EXT-GAP row | required |
| BGS extension remains separate | existing BGS package verdict | avoids overclaiming Snapshot 08 bridge layer | bridge repair quietly becomes BGS thesis claim | BGS rows use BGS-EXT-GAP IDs and no-run labels | required |

## Planned Output Package

Create:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/
  README.md
  textbook_corpus_manifest.jsonl
  research_assistant_preflight.md
  extraction_quality_ledger.md
  textbook_gap_to_candidate_source_map.md
  technical_reading_notes/
  equation_anchor_inventory.md
  tb_gap_closure_verdict.md
  bgs_extension_textbook_support_map.md
  chapter_repair_recommendation.md
```

Optional, if RA outputs are useful and not too noisy:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace/
```

The RA workspace is evidence support only. It is not an accepted reading note or gap verdict.

## Execution Phases

### Phase 0: Manifest And Path Correction

1. Record both the absent user-mentioned path and the visible actual path.
2. Manifest all 53 PDFs with stable local path, filename-derived title, rough source family,
   file size, and priority tier.
3. Ignore `:Zone.Identifier` sidecars.
4. Update the bridge source registry only after the manifest exists; preserve the old blocker as
   historical rather than deleting it.

Minimum commands:

```text
find .localsources/textbooks -type f -name '*.pdf'
find .localsources/textbooks -type f -name '*.pdf' | wc -l
```

### Phase 1: Extraction-Quality Gate

Run RA preflight into the durable package workspace, then parse a small priority set before bulk
ingest:

```text
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace doctor --matrix
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace parser-tool-matrix
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace parse-pdf --pdf "<priority-pdf>"
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace ingest --pdf "<priority-pdf>" --query "<title author year>"
```

Priority extraction set:

| priority | local source |
| --- | --- |
| P1 | `An Introduction to the New Keynesian Framework and Its applications 2nd Edition Gali(15).pdf` |
| P1 | `Advanced Macroeconomics, 4th edition Romer(12).pdf` |
| P1 | `Recursive Macroeconomic Theory 4th edition Ljungqvist(18).pdf` |
| P1 | `Macroeconomic Theory a dynamic general equilibrium approach 2nd edition Wickens(12).pdf` |
| P1 | `Euler Equation and Transversality conditions Ireland(24).pdf` |
| P1 | `Kuhn-Tucker and Envelope Theorems Lecture Notes Ireland(24).pdf` |
| P1 | `Handbook of Economic Expectations/Chapter-16---Expectations-data-in-asset-pr_2023_Handbook-of-Economic-Expecta.pdf` |
| P1 | `Handbook of Economic Expectations/Chapter-17---The-term-structure-of-expectations-----Oliver-Kim-an_2023_Handb.pdf` |
| P2 | `Dynamic General Equilibrium Modeling Computational methods and applications Heer(16).pdf` |
| P2 | `Introduction to Dynamic Macroeconomic General Equilibrium Models Torres(16).pdf` |
| P2 | `basyesian estimation of DSGE models Herbst(16).pdf` |
| P2 | `Solution and estimation methods for DSGE Models Villaverde(16).pdf` |

Extraction passes only if the source has usable page/section/equation anchors for the intended
gap. If extraction is poor, use manual page-level inspection and record the fallback; do not count
the source as technically inspected from filename/title alone.

### Phase 2: Targeted Technical Reading Notes

For every priority source used, create one note under `technical_reading_notes/` with:

- source path and local status;
- exact pages/sections/equations inspected;
- relevant primitives, timing, constraints, and assumptions;
- what the source explicitly teaches;
- what follows for Snapshot 08;
- what does not follow;
- mapping to `TB-GAP-*` and/or `BGS-EXT-GAP-*`;
- extraction limitations and manual checks;
- verdict: `usable_anchor`, `background_only`, `blocked_extraction`, or `not_relevant`.

Do not write reader-facing TeX during this phase.

### Phase 3: Textbook Bridge Gap Map

Update the bridge gap verdicts only from inspected anchors:

| gap | likely local candidates | required technical anchor |
| --- | --- | --- |
| `TB-GAP-01` SDF/Euler | Romer; Ljungqvist; Ireland Euler notes; Wickens | household FOC/Euler/SDF equation sequence or asset-pricing kernel explanation |
| `TB-GAP-02` dynamic programming/envelope | Ljungqvist; Wainwright; Ireland KKT/envelope | value function, state variable, envelope derivative, continuation-value role |
| `TB-GAP-03` multipliers as wedges | Ireland KKT/envelope; optimization notes; GK2011 remains predecessor | KKT multiplier/shadow-price logic tied to constrained FOCs |
| `TB-GAP-04` financial accelerator | predecessor papers remain primary; textbooks likely background only | do not upgrade unless a source has bank/net-worth amplification mechanics |
| `TB-GAP-05` LSAP neutrality/portfolio limits | asset-pricing/term-structure chapters; GK2011/GK2013 remain primary | portfolio/arbitrage limiting case tied to GK direct-holding equations |
| `TB-GAP-06` consol/yield pricing | Handbook expectations Ch. 16/17; Wickens; Romer | coupon-price-yield mapping or term-structure no-arbitrage anchor |
| `TB-GAP-07` Tobin Q/investment | Wickens; Heer; Torres; Villaverde | adjustment-cost FOC, q as marginal value, capital accumulation mapping |
| `TB-GAP-08` CES/Calvo | Gali; Wickens; Torres | CES demand, price index, Calvo reset/Phillips-curve derivation |
| `TB-GAP-09` NK closure | Gali; Wickens; Torres; DSGE notes | Taylor/Fisher/resource/market-clearing closure explanation |
| `TB-GAP-10` BGS handoff | all BGS support rows below | boundary verdict only; no full BGS derivation claim |

### Phase 4: BGS Extension Textbook-Support Map

Textbooks can support primitive derivation literacy, but BGS/SW/GK/BGG/source code remain the
authority for the extension itself.

| BGS gap | likely textbook support | allowed conclusion |
| --- | --- | --- |
| `BGS-EXT-GAP-02` habit Euler | Romer/Wickens/Torres/DSGE texts if habit/Euler/growth normalization appears | support for primitive Euler mechanics only |
| `BGS-EXT-GAP-03` investment/q/utilization | Wickens; Heer; Torres; Villaverde | support for investment and q derivation; SW/BGS mapping still required |
| `BGS-EXT-GAP-04` Calvo/Kimball price/wage | Gali; Wickens; Torres | support for Calvo/NK derivation; Kimball/wage specifics may remain SW/CEE source-led |
| `BGS-EXT-GAP-05` to `BGS-EXT-GAP-07` bank/liquidity block | Ireland KKT/envelope and predecessor papers | support for multipliers/envelope only; BGS primitive derivation still source-led |
| `BGS-EXT-GAP-08` to `BGS-EXT-GAP-09` QE quantities/observables | term-structure/asset-pricing chapters, if relevant | conceptual support only; BGS/YAML scaling still primary |
| `BGS-EXT-GAP-10` ZLB/OBC | Gali or NK sources if ZLB treatment appears | background only; method/no-run blocker remains |
| `BGS-EXT-GAP-11` and `BGS-EXT-GAP-13` estimation/observables | Herbst; Villaverde; Hashimzade | estimation-method background only; no likelihood/posterior claim |
| `BGS-EXT-GAP-14` headline mechanism | all above, if inspected | explanatory decomposition only; no empirical validation |

### Phase 5: Verdict And Next-Action Gate

Write `tb_gap_closure_verdict.md` with one of:

```text
TEXTBOOK_CORPUS_ANALYSIS_DONE_GAP_ANCHORS_FOUND
TEXTBOOK_CORPUS_ANALYSIS_DONE_PARTIAL_ANCHORS_ONLY
TEXTBOOK_CORPUS_ANALYSIS_BLOCKED_BY_EXTRACTION_QUALITY
TEXTBOOK_CORPUS_ANALYSIS_BLOCKED_BY_RELEVANCE
```

Write `chapter_repair_recommendation.md` with exactly one next frontier:

```text
same_artifact_textbook_source_anchor_repair
bgs_extension_primitive_derivation_source_led_pass
manual_page_inspection_before_claims
no_textbook_based_repair_justified
```

Only if the verdict is `TEXTBOOK_CORPUS_ANALYSIS_DONE_GAP_ANCHORS_FOUND` or a clearly useful
partial-anchor verdict should a new TeX repair plan be written. The repair plan must preserve
GK2013 equation order and must not promote BGS extension claims.

## Stop Conditions

Stop before TeX changes if:

- fewer than two priority sources have usable technical anchors;
- RA extraction is noisy and manual page fallback has not been done;
- anchors are only generic textbook background and do not map to current gap IDs;
- the proposed repair would replace the GK2013 source sequence with a generic textbook exposition;
- the proposed repair would imply BGS empirical or executable validation.

## Verification Commands For This Plan

After creating the plan and any future execution package:

```text
rg -n "TEXTBOOK_CORPUS_ANALYSIS|TB-GAP-01|BGS-EXT-GAP-02|ResearchAssistant|\\.localsources|\\.localresources" docs/plans/ai_postdoc_snapshot08_textbook_corpus_analysis_plan_2026-06-06.md
test -f docs/plans/ai_postdoc_snapshot08_textbook_corpus_analysis_plan_2026-06-06.md
```

## Execution Record

Execution package:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/
```

Artifacts created:

```text
README.md
textbook_corpus_manifest.jsonl
research_assistant_preflight.md
extraction_quality_ledger.md
textbook_gap_to_candidate_source_map.md
equation_anchor_inventory.md
technical_reading_notes/
tb_gap_closure_verdict.md
bgs_extension_textbook_support_map.md
chapter_repair_recommendation.md
```

Next frontier:

```text
same_artifact_textbook_source_anchor_repair_AFTER_PAGE_VERIFICATION
```

## PDF-Ready Repair Execution Contract

Status: added after user request on 2026-06-06.

Question:

```text
Can the partial textbook anchors now produce a meaningfully new Snapshot 08 PDF for reading?
```

Baseline/comparator:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.pdf
```

Primary promotion criterion:

```text
compiled_new_pdf_after_reader_facing_body_delta
```

A new PDF is meaningful only if the TeX body changes in source-backed reader-facing locations.
Recompiling unchanged TeX is not progress.

Required micro-sequence:

```text
select_small_anchor_set
-> verify page/line anchors enough for citation use
-> patch bridge package status files from placeholder to candidate verified-anchor status
-> patch existing Snapshot 08 TeX at mapped bridge locations with concise citations/explanatory repairs
-> compile PDF with latexmk
-> inspect build log and rendered text/PDF for obvious reader-facing change
-> record build/read note
```

Selected first repair anchors:

| repair_id | anchor | source role | target |
| --- | --- | --- | --- |
| `PDF-REPAIR-01` | Ireland Euler/transversality anchors | Euler/SDF textbook bridge | `TB-GAP-01` |
| `PDF-REPAIR-02` | Ireland KKT/envelope anchors | multiplier/envelope bridge | `TB-GAP-02`; `TB-GAP-03` |
| `PDF-REPAIR-03` | Gali CES/Calvo/NK/ZLB anchors | NK closure bridge | `TB-GAP-08`; `TB-GAP-09`; BGS boundary only |

Veto diagnostics:

- selected source pages or line windows cannot be relocated;
- edits become generic textbook exposition detached from GK2013 equation order;
- source prose is copied rather than paraphrased;
- BGS extension closure, executable validation, empirical validation, or thesis progress is implied;
- LaTeX compile fails or produces an unchanged reader-facing body.

Non-claims:

```text
NO_FULL_TEXTBOOK_SOURCE_CLOSURE_CLAIM
NO_FULL_FIRST_YEAR_SELF_CONTAINED_CLAIM
NO_BGS_DERIVATION_CLOSURE_CLAIM
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

Artifact to preserve result:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/pdf_ready_repair_execution_note.md
```

## Page-Window Verification And BGS First-Slice Contract

Status: added and executed after user request on 2026-06-06.

Question:

```text
After the first reading PDF, what evidence-substrate step should run before any further PDF/TeX
writing?
```

Primary criterion:

```text
verified_anchor_package_repair_plus_separate_bgs_derivation_slice
```

Required micro-sequence:

```text
render selected textbook page windows
-> record page-image anchor ledger for TB-ANCH-001 through TB-ANCH-018
-> patch stale bridge package source statuses
-> start separate BGS extension derivation package with one bounded primitive slice
-> keep BGS executable/empirical validation blocked no-run
```

Artifacts preserving result:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/page_image_anchor_verification.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_bank_liquidity_first_derivation_slice.md
```

Veto diagnostics:

- page render fails or page witness does not match the intended anchor;
- stale "no local textbook copy found" language remains authoritative after page-window verification;
- BGS first slice claims full BGS primitive closure, runtime validation, or empirical validation;
- another PDF is generated before package status and BGS slice evidence are repaired.

Non-claims:

```text
NO_FULL_TEXTBOOK_SOURCE_CLOSURE_CLAIM
NO_FULL_FIRST_YEAR_SELF_CONTAINED_CLAIM
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

## BGS Bank Shadow-Value And Linearization Second-Slice Contract

Status: added and executed after user request on 2026-06-07.

Question:

```text
After the first BGS bank-liquidity slice, can the package derive the remaining source-led
bank shadow-value path C.29-C.30 and C.33-C.38, then map the linearized financial rows
C.69-C.77 to YAML lines 51-68 without claiming runtime validation?
```

Primary criterion:

```text
source_led_shadow_value_derivation_plus_static_linearized_yaml_map
```

Required micro-sequence:

```text
inspect BGS Appendix C.29-C.38
-> derive C.29-C.30 from the binding incentive-constraint Lagrangian
-> derive C.33 from C.28-C.32 and C.29-C.30
-> derive C.34-C.38 from the Bellman equation, net-worth law, and liquidity process
-> map C.69-C.77 to YAML lines 51-68 as static scaling/alignment only
-> update BGS package ledgers and answerability status
```

Artifacts preserving result:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_bank_shadow_value_linearization_second_slice.md
```

Veto diagnostics:

- the derivation silently changes source timing or notation;
- the C.69-C.77 to YAML map is treated as a proof of executable semantics;
- the slice claims full BGS closure, ZLB/OBC validation, posterior evidence, or empirical QE sign;
- the slice replaces source-led BGS derivation with generic textbook multiplier prose.

Non-claims:

```text
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
```

## Autonomous BGS Bank Scaling And Runtime-Readiness Bundle

Status: added and executed after user supervision concern on 2026-06-07.

Skeptical audit:

```text
The previous micro-slice plan was too supervision-heavy. A junior-PI-level next action should bundle
the remaining static bank-block scaling work and produce a precise runtime-readiness gate. The bundle
must still fail closed if it treats static YAML formulas as executable pydsge/OBC validation, if it
uses row-count growth as progress, or if it claims thesis progress without reader-facing TeX body
delta and rendered common-sense review.
```

Question:

```text
Can the BGS package close the static/source-led scaling explanation for the bank block far enough to
distinguish (a) source-derived steady-state scaling identities, (b) YAML calibration witnesses, and
(c) candidate source-code mismatches that must be checked before runtime validation?
```

Primary criterion:

```text
source_led_bank_scaling_derivation_plus_runtime_readiness_gate
```

Required autonomous bundle:

```text
inspect BGS C.22-C.38 and C.69-C.77 beside YAML lines 51-68 and calibration lines 186-204
-> derive static scaling for C.71, C.76, and C.77 where source equations determine it
-> map YAML ratios KB_Y, BB_Y, QB, D_Y, N_Y, N_N, theta/gamma, omega/gamma, RCBL, NU_* and MU
-> classify each ratio as source-derived, code-calibrated witness, or blocked
-> record candidate source-code alignment issue if YAML line 68 uses total k/b where C.77 uses bank Kb/Bb
-> update BGS package ledgers, code alignment, question bank, answerability map, README, and execution note
-> produce a no-run runtime-readiness gate for future pydsge/OBC validation
```

Artifacts preserving result:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_bank_scaling_and_runtime_readiness_bundle.md
```

Veto diagnostics:

- static YAML calibration formulas are treated as proof of executable semantics;
- the candidate line-68 `k(-1), b(-1)` versus source `Kb,t-1, Bb,t-1` issue is ignored;
- the bundle claims full BGS extension derivation closure, ZLB/OBC validation, posterior evidence, or empirical QE sign;
- the bundle generates a new PDF without a reader-facing TeX body delta and common-sense read.

Non-claims:

```text
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
NO_NEW_PDF_AUTHORIZED_BY_STATIC_PACKAGE_DELTA_ONLY
```

## Plan Verdict

```text
TEXTBOOK_CORPUS_ANALYSIS_PLAN_CREATED
REOPENS_STALE_TEXTBOOK_COPY_BLOCKER_USING_LOCAL_CORPUS
TEXTBOOK_CORPUS_ANALYSIS_EXECUTED_PARTIAL_ANCHORS_ONLY
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
BGS_BANK_EXTENSION_FIRST_DERIVATION_SLICE_EXECUTED_SEPARATELY
BGS_BANK_SHADOW_VALUE_LINEARIZATION_SECOND_SLICE_EXECUTED_SEPARATELY
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_EXECUTED_SEPARATELY
NO_FULL_TEXTBOOK_SOURCE_CLOSURE_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_DERIVATION_CLOSURE_CLAIM
```
