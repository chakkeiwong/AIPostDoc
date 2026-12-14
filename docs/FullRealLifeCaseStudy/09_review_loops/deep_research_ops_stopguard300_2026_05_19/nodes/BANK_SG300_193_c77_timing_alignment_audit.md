# BANK-SG300-193: C.77 Timing Alignment Audit

Date: 2026-05-20
Operation id: `OP-193`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `source_witness_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Is the C.77 fork primarily a timing disagreement?

## Evidence

Both forms use lagged asset positions:

- rendered paper C.77: `q_{t-1}+kb_{t-1}` and `qb_{t-1}+bb_{t-1}`;
- YAML C.77: `q(-1)+k(-1)` and `qb(-1)+b(-1)`;
- iter07-b branch: `q(-1)+kb(-1)` and `qb(-1)+bb(-1)`.

## Audit Result

The main C.77 fork is not lag timing. It is variable domain:

- `kb`, `bb`: bank-held capital and bonds;
- `k`, `b`: aggregate capital and bonds after household/QE clearing.

## Claim Delta

The banking chapter should not describe C.77 as a timing-only issue. Timing is aligned at `t-1`;
domain/ownership semantics remain unresolved.
