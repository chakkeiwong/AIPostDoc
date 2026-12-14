# V15 source-preservation reconciliation

Date: 2026-10-23. Scope: the October consolidation from frozen
`integrated_v16` to `recurrence_exec_v15`. This completes the version
reconciliation of the existing passage-disposition reviews. It does not
complete the August-to-current release audit, universal equation exposition,
exact-source validation, or whole-book reader acceptance.

## Evidence and decision

The preservation comparator is the 554-page `integrated_v16` PDF, SHA256
`b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0`.
The current candidate is the 531-page `recurrence_exec_v15` PDF, SHA256
`429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
Both frozen source trees and manifests remain under `../../build_evidence/`.

The comparison finds 24 changed and 29 identical source-manifest inputs, with
none added or removed. These are file counts, not active-body coverage counts:
some inputs contain inactive inherited text. The [bindings](v15_source_disposition_bindings.json)
record the actual hashes and reviewed predecessors. The judgments below use
the earlier semantic comparisons plus the complete follow-up differences read
in this continuation; hash equality only establishes that the reviewed text
has not subsequently changed.

**Decision:** no known unaccounted substantive removal remains in this
October comparison. The checked equations, derivations, examples, assumptions,
source distinctions and qualifications have active destinations or a reasoned
omission. Useful retrieval added during recurrence repair remains. This is an
author reconciliation of the recorded reviews, not a new independent review
of every unchanged paragraph. A later source or reader finding can reopen a
specific disposition.

## All changed inputs

Paths in the tables are relative to each frozen build's `source/`. The
foundation predecessor is v10; central v6; tail v9; root v10. Full source
differences from those predecessors to v15 were inspected, including changes
to inactive blocks. They are preserved as `v15_reconcile_*.patch` beside this
record. Earlier reports retain their original scope and version.

### Foundations and Chapter 19

The [foundation regression](final_foundations_recurrence_regression.md)
accounts for 75 grouped hunks, relocations and active destinations. The
[earlier dispositions](foundations_deletion_dispositions.md) supply the
original restoration judgments. This reconciliation adds the
[v10-to-v15 follow-up](v15_reconcile_foundation_v10.patch).

| Changed input | Reconciliation to v15 |
|---|---|
| `bgs_mathematical_economic_teaching_reconstruction.tex` | The earlier review accounts for the relocated GK and SW dictionaries, added intermediate algebra and Chapter 19 chain-rule/curvature teaching. Follow-up folds GK source orientation into the chapter opening, retaining attribution, published equation order and the distinction between source derivation and local fill-ins. It defines growth and Calvo uses of gamma locally, groups headings with diagrams, and removes a forced blank break. No unique derivation or qualification disappears. |
| `chapter_7_reader_route.tex` | Byte-identical to reviewed v10. Relocated convention examples, ensemble dimensions and valuation reminders remain active. |
| `concept_first_frontmatter.tex` | Follow-up groups heading/question/diagram material for layout. Expanded input-ratio algebra, reset-price tail and price-index differential remain. |
| `concept_first_part_i.tex` | Byte-identical to reviewed v10. Balance-sheet product rule and steady-state value weights remain. |
| `mathematical_teaching_bridge.tex` | Byte-identical to reviewed v10. Installation timing remains distinct from other contemporaneous demand, labor, utilization and expectation effects. |
| `parts_ii_iii_causal_reader_route.tex` | Follow-up replaces authoring commentary with the economic reason for recalling the household Euler condition. It preserves the portfolio boundary, dated equations and scalar/vector OBC teaching. Consolidated adjacent selector explanation retains dimensions, bound and actual/notional-rate distinction. |
| `sme_scene_bgs_candidate.tex` | Byte-identical to reviewed v10. Six convention examples remain; omitted generic framing did not carry a separate result. |
| `sme_scene_efficient_obc.tex` | Byte-identical to reviewed v10. The removed long scalar/matrix tail has its checked active destination in the causal reader route, including limiting cases, finite sums, terminal-manifold and rank qualifications. |
| `sme_scene_reconstruction.tex` | Byte-identical to reviewed v10. Historical 7.94 example and its evidentiary limit remain. |
| `statistical_object_handoff.tex` | Byte-identical to reviewed v10. Gaussian prediction/update derivation and likelihood/posterior distinction remain. |

### Chapters 14–18

The [central dispositions](central_deletion_dispositions.md) identify the
removed passage families and their active destinations. They explicitly
exclude the inactive detailed-evidence branch of the candidate archive.
The [v6-to-v15 follow-up](v15_reconcile_central_v6.patch) was read in full.

| Changed input | Reconciliation to v15 |
|---|---|
| `chapter_7_source_led_archive.tex` | The source-led level, approximation, shock and closure sequences remain at the destinations recorded by the reviewer. The later changes clarify profit versus inflation Pi and remove a forced break. The restored Euler, direct-holding, financial-weight, dated-bond and shock-memory explanations survive. A removed preview is not used to justify removing these varied local reminders. |
| `part_iv_candidate_and_evidence_archive.tex` | The prior holder-composition wording defect is repaired: a fixed-total transfer changes the bank-held entrant base while leaving the total-asset comparator fixed. Six receiving relations are called six. Dated funding, bond, liquidity, entrant, investment and closure derivations remain. The inactive detailed-evidence branch is not counted as retained teaching. |
| `part_iv_candidate_and_evidence_route.tex` | The follow-up consolidates an adjacent duplicate question list while retaining all four questions in the included scene. Outcomes distinguish local B16/active-liquidity failures from stored author-output replay; the old claim about rejection of an official path is not restored. Corrected-model non-run status remains immediately before the scene. |
| `paper_appendix_mathematical_issues_reader_chapter.tex` | Byte-identical to reviewed v6. All earlier correction expansions, exact verdicts and the dated holder-swap qualification remain. |

### Chapters 20–30

The [tail dispositions](tail_deletion_dispositions.md) and
[final bounded regression](final_tail_recurrence_regression.md) supply the
semantic comparison and v9 inheritance. The
[v9-to-v15 follow-up](v15_reconcile_tail_v9.patch) was read in full, through
the v9-to-v14 comparison and the separately checked
[v14-to-v15 delta](v14_v15_source_delta.patch).

| Changed input | Reconciliation to v15 |
|---|---|
| `errors_and_gaps_linear_synthesis.tex` | Byte-identical to reviewed v9. Economic ridge callback, five-premise bridge and distinct remedies for error, ambiguity, incomplete specification and insufficient evidence remain. |
| `parts_v_vi_scientific_reader_route.tex` | The D139A description is corrected: liquidity has fixed positive coefficient .149, with process/helper/observable present. Local failures are kept separate from author figure replay. Scalar-to-vector filter recall and the distinct posterior-exploration question remain. |
| `sme_scene_computation.tex` | Byte-identical to reviewed v9. Scalar bank-net-worth prediction/update example remains. Its removed duplicate tail has the previously checked active account. |
| `technical_evidence_archive.tex` | Follow-up adds model identity before historical results, the equation-to-YAML-to-Dynare liquidity example and separate observation mapping, and the corrected Chapter 30 backward reference. V15 distinguishes failed name lookup, full-sigma evaluation of 0.15-sigma data, and finally matched scales before interpreting each objective comparison. Historical numbers, displays, source labels and qualifications remain. Incorrect recovery/truth language is superseded, not preserved as an endorsed conclusion. The 29-item history remains present; its pacing remains open. |

### Wrapper, opening, concordance and figures

All four inputs are identical to reviewed v10. The
[root dispositions](root_source_dispositions.md) remain applicable; their
full v16-to-v15 diffs were also read during reconciliation.

| Changed input | Reconciliation to v15 |
|---|---|
| `bgs_forensic_opening_repaired_main.tex` | Date metadata and inactive duplicate FOC framing are not reader-facing progress. Removing the redundant Boehl heading leaves its included derivation active. |
| `forensic_introduction.tex` | The intact economic mechanism precedes the evidence taxonomy. Signs remain conditional, with dates, units and expected policy path explicit. |
| `lower_bound_occbin_nk_concordance.tex` | Component log deviations replace the misleading instruction to log an already-deviation vector. Calibration and regime equations remain. |
| `visual_master_catalog.tex` | Two-state/exit-continuation diagrams retain the consequences without spurious third outcomes; conditional sign labels, corrected scale boundary and backward caption preserve the intended distinctions. |

### Two remaining scene files

Their complete [v16-to-v15 diff](v15_reconcile_additional_v16.patch) was read
directly rather than inferred from a prior report.

| Changed input | Reconciliation to v15 |
|---|---|
| `sme_scene_experiments.tex` | An adjacent repeated introduction and final summary are removed. Four questions and the .05/7.94 examples remain. The parent route immediately before the input states that the historical systems predate repairs and none evaluates the corrected reconstruction; immediately after, it gives the outcomes with correct local-versus-author scope. Thus the removed non-run qualification has an active, adjacent destination. “Cards” becomes “calculations.” |
| `sme_scene_obc.tex` | The “graph does not blush” aside is replaced by direct date-by-date consistency explanation. The transition now correctly says that the current chapter extends the scalar calculation to matrices before Chapter 9 introduces reusable maps. All equations remain. The omission concerns the aside's wording, not its sign-test lesson. |

## What closes and what remains

| Obligation | Outcome |
|---|---|
| October consolidation preservation | Reconciled to v15 for every changed manifest input, with inactive material distinguished. No confirmed unremedied substantive loss. |
| August-to-current release preservation | Not closed by this narrower comparison; earlier release records and exact-source obligations retain their own scope. |
| Equation exposition and source correctness | Not certified by source survival. Continue the existing audit in chapter order; concrete missing premises require TeX repair. |
| Reader comprehension and pacing | Prior bounded reviews carry only within their recorded scope. Long chronology, adjacent repeated schematics and other pacing findings remain. |
| Final whole-book and human acceptance | Pending. The current candidate remains provisional. |

No TeX, model, data, historical run, frozen build or delivery changed during
this reconciliation. The next progress-bearing action is an equation-exposition
repair where the chapter-order audit identifies a real interruption.
