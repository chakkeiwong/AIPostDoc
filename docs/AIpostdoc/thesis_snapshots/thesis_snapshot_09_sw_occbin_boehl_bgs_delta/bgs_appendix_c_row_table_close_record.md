# BGS Appendix C Row Table Close Record

Date: 2026-06-16

## What Was Done

Patched the master derivation plan with a dedicated row-table execution
subplan and executed the first substantive slices of the table. This close
record has now also been refreshed after the C.52-C.68 two-gate block.

New plan:

```text
docs/plans/bgs_appendix_c_source_annotated_row_table_execution_plan_2026_06_16.md
```

Parent plan patched:

```text
docs/plans/bgs_expanded_source_led_derivation_chapter_plan_2026_06_15.md
```

New substrate artifacts:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  bgs_appendix_c_source_annotated_row_table.md
  bgs_appendix_c_row_table_status.md
  bgs_appendix_c_row_table_close_record.md
  best_source_equation_inclusion_audit.md
  bgs_derivation_ladder.md
  bgs_delta_stuck_ledger.md
```

Follow-on execution in the same plan opened and executed:

```text
TWO_GATE_BLOCK_C52_C68_SW_SUPPORT_EXECUTION
C69_C96_TWO_GATE_AND_PDF_REPAIR_LOOP
```

The execution record for this block is now in:

```text
docs/plans/bgs_appendix_c_source_annotated_row_table_execution_plan_2026_06_16.md
```

## Scientific Delta

The project now has a row-level source map for BGS Appendix C.3, C.4, and the
nonfinancial part of C.5:

```text
C.22-C.38 bank level block
C.39-C.51 policy, liquidity, fiscal, and market-clearing block
C.52-C.68 nonfinancial linear block
C.69-C.85 financial/policy/purchase linear block
C.86-C.96 shock processes and post-C.96 external boundary
```

Each row records source role, predecessor support, current Round 4 TeX
coverage, derivation status, ambiguity/branch risk, and next action. This is
the substrate needed before per-node derivation files and model-file
debugging.

After the PI correction, the substrate also now has the start of the two-gate
program:

```text
Gate A: best-source equation inclusion audit started for GI2015, Boehl 2021,
        SW2007/Pfeifer rows needed for BGS C.52-C.68, and BGS C.69-C.96
Gate B: BGS derivation ladder started for C.22-C.96 plus post-C.96 boundary
Stuck ledger: ten stuck points recorded
```

The C.52-C.68 slice separates inherited SW rows from BGS-delta pressure
points. The inherited rows are consumption, investment, production,
utilization, price Phillips, wage Phillips, and resource-constraint machinery.
The BGS-delta or branch-sensitive rows are:

```text
C.55-C.56 direct household capital/bond holdings
C.59/EQ8 capital-law investment-shock normalization
C.62 return on capital
C.61/C.63/C.65 effective-versus-installed capital notation
C.52-C.54 deposit/risk-premium/Fisher scaling bridge
```

## Checks

| check | result |
| --- | --- |
| plan exists | pass |
| skeptical audit included | pass |
| parent plan linked | pass |
| row table exists | pass |
| C.22-C.51 represented | pass |
| Gate A initial OBC source audit | pass, partial |
| Gate A SW/Pfeifer C.52-C.68 source audit | pass, first pass |
| Gate A BGS C.69-C.96 source audit | pass, first pass |
| Gate B initial C.22-C.96 ladder | pass, first pass |
| stuck ledger exists | pass |
| forbidden runtime/model actions avoided | pass |
| Claude health probe | pass |
| Claude substantive review | failed/timed out; not used as acceptance evidence |

## Honest Verdict

This is useful substrate progress, not a final derivation chapter and not a
debugging authorization. The row table and ladder now have first-pass coverage
for printed C.22-C.96 plus the post-C.96 GitHub/YAML boundary. The two-gate
program is still not final: GI2015/Boehl, SW/Pfeifer, and BGS Appendix C are
started; GK inclusion audit, per-node derivation files, and external
GitHub/YAML witness audit remain.

## Next Step

Continue from the row table into per-node derivation and external-boundary
work:

```text
per-node derivation files for C.75/SDF, C.77/L68, C.79, EQ8/C.59, liquidity scaling
GitHub/YAML witness audit for post-C.96 full-model equations
```

In parallel, continue Gate A:

```text
SW2007/Pfeifer equation inclusion audit
GK2013 equation inclusion audit
exact GI2015 NK equations 22-24 audit
Boehl equation-fidelity check for equations 28-29
BGS post-C.96 YAML/code equation boundary audit
```

After the full row table and inclusion audits are complete, create per-node
derivation files for rows marked `branch_seed` or `partial_tex`. The first
per-node targets already visible are:

```text
STUCK-C62-CAPITAL-RETURN-DERIVATION
STUCK-EQ8-CAPITAL-SHOCK-NORMALIZATION
STUCK-BGS-DEPOSIT-RISKPREMIUM-SCALING
STUCK-EFFECTIVE-CAPITAL-NOTATION
STUCK-SDF-TIMING
STUCK-L68-ASSET-BASE
```

Only after those nodes are derived should the next same-TeX derivation repairs
or model-file work be considered.

## Non-Claims

No final BGS model, no singleton corrected branch, no executable readiness, no
runtime readiness, no estimation/replication result, and no Claude acceptance
are claimed.
