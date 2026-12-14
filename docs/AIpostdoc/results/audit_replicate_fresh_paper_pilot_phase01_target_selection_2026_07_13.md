# Fresh-Paper Pilot Phase 01 Result: Hansen (1985) Selected

Date: 2026-07-13

Status: `TARGET_SELECTED_DURABLE_PRIMARY_CORPUS_CREATED`

## Decision

Select Gary D. Hansen (1985), “Indivisible Labor and the Business Cycle,” as
the first fresh non-BGS Audit-Replicate pilot.

## Candidate Comparison

| Candidate | Public technical source | Code surface | Central bounded target | Main risk | Decision |
| --- | --- | --- | --- | --- | --- |
| Hansen (1985) | 19-page public full text | one 6 KB Dynare model plus 1.6 KB helper | Table 1, divisible vs indivisible labor; capital-correlation discrepancy | third-party rather than author code; local Dynare absent | selected |
| Schmitt-Grohe and Uribe (2003) | stable paper records and public implementation route | one 18 KB Dynare model | compare small-open-economy closure devices | more equations/closures; code path initially misidentified and needs broader source study | deferred as second pilot |
| Gali and Monacelli (2005) | public working-paper routes | 15 KB multi-regime model with four runs, generated tables and figure | Section 5, Figure 1, Tables 1-2 | materially broader policy/welfare surface and multi-run orchestration | deferred until controller has one small fresh close |

Citation count and familiarity were not promotion criteria. Hansen wins on the
joint scientific/engineering criterion: a nontrivial mechanism, exact paper
table, explicit comparator, compact code, and a falsifiable discrepancy.

## Scientific Question

Can the paper's Table 1 moments for divisible and indivisible labor be
reconstructed from its equations and pinned public Dynare code, and why does
the code describe output-capital correlation as procyclical when the paper
reports approximately `0.06` and `0.05`?

The discrepancy is not yet called a typo. Candidate explanations include OCR
or table interpretation, solution-method differences, simulation/filtering
details, code behavior, and an original-paper error.

## Source Inspection Evidence

- The paper defines divisible labor in Section 3.1 and lottery-convexified
  indivisible labor in Section 3.2.
- Equation (14) makes aggregate utility linear in leisure, producing the key
  infinite aggregate intertemporal substitution result.
- Section 4 calibrates capital share `0.36`, quarterly depreciation `0.025`,
  discount factor `0.99`, divisible-labor utility weight `2`, full-time hours
  `0.53`, TFP persistence `0.95`, and shock standard deviation `0.00712`.
- Table 1 uses 100 simulations of 115 periods, logged series, and HP filtering
  with penalty 1600.
- The pinned public code carries both labor branches and the same calibration,
  simulation count, sample length, and filter penalty.
- The code repository states that replication files may document paper typos,
  but that statement is only a hypothesis source.

## Durable Corpus

`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/`

Captured originals:

- paper PDF SHA-256 `efaa8741...`;
- OpenAlex metadata SHA-256 `d3529616...`;
- pinned `Hansen_1985.mod` SHA-256 `e2ce4e5f...`;
- pinned helper SHA-256 `656f76af...`;
- pinned repository README SHA-256 `d313aad8...`;
- layout text extract SHA-256 `530692e8...`.

The code is pinned to repository commit
`26c21f79e4c6a6b19b18e6330edc5b23489907a4`. Retrieved originals remain
immutable.

## Environment Finding

Octave is installed, but `dynare` is not currently on `PATH`. No package was
installed and no model runtime occurred. This does not block source-led
derivation or an independent bounded implementation. A later Dynare install,
if scientifically necessary, is Tier C and requires a separate decision.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| select Hansen (1985) | strongest bounded source/code/scientific target | all target-selection vetoes pass | code is third-party and runtime unavailable | PI technical reading, equation inventory, and source-code alignment | replication success or paper typo |
| defer SGU (2003) | scientifically valuable but larger | no source veto | closure-device breadth | retain as second-pilot candidate | inferior science |
| defer Gali-Monacelli (2005) | strong target but multi-regime | no source veto | four runs plus welfare/figure scope | revisit after first pilot close | inability to replicate |

## Post-Selection Red Team

Strongest alternative explanation: Hansen may be too canonical and compact to
stress all controller features. That is acceptable for the first scientific
close but must not be generalized to arbitrary papers.

What would overturn the choice: technical reading reveals that Table 1 cannot
be reconstructed without unavailable source details, or that the pinned code
implements a materially different model with no defensible alignment route.

Weakest evidence: citation closure and full derivation/code alignment are not
yet complete. These are the next phase, not silently assumed facts.

