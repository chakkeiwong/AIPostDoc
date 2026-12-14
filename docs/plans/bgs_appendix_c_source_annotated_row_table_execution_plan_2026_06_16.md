# BGS Appendix C Source-Annotated Row Table Execution Plan

Date: 2026-06-16

Parent frontier:

```text
COMPLETE_SOURCE_ANNOTATED_BGS_APPENDIX_C_ROW_TABLE
GATE_A_BEST_SOURCE_EQUATION_INCLUSION_AUDIT
GATE_B_COMPLETE_BGS_DERIVATION_LADDER
```

Parent close record:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/round_04_close_record.md
```

## Objective

Create a source-annotated row table for BGS Appendix C rows C.22-C.96 so that
future branch-node derivations and model-file work start from a complete
row-level source map rather than from isolated ambiguity labels. This is a
pre-forensic substrate: it does not choose a corrected BGS model.

After the PI correction, the row table is only one half of the required
substrate. The other half is a best-source equation inclusion audit. For each
best source equation, the agent must decide include/exclude/defer with a
reason, and for each included equation it must say where it appears or should
appear in the derivation package.

## Entry Conditions

| condition | status |
| --- | --- |
| Round 4 source-led derivation PDF exists | yes, 81 pages |
| BGS primary text extract exists | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt` |
| Appendix C row universe identified | C.22-C.96 from local extract |
| Runtime/model debugging authorization | absent and not needed |
| Claude worker health | tiny probe succeeded with `CLAUDE_PROBE_OK`; prior review failure was prompt/file-scope related |

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Can every relevant BGS Appendix C row be assigned a source role, current-draft coverage status, and next derivation/branch action? |
| exact baseline | Round 4 PDF/TeX and sidecars in `thesis_snapshot_09_sw_occbin_boehl_bgs_delta`. |
| comparator | BGS Appendix C extract lines containing C.22-C.96, plus predecessor chapters already in the PDF. |
| primary criterion | A durable row table exists with one row per Appendix C source equation, including source location, economic block, row role, current TeX coverage, derivation status, ambiguity/branch status, and next action. |
| veto diagnostics | missing C-row ranges; row count substituted for understanding; runtime/model edits; branch truth claim; sidecar not tied to TeX coverage; Claude whole-document prompt that hangs again. |
| explanatory diagnostics | counts by source block, coverage status, ambiguity count, rows needing same-TeX derivation, rows needing branch-node files. |
| not concluded | No final BGS model, no singleton branch, no executable readiness, no runtime/debugging authorization. |
| result artifacts | `bgs_appendix_c_source_annotated_row_table.md`, status/close record, tiny Claude probe/review records if used. |

Additional result artifacts for the two-gate program:

```text
best_source_equation_inclusion_audit.md
bgs_derivation_ladder.md
bgs_delta_stuck_ledger.md
```

## Required Artifacts

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  bgs_appendix_c_source_annotated_row_table.md
  bgs_appendix_c_row_table_status.md
  bgs_appendix_c_row_table_close_record.md

docs/plans/reviews/bgs_appendix_c_row_table_2026_06_16/
  tiny_probe.md
  excerpt_review_*.md, only if review prompts remain small and responsive
```

## Execution Slices

| slice | rows | objective | stop/continue condition |
| --- | --- | --- | --- |
| 1 | C.22-C.38 | bank level block | Complete bank row table and identify rows already derived in Round 4 versus rows needing branch-node files. |
| 2 | C.39-C.51 | policy, liquidity, fiscal, market clearing | Complete policy/market-clearing rows and link C.39-C.43/C.48-C.51 to Round 4 TeX coverage. |
| 3 | C.52-C.68 | nonfinancial linear block | Separate inherited SW rows from BGS-specific direct-holding/return rows and mark current derivation coverage. |
| 4 | C.69-C.85 | financial linear, policy, purchase observables | Map already expanded rows and unresolved ambiguity rows. |
| 5 | C.86-C.96 and extra GitHub/YAML note | shock processes and unavailable/full-equation boundary | Record which rows are source-present versus external-code/full-yaml boundary. |

## Best-Source Equation Inclusion Slices

| slice | source | objective |
| --- | --- | --- |
| A1 | GI2015 OccBin | audit method equations, scalar example, RBC example, NK ZLB example, and decide what must be included for BGS OBC foundation |
| A2 | Boehl 2021 | audit equations (1)-(29), deciding which are needed for BGS efficient-OBC foundation and which are implementation/performance-only |
| A3 | SW2007/Pfeifer support | audit medium-scale equations used by BGS C.52-C.68 and identify missing derivations |
| A4 | GK2013 | audit bank/QE equations already in the GK chapter and identify any missing equations relative to BGS bank/QE deltas |

## BGS Derivation Ladder Slices

For each BGS Appendix C row, fill:

```text
BGS row id
best predecessor/source row(s)
notation harmonization
BGS delta
derivation path
stuck point / branch node
current TeX coverage
next action
```

The first execution in this turn should complete slices 1-2 if feasible. If
time remains, continue into slice 3. Do not return to the PI after a single
micro-row unless a true blocker appears.

## Active Execution Record: TWO_GATE_BLOCK_C52_C68_SW_SUPPORT_EXECUTION

Date opened: 2026-06-16

Trigger:

```text
PI requested: if this action is not in the plan, patch the plan to have a record and execute.
```

Action now explicitly recorded:

```text
TWO_GATE_BLOCK_C52_C68_SW_SUPPORT_EXECUTION
```

Scope:

```text
Gate A: extend best-source equation inclusion audit to SW2007/Pfeifer rows
        that support BGS Appendix C.52-C.68.
Gate B: extend the BGS derivation ladder and row table for C.52-C.68.
```

Concrete target artifacts:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  bgs_appendix_c_source_annotated_row_table.md
  best_source_equation_inclusion_audit.md
  bgs_derivation_ladder.md
  bgs_delta_stuck_ledger.md
  bgs_appendix_c_row_table_status.md
  bgs_appendix_c_row_table_close_record.md
```

Evidence contract for this block:

| field | value |
| --- | --- |
| scientific question | Can BGS C.52-C.68 be separated into inherited SW/Pfeifer rows, true BGS direct-holding deltas, and live forensic branch/stuck points? |
| exact baseline | Round 4 TeX/PDF plus current C.22-C.51 row table, Gate A GI/Boehl audit, Gate B C.22-C.51 ladder. |
| comparators | BGS extract lines 2975-3152; SW2007 model equations (2)-(13); SW appendix household/capital FOCs; Pfeifer `Smets_Wouters_2007_45.mod` equation sequence `SWMOD-SEQ-013` through `SWMOD-SEQ-023` and `SWMOD-SEQ-032`. |
| primary criterion | C.52-C.68 rows are filled in the row table and ladder; SW/Pfeifer source equations used by those rows receive include/exclude/defer decisions; new stuck points are recorded rather than silently resolved. |
| veto diagnostics | treating all C.52-C.68 rows as generic SW without isolating C.55-C.56/C.62; treating EQ8/C.59 as solved because a row exists; claiming runtime/model readiness; editing `.mod`/YAML; making a singleton BGS model claim. |
| explanatory diagnostics | count of C.52-C.68 rows completed; count of SW/Pfeifer rows audited; list of new stuck/branch nodes and next TeX repair actions. |
| not concluded | No final BGS model, no executable readiness, no Dynare/pydsge debugging authorization, no branch truth, no full Appendix C completion. |
| result artifact | status/close records updated after the block. |

Skeptical audit before execution:

| risk checked | verdict | control |
| --- | --- | --- |
| Wrong baseline | pass | use BGS primary Appendix C.5 target plus SW2007/Pfeifer as predecessor, not a synthetic DSGE model |
| Proxy metric drift | pass with guard | row count is not enough; every row needs source role, derivation status, ambiguity/branch status, and next action |
| Missing stop conditions | pass | stop before runtime/model edits and mark code/YAML comparisons as later witness work |
| Unfair comparison | pass | SW rows are compared to SW2007/Pfeifer, while C.55-C.56 and C.62 are marked BGS/GK deltas |
| Hidden assumptions | pass with guard | C.59/EQ8, C.62 return timing, and return notation must stay branch/stuck candidates |
| Stale context | pass | incorporates PI correction that source-surpassing requires equation-by-equation inclusion and BGS derivation ladder |
| Environment mismatch | pass | no Dynare, pydsge, YAML, `.mod`, simulation, or estimation required |
| Artifact-answer mismatch | pass | the sidecars directly answer what must be derived before the BGS delta/model phase |

Execution verdict:

```text
AUDIT_VERDICT_PASS_FOR_TWO_GATE_BLOCK_C52_C68_SW_SUPPORT_EXECUTION
```

## Active Execution Record: PDF_REPAIR_LOOP_FROM_C52_C68_SUBSTRATE

Date opened: 2026-06-16

Trigger:

```text
PI requested continuation until a new PDF exists and the process loops five
times or produces an accepted PDF document.
```

Action now explicitly recorded:

```text
PDF_REPAIR_LOOP_FROM_C52_C68_SUBSTRATE
```

Objective:

Patch the same reader-facing TeX/PDF body using the C.52-C.68 two-gate
substrate, compile a new PDF, and run local review/repair loops up to five
times or until the PDF is accepted for this slice.

Evidence contract:

| field | value |
| --- | --- |
| scientific question | Can the C.52-C.68 sidecar findings be converted into reader-facing derivation repairs in the current BGS foundation PDF? |
| exact baseline | Round 4 PDF/TeX at 81 pages plus the completed C.52-C.68 row table, SW/Pfeifer inclusion audit, derivation ladder, and stuck ledger. |
| primary criterion | A newly compiled PDF exists and includes same-TeX repairs for C.52-C.54 risk-premium/deposit scaling, C.57/C.68 efficient-wage bridge, C.61/C.63/C.65 capital-services notation, and C.62 capital-return derivation. |
| veto diagnostics | sidecar-only update; governance text leaking into PDF body; runtime/model edits; claiming C.62/EQ8/SDF branches are solved; no new PDF; PDF build failure after focused repair. |
| explanatory diagnostics | page count, rendered-text extraction, loop ledger, common-sense persona read, target phrase search in rendered text. |
| not concluded | No final BGS model, no executable readiness, no branch truth, no complete Appendix C row-table completion, no runtime/debugging authorization. |
| result artifacts | patched TeX/PDF, refreshed `pdf_text_extract.txt`, `round_05_c52_c68_pdf_repair_loop_ledger.md`, `round_05_common_sense_persona_read.md`, `round_05_close_record.md`. |

Five-loop execution plan:

| loop | focus | required same-TeX repair or acceptance check |
| --- | --- | --- |
| 1 | C.52-C.54 risk-premium/deposit bridge | Add source-led substitution/scaling note tying SW risk-premium, Pfeifer scaling warning, BGS deposit rate, and Fisher relation. |
| 2 | C.57/C.68 efficient-wage bridge | Add reader-facing bridge from labor FOC/MRS to `w^h_t-w_t` in the wage Phillips curve. |
| 3 | C.61/C.63/C.65 capital notation | Add capital-services notation paragraph/table distinguishing installed capital, effective capital services, and BGS row notation. |
| 4 | C.62 capital-return derivation | Add level payoff-to-linear return derivation and explicitly mark what remains branch-sensitive. |
| 5 | rendered common-sense review | Compile, extract text, search for target repairs and forbidden leakage; accept if no material slice-level failure remains, otherwise write blocker/next repair. |

Skeptical audit before execution:

| risk checked | verdict | control |
| --- | --- | --- |
| Wrong baseline | pass | use the current Round 4 TeX and C.52-C.68 sidecars, not a new synthetic document |
| Proxy metric drift | pass with guard | PDF build/page count is not enough; target repairs must appear in rendered text |
| Missing stop conditions | pass | stop before model/debug/runtime work; stop on build failure after focused repair |
| Unfair comparison | pass | review only the C.52-C.68 repair slice, not full BGS finality |
| Hidden assumptions | pass with guard | C.62/EQ8/SDF ambiguities remain non-claims unless separately derived |
| Stale context | pass | incorporates PI request for actual PDF and five-loop discipline |
| Environment mismatch | pass | LaTeX/PDF build only; no Dynare/pydsge/runtime |
| Artifact-answer mismatch | pass | same-TeX repairs and compiled PDF directly answer this PDF-readiness request |

Execution verdict:

```text
AUDIT_VERDICT_PASS_FOR_PDF_REPAIR_LOOP_FROM_C52_C68_SUBSTRATE
```

## Active Execution Record: C69_C96_TWO_GATE_AND_PDF_REPAIR_LOOP

Date opened: 2026-06-16

Trigger:

```text
PI accepted the next frontier and requested patch-and-execute if the action
was not already in the plan.
```

Action now explicitly recorded:

```text
C69_C96_TWO_GATE_AND_PDF_REPAIR_LOOP
```

Objective:

Complete the BGS Appendix C row-table and derivation-ladder substrate for
C.69-C.96, update source inclusion/stuck ledgers where needed, patch the
reader-facing PDF for the highest-risk financial/policy rows, and compile a
new PDF with a slice-level review.

Evidence contract:

| field | value |
| --- | --- |
| scientific question | Can the remaining Appendix C.5 rows C.69-C.96 be mapped and the highest-risk financial/policy gaps be converted into reader-facing derivation repairs before model debugging? |
| exact baseline | Round 5 82-page PDF/TeX and completed C.22-C.68 row table/ladder/audits. |
| primary criterion | C.69-C.96 have row-table and ladder coverage; stuck/branch points are updated; the TeX/PDF visibly repairs or clarifies C.71, C.75, C.77, C.79, C.81-C.85, and the C.86-C.96 shock/external boundary. |
| veto diagnostics | treating row coverage as branch truth; claiming C.75/SDF timing solved; hiding C.79 coefficient naming; logging zero-steady-state liquidity; moving to `.mod`, YAML, Dynare, pydsge, simulation, or candidate debugging. |
| explanatory diagnostics | row counts, rendered-text target search, PDF page count, leakage search, common-sense persona read, close record. |
| not concluded | No final BGS model, no executable readiness, no branch truth, no full source-surpassing acceptance, no runtime/debugging authorization. |
| result artifacts | updated row table, ladder, inclusion audit, stuck ledger, status/close records, patched TeX/PDF, refreshed `pdf_text_extract.txt`, `round_06_c69_c96_pdf_repair_loop_ledger.md`, `round_06_common_sense_persona_read.md`, `round_06_close_record.md`. |

Five-loop execution plan:

| loop | focus | required same-TeX repair or acceptance check |
| --- | --- | --- |
| 1 | C.69-C.77 financial rows | Complete row table/ladder; patch reader-facing C.71/C.75/C.77 derivation or branch-boundary notes. |
| 2 | C.78-C.85 fiscal/policy/purchase rows | Complete row table/ladder; patch C.79 coefficient boundary and C.81-C.85 measurement-vs-structural distinction. |
| 3 | C.86-C.96 shock processes and GitHub/YAML boundary | Complete row table/ladder and state which rows are source-present versus external-code boundary. |
| 4 | branch/stuck ledger and source audit reconciliation | Update stuck ledger and source inclusion audit; ensure no branch truth or model readiness claim. |
| 5 | compile/render/review | Compile PDF, refresh text extract, run target phrase and leakage checks, write persona read and close record. |

Skeptical audit before execution:

| risk checked | verdict | control |
| --- | --- | --- |
| Wrong baseline | pass | use BGS source rows C.69-C.96 and current TeX, not a model-file proxy |
| Proxy metric drift | pass with guard | row count must produce derivation role and next action; PDF must contain reader-facing repairs |
| Missing stop conditions | pass | no runtime/model edits; unresolved C.75/C.79/C.81 become branch/stuck notes |
| Unfair comparison | pass | compare financial rows to BGS/GK source logic and policy/purchase rows to BGS Appendix C level rows |
| Hidden assumptions | pass with guard | keep zero-liquidity, SDF timing/sign, bond coefficient naming, bank-held/total stocks visible |
| Stale context | pass | follows Round 5 verdict that full standard is not met and the next frontier is C.69-C.96 plus branch nodes |
| Environment mismatch | pass | LaTeX/PDF and sidecar work only; no Dynare/pydsge/YAML/model debugging |
| Artifact-answer mismatch | pass | substrate plus same-TeX repairs directly answer the requested next step |

Execution verdict:

```text
AUDIT_VERDICT_PASS_FOR_C69_C96_TWO_GATE_AND_PDF_REPAIR_LOOP
```

## Claude Prompt-Design Correction

Previous Claude review failed because the prompt asked the worker to inspect a
large TeX/PDF extract. A tiny probe succeeded:

```text
CLAUDE_PROBE_OK
```

Therefore future Claude reviews in this lane must use one of:

```text
tiny health probe
single excerpt pasted into prompt, <= 150 lines
single row-table slice, <= 20 rows
one concrete yes/no or ACCEPT/REVISE question
```

Forbidden Claude prompt pattern:

```text
whole-document TeX/PDF review with broad mathematical scope
```

Claude remains read-only reviewer only.

## Skeptical Plan Audit Before Execution

| risk checked | verdict | control |
| --- | --- | --- |
| Wrong baseline | pass | baseline is Round 4 PDF/TeX and BGS primary extract |
| Proxy metric drift | pass with guard | row table must include role, coverage, derivation status, and next action, not just equation IDs |
| Missing stop conditions | pass | no runtime/model edits; source row gaps become boundary rows |
| Unfair comparison | pass | comparator is the target source appendix itself |
| Hidden assumptions | pass with guard | table has explicit columns for ambiguity, branch status, and predecessor/source role |
| Stale context | pass | plan incorporates PI correction and Claude prompt failure diagnosis |
| Environment mismatch | pass | no Dynare/pydsge/runtime required |
| Artifact-answer mismatch | pass | row table directly answers what remains before branch derivations/model debugging |

Execution verdict:

```text
AUDIT_VERDICT_PASS_FOR_APPENDIX_C_ROW_TABLE_SLICE_EXECUTION
```

## Forbidden Actions

```text
NO_RUNTIME
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_SIMULATION
NO_ESTIMATION
NO_FINAL_DEBUGGED_MODEL_CLAIM
NO_SINGLETON_CORRECTED_MODEL_CLAIM
NO_BRANCH_TRUTH_CERTIFIED
NO_EXECUTABLE_READINESS_CLAIM
```
