# Second-Paper Generalization Target Selection Result

Date: 2026-07-13

Status: `BORN_PFEIFER_SELECTED_SOURCE_READING_UNLOCKED_NO_RUNTIME`

## Decision

Select Born and Pfeifer, "The New Keynesian Wage Phillips Curve: Calvo vs.
Rotemberg," as the second Audit-Replicate scientific pilot.

## Candidate Comparison

| Candidate | Mechanism and exact target | Source/code identity | Minimum faithful topology | Information gain over Hansen | Decision |
| --- | --- | --- | --- | --- | --- |
| Schmitt-Grohe and Uribe (2003) | stationarity devices; Tables 3/5 and Figures 1-4 across Models 1, 1a, 2, 3, 4, 5 | open NBER paper; pinned third-party Pfeifer code | six model variants; moments plus IRFs; Model 5 lacks unconditional moments | multi-model closure comparison | defer: strong but broader than old screen and code is not author code |
| Gali and Monacelli (2005) | small-open-economy policy regimes; Figure 1 and Tables 1-2 | open NBER working paper; pinned third-party Pfeifer code | four saved regimes (`OPTIMAL`, `DITR`, `CITR`, `PEG`) before aggregation | policy/welfare orchestration | defer: scientifically strong but minimum four-run surface is broad |
| Born and Pfeifer (2018/2020; corrigendum 2025) | first-order Calvo/Rotemberg wage mapping, welfare, and corrected composite target | public full working paper and supplement; dedicated author code; article-designated coauthor repository; exact pre/post-fix history | independent Table 2 formula check first; later eight-case composite-only Table 4 slice | new nominal mechanism, theorem/code mapping, order-2 welfare, and a published correction lifecycle | selected |

The selection does not say the other candidates are inferior science or
unreplicable. Born-Pfeifer provides the best joint information gain per bounded
pilot because it supports both an independent mathematical check and a later
same-code-object correction experiment.

## Source And Code Findings

- Dynare Working Paper 51 supplies a 35-page full technical source, including
  equations (2.14), (2.20)-(2.23), (3.5), and Table 2.
- The Cambridge supplement supplies expanded EHL/SGU algebra and welfare
  Appendix D.
- The 2025 corrigendum says the code switched the composite price/wage
  exponents and publishes corrected Tables 4-6.
- The article record names `JohannesPfeifer/DSGE_mod` as the replication-file
  repository.
- The pre-correction model at commit `05a8f0aa...` contains exactly the
  switched rule in corrigendum equation (5.6').
- Correction commit `ed412266...` swaps both strict and flexible composite
  rules, and the pinned current model contains the corrected rule.
- The full efficient runner has 24 non-Ramsey combinations. The later pilot
  will target only eight composite cases, subject to a separate plan and
  runtime permission.

No retrieved code was executed. Static alignment does not establish that the
current code reproduces the corrected table.

## Decision Table

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| select Born-Pfeifer | strongest joint source/code identity, mechanism diversity, falsifiable output, and bounded diagnostic | selection vetoes clear | final article differs from 2016 working paper; welfare runtime untested | source-led derivation and independent Table 2 mapping | replication success |
| narrow later runtime to Table 4 composite columns | exact correction object with invariant controls | full 24-run runner rejected as initial scope | eight-case cost/version behavior unknown | write runtime plan only after formula phase | full Tables 4-6 validity |
| defer SGU and Gali-Monacelli | both remain viable later targets | no truth/source veto | broader topology and third-party code | retain screening artifacts | scientific rejection |

## Post-Selection Red Team

Strongest alternative explanation: the known corrigendum makes Born-Pfeifer
look attractive because the answer is partly known. The repair is to make the
paper's Table 2 mapping, not the known code diff, the first promotion criterion.
The correction branch becomes a second falsifiable result only after the
mapping succeeds.

What would overturn the choice: technical reading shows that Table 2 cannot be
reconstructed from stated equations/defaults, the current/pre-fix files differ
materially beyond the isolated patch for the selected target, or the bounded
Table 4 cases cannot be separated from the full runner.

Weakest current evidence: depth-1 citation closure and complete welfare
derivation/code alignment remain unfinished. That is the active phase, not an
assumed fact.

## Handoff

Active plan:

`docs/plans/audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md`

Corpus:

`docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/`

Runtime, package installation, GPU use, long runs, publication, commit/push,
and product/scientific promotion remain outside this result.

