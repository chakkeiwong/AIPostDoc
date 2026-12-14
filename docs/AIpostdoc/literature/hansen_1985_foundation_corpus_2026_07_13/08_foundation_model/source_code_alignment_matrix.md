# Hansen (1985) Source-Code Alignment Matrix

Date: 2026-07-13

Status: STATIC_ALIGNMENT_COMPLETE_PENDING_REVIEW

| alignment_id | Paper object | Source | Code block/line | Alignment | Consequence |
| --- | --- | --- | --- | --- | --- |
| H85-CA-001 | production | H85-EQ-001 | H85-CB-004 line 96 | exact after paper k[t]=code k(-1) | pass |
| H85-CA-002 | resource | H85-EQ-002 | H85-CB-004 line 92 | exact with capital law | pass |
| H85-CA-003 | capital law | H85-EQ-003 | H85-CB-004 line 94 | timing transform | pass |
| H85-CA-004 | technology law | H85-EQ-004/DU-013 | lines 102,127-129 | local analogue, not exact | exactness veto |
| H85-CA-005 | divisible FOC | H85-EQ-005--008 | line 89 | exact FOC | pass |
| H85-CA-006 | lottery/indivisible FOC | H85-EQ-009--014 | lines 87,109 | exact reduced FOC | pass |
| H85-CA-007 | capital rental r | H85-DU-001 | line 98 | equation exact; comment reversed | warning |
| H85-CA-008 | wage w | H85-DU-002 | line 100 | equation exact; comment reversed | warning |
| H85-CA-009 | Euler | H85-DU-003 | line 84 | exact RE condition | pass |
| H85-CA-010 | steady q | H85-DU-006 | line 120 | exact | pass |
| H85-CA-011 | steady k/h | H85-DU-007 | line 116 | exact | pass |
| H85-CA-012 | steady resource | H85-DU-008 | lines 117-119 | exact | pass |
| H85-CA-013 | divisible steady h | H85-DU-009 | line 114 | exact formula | pass |
| H85-CA-014 | B formula | H85-DU-010 | line 109 | exact | pass |
| H85-CA-015 | indivisible steady h | H85-DU-011 | line 112 | exact formula | pass |
| H85-CA-016 | equal-hours calibration | H85-DU-012 | line 80 | h0 rounded | sensitivity |
| H85-CA-017 | log/HP protocol | H85-DU-014 | lines 133-145 | intended under current docs | runtime veto |
| H85-CA-018 | Monte Carlo aggregation | H85-DU-015 | lines 135-176 | 100x115 aligned | seeds unknown |
| H85-CA-019 | capital statistic | Table 1 capital IDs | lines 151,167 | reports paper k[t+1], not k[t] | mismatch |
| H85-CA-020 | productivity | H85-N-029 | line 104 | y/h | pass |
| H85-CA-021 | solution method | Section 4/footnote 16 | lines 133-135 | related, different algorithms | exactness veto |

## Alignment Summary

| Ledger | Status |
| --- | --- |
| engineering correctness | internally coherent; comments and branch operation need care |
| numerical validity | not run; steady algebra independently checks |
| scientific interpretation | partial identity with timing, shock, and method limits |

The code is a candidate for a modern first-order reconstruction, not an exact
implementation of Hansen's stochastic law, approximation algorithm, or capital
moment timing.

## Required Phase 03 Diagnostics

1. Printed h0=.53 versus exact equal-hours h0=.53432417.
2. Paper-timed code k(-1) versus code-timed current k moments.
3. No burn-in versus declared burn-in sensitivity.
4. Multiple deterministic seed batches.
5. Raw logged series versus manually HP-filtered cycles.
6. Code log-AR baseline versus paper-law sensitivity when feasible.

This matrix does not establish numerical replication, paper typo, method
equivalence, final truth, or product capability.

