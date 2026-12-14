# BGS Round 4 Source-Surpassing Forensic Derivation Execution Plan

Date: 2026-06-16

Parent plan:

```text
docs/plans/bgs_expanded_source_led_derivation_chapter_plan_2026_06_15.md
ROUND4_SOURCE_SURPASSING_FORENSIC_DERIVATION_BIG_BLOCK
```

## Phase Objective

Produce the next source-led BGS derivation PDF draft by rewriting the existing
TeX/PDF in place until it is materially closer to a first-year-PhD
self-contained derivation chapter. The standard is not "summarize the sources"
or "match the best source." The standard is to surpass the best available
source family for local use by combining source order, notation harmonization,
hidden algebra, timing notes, limiting cases, and explicit ambiguity
preservation in one reader-facing mathematical artifact.

## Entry Conditions

| condition | status |
| --- | --- |
| Current TeX exists | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex` |
| Current PDF exists | 74-page compiled PDF in the same directory |
| Round 4 doctrine exists in parent plan | yes |
| Source extracts available locally | BGS, GK, SW, GI2015 OccBin, Boehl 2021, Boehl--Strobel, textbook extracts |
| Runtime/model debugging authorization | absent and not needed |

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Can the current derivation PDF be upgraded from a serious draft into a source-surpassing learner foundation for the BGS reconstruction lane? |
| exact baseline | The 2026-06-15 74-page PDF and its TeX source. |
| comparators | GI2015 method and scalar example; Boehl 2021 equations (11)-(21); BGS Appendix C.3-C.5; SW/GK predecessor chapters already in the document. |
| primary criterion | The rebuilt PDF contains same-artifact mathematical repairs for OccBin/Boehl spell intuition, BGS Appendix C row coverage, and notation/timing/self-containedness gaps. |
| veto diagnostics | sidecar-only work; generic derivation detached from source order; governance/file-manifest leakage into the PDF body; BGS branch truth claim; model/runtime debugging; no PDF rebuild; no text extract; no common-sense read. |
| explanatory diagnostics | page count, equation/source anchors, source-copy map, local five-loop rewrite ledger, rendered text leakage search, persona read, Claude review rounds when available. |
| not concluded | No final debugged BGS model, no singleton corrected branch, no runtime readiness, no executable candidate, no estimation result, no thesis completion. |
| result artifacts | patched TeX/PDF, `pdf_text_extract.txt`, Round 4 sidecars, close record, Claude review artifacts if available. |

## Required Artifacts

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
  pdf_text_extract.txt
  round_04_source_copy_map.md
  round_04_five_loop_rewrite_ledger.md
  round_04_consistency_and_self_containment_audit.md
  round_04_common_sense_persona_read.md
  round_04_close_record.md

docs/plans/reviews/bgs_round4_source_surpassing_derivation_2026_06_16/
  claude_round_01_review.md ... claude_round_05_review.md, when Claude is available
  codex_response_round_01.md ... codex_response_round_05.md, when repair is needed
```

## Five Local Review-And-Rewrite Loops

Each loop must include a same-TeX rewrite unless the loop's explicit audit
concludes that the named gap is already closed in the rendered chapter. A
sidecar-only loop is a failed loop.

| loop | objective | required same-TeX payload | pass condition |
| --- | --- | --- | --- |
| 1 | Source-copy map and OccBin/Boehl spell intuition | Add a scalar or two-period example that starts from the GI2015 asset-pricing schedule and shows how an assumed binding spell changes the current object through future expectations. Then connect the same scalar logic to Boehl's `(l,k)` spell inequalities. | A reader can explain why OccBin/Boehl is not a static max rule. |
| 2 | BGS Appendix C source-order row coverage | Add source-order notes for C.39-C.48 and C.78-C.85: policy rule, ZLB, liquidity, QE processes, fiscal budget, bond return, market clearing, and purchase identities. | The BGS Appendix C rows are not isolated equations; their source order and role in the model closure are visible. |
| 3 | Whole-document notation and timing coherence | Audit and repair notation/timing mismatches introduced by the new material: notional versus actual rate, gross versus net rate, bank-held versus total stocks, level versus log deviations, zero-steady-state liquidity, deposit return timing, and measurement scaling. | The new material does not create contradictory notation or hidden branch choices. |
| 4 | Hidden algebra and assumption fill | Add the shortest missing FOC, substitution, log-linearization, coefficient collection, or limiting-case derivations exposed by loops 1-3. | A first-year macro/finance reader needs fewer source PDFs open to follow the algebra. |
| 5 | Self-containedness and common-sense rewrite | Read the rendered text as three personas: first-year PhD, skeptical macro-finance PI, and implementation-minded model builder. Patch the same TeX for any fixable confusion. | Remaining gaps are explicit and honest rather than accidental omissions. |

## Claude Review Gate

After the five local loops and a successful PDF rebuild, run up to five
read-only Claude review rounds if the Claude worker is available. Claude is a
reviewer, not an executor and not an authority to cross scientific or runtime
boundaries. Each prompt must ask for concrete mathematical/self-containedness
gaps and forbidden-claim leaks. Fixable gaps are repaired in the same TeX/PDF;
unfixable or scope-crossing gaps are recorded in the close record. Stop before
five rounds only if Claude repeatedly returns no material fixable issues, the
same blocker recurs, or the worker is unavailable.

## Forbidden Claims And Actions

```text
NO_RUNTIME
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_SIMULATION
NO_ESTIMATION
NO_POSTERIOR
NO_MCMC_OR_HMC
NO_FINAL_DEBUGGED_MODEL_CLAIM
NO_SINGLETON_CORRECTED_MODEL_CLAIM
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_BULK_VERBATIM_PROSE_IN_FINAL_REPORT
```

## Stop Conditions

```text
missing_source_evidence_for_named_rewrite_gap
copying_boundary_violation
latex_build_blocked_after_focused_repair
new_equation_contradiction_requires_PI_economic_decision
runtime_or_model_authoring_boundary_reached
claude_worker_unavailable_after_minimal_probe
common_sense_read_rejects_as_not_a_derivation_chapter
```

## Default And Assumption Audit

| assumption/default | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Same TeX/PDF family remains the target | parent plan and PI instruction | avoids creating disconnected artifacts | sidecar proliferation without readable PDF progress | TeX diff and PDF build | reviewed default |
| GI2015 and Boehl 2021 control OBC source order | parent plan and source extracts | OccBin is the baseline method; Boehl builds efficient spell checks | deriving a synthetic OBC chapter detached from source logic | source-copy map rows | reviewed default |
| BGS Appendix C controls target-row order | BGS source extract | target paper rows are the forensic object | invented row order hides source ambiguity | C.39-C.48 and C.78-C.85 source-order table | reviewed default |
| Five local loops are review/rewrite loops, not five separate PI return points | user instruction and safe persistent protocol | forces substantive autonomous execution | ritual checklists with no TeX delta | loop ledger must name TeX line/section impacts | reviewed default |
| Claude may review after local loops | cross-agent policy and user authorization | useful independent critique after material exists | Claude becomes execution authority or blocks on non-material issues | bounded read-only prompts and Codex response files | reviewed default |

## Skeptical Plan Audit Before Execution

| risk checked | audit question | verdict | repair/control |
| --- | --- | --- | --- |
| Wrong baseline | Does the plan start from the current 74-page PDF rather than an old snapshot or branch tree? | pass | entry condition names the current TeX/PDF. |
| Proxy metric drift | Could page count or loop count substitute for mathematical progress? | pass with guard | primary criterion requires same-artifact mathematical repairs; loops can fail if sidecar-only. |
| Missing stop conditions | Are source, TeX, Claude, and scientific-boundary stops stated? | pass | stop conditions above. |
| Unfair comparator | Are we comparing to generic textbooks instead of best block sources? | pass | comparators are block-specific GI2015, Boehl 2021, BGS Appendix C, SW/GK. |
| Hidden assumptions | Are rate conventions, liquidity scaling, and bank-vs-total stocks flagged? | pass | loop 3 is dedicated to those assumptions. |
| Stale context | Does the plan account for the PI correction that the standard is source-surpassing? | pass | objective and parent link state it directly. |
| Environment mismatch | Does the plan require runtime, Dynare, pydsge, or model-file operations? | pass | forbidden actions block them. |
| Artifact-answer mismatch | Would the artifacts answer whether the PDF became more self-contained? | pass | requires PDF rebuild, text extract, leakage search, persona read, and close verdict. |

Execution authorization after audit:

```text
AUDIT_VERDICT_PASS_FOR_ROUND4_SOURCE_SURPASSING_REWRITE
```

The plan is execution-worthy because it names the current artifact, constrains
the work to source-grounded mathematical repairs, forbids runtime/model
debugging, and defines five local review/rewrite loops whose output must be
visible in the same reader-facing TeX/PDF.
