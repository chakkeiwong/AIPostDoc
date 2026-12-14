# D142 First Block Close Record: Human Derivation Monograph Repair

Date: 2026-06-28

## Verdict

```text
D142_CORRECT_MONOGRAPH_GENRE_SEED_COMPILED
NOT_FINAL_200_PAGE_MONOGRAPH_YET
D141_DEMOTED_TO_INTERNAL_EVIDENCE_SIDECAR
```

## What Changed

The D141 evidence dossier target-class error was corrected. D141 is now
recorded as an internal evidence sidecar only, not as the final human-readable
BGS report.

The D142 monograph was seeded from the existing 85-page source-led derivation
document, not from the D141 artifact/governance packet. The TeX body was
retitled as a derivation monograph and expanded with a new reader-facing
chapter:

```text
Scientific Cross-Checks And Current Verdict
```

That chapter explains the current pydsge-Dynare same-surface likelihood
bridge, public author-output counterfactual reproduction, active-liquidity
model-design boundary, and balanced scientific verdict in prose and equations.

## Build And Checks

| check | result |
| --- | --- |
| PDF build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` exited 0 |
| PDF pages | 90 |
| text extraction | `pdftotext` completed |
| governance/artifact leakage scan | no matches for `D141`, `D142`, `governance`, `artifact inventory`, `file path`, `close record`, `evidence contract`, `plan authority`, `phase result`, `validation table`, `package-local`, `docs/`, or `bgs_d` in rendered text |
| log hard errors | none |
| remaining warnings | two small overfull hboxes and two hyperref math-title warnings, inherited/nonfatal |

## Current Human-Readable Artifact

```text
docs/AIpostdoc/thesis_snapshots/bgs_d142_final_human_derivation_monograph_2026_06_28/
  bgs_final_human_derivation_monograph_d142.tex
  bgs_final_human_derivation_monograph_d142.pdf
  pdf_text_extract.txt
```

## Remaining Gap To Mature Target

The artifact is now the correct genre, but it is not yet the final mature
monograph. It is 90 pages against the 150-250 page target.

The next page-producing work should expand the same TeX/PDF body, not create
another evidence packet:

1. Expand BGS Appendix C.1-C.21 household and level setup.
2. Expand BGS Appendix C.22-C.38 bank-level derivation row by row.
3. Expand C.52-C.96 linearization derivations with source-equation coverage.
4. Add a full equation-by-equation ambiguity chapter for C.75, C.77, C.59,
   C.62, C.79, liquidity measurement, and post-C.96 full-system witnesses.
5. Add a notation appendix and equation index for human readers.
6. Reread the rendered PDF as a first-year PhD reader, skeptical PI, and
   implementation-minded model builder, then patch the same TeX.

## Nonclaims

No unique BGS truth, source YAML/data/model edit, new runtime result, full
active-liquidity repair, independent Dynare counterfactual replication,
published-paper-error accusation, or final 200-page monograph completion is
claimed.

## Five-Hour Continuation Checkpoint

Date/time: 2026-06-28 21:43 HKT

Verdict:

```text
D142_CONTINUATION_MONOGRAPH_BODY_EXPANDED
PDF_REBUILT_WITH_CLEAN_INTERNAL_LEAKAGE_SCAN
STILL_NOT_FINAL_150_250_PAGE_MONOGRAPH
```

Reader-facing body changes in the same TeX/PDF:

- Added a source-order reconstruction of BGS Appendix C.1-C.2, including
  household utility, budget, Euler equation, labor/efficient-wage bridge,
  direct holdings, intermediate-goods firms, capital producers, price setting,
  and wage setting.
- Added a source-order C.44-C.51 fiscal, resource, and asset-clearing ladder
  so that government spending, tax feedback, long-bond returns, government
  budget, resource constraint, and capital/bond clearing are visible before
  the later linear rows.
- Expanded the C.69-C.77 financial linearization ladder, including capital
  and bond shadow FOCs, incentive-constraint linearization, C.75 SDF
  sign/timing branch, C.76 net-worth decomposition, and C.77 new-bank
  bank-held-versus-total-asset branch.
- Added a reader-facing notation/equation guide with core household/macro
  objects, capital/production/return objects, bank/shadow-value objects,
  policy/QE/liquidity/observable objects, live ambiguity map, and equation
  family map.

Build and rendered checks:

| check | result |
| --- | --- |
| PDF build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` exited 0 |
| PDF pages | 109 |
| text extraction | `pdftotext` completed |
| rendered leakage scan | no matches for `D141`, `D142`, `governance`, `artifact inventory`, `file path`, `close record`, `evidence contract`, `package-local`, or `docs/` |
| hard LaTeX errors | none |
| unresolved references | none |
| remaining warnings | three small overfull hboxes and inherited hyperref title warnings, nonfatal |

Current artifact:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d142_final_human_derivation_monograph_2026_06_28/
  bgs_final_human_derivation_monograph_d142.pdf
```

Remaining gap:

The continuation produced real body growth from the 90-page first D142 PDF to
109 pages, but it remains short of the mature target. The next productive
body work is same-artifact expansion, not a new packet:

1. Expand the GK2013 and SW chapters toward source-surpassing density, with
   hidden FOCs and equation-by-equation predecessor comparison.
2. Expand BGS C.22-C.38 bank-level derivation further, especially the
   liquidity shadow value and old/new banker recursion.
3. Add a full row-by-row C.86-C.96 shock/process and post-C.96 full-system
   witness chapter.
4. Add implementation-facing appendices only as readable mathematical
   mappings, not file lists or artifact inventories.

## Five-Hour Continuation Checkpoint 2

Date/time: 2026-06-28 22:02 HKT

Verdict:

```text
D142_MONOGRAPH_SOURCE_LED_EXPANSION_REBUILT_AT_120_PAGES
PDF_REBUILT_WITH_CLEAN_INTERNAL_LEAKAGE_SCAN
STILL_NOT_FINAL_150_250_PAGE_MONOGRAPH
```

Reader-facing body changes in the same TeX/PDF:

- Expanded the BGS C.38 liquidity-shadow derivation from the reduced banker
  value and Bellman equation, including funding-spread, continuation-value,
  sign, zero-steady-state, measurement-bridge, and limiting-case checks.
- Added a level-bank leverage-surface subsection that derives the BGS
  constrained bank asset-capacity surface and shows how it nests GK2013.
- Expanded C.86-C.96 into a state-role map, tying each shock/process row to
  its receiving equilibrium equations.
- Expanded the post-C.96 full-system witness discussion: flex block/output
  gap, premia, leverage, balance-sheet aggregate, observables, and
  steady-state normalizations.
- Expanded the GK2013 LSAP mechanism with marginal private-security versus
  government-bond purchase comparisons and a direct GK-to-BGS QE notation
  bridge.
- Added the SW/BGS risk-premium and deposit-wedge units section, including
  paper-units versus code-units conversion and why the wedge reaches bank
  funding rows.

Build and rendered checks:

| check | result |
| --- | --- |
| PDF build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` exited 0 |
| PDF pages | 120 |
| text extraction | `pdftotext` completed |
| rendered leakage scan | no matches for `D141`, `D142`, `governance`, `artifact inventory`, `file path`, `close record`, `evidence contract`, `package-local`, or `docs/` |
| hard LaTeX errors | none |
| unresolved references | none |
| remaining warnings | small overfull hboxes and inherited hyperref math-title warnings, nonfatal |

Current artifact:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d142_final_human_derivation_monograph_2026_06_28/
  bgs_final_human_derivation_monograph_d142.pdf
```

Remaining gap:

The document has grown from 90 to 120 pages during the D142 continuation, but
it remains short of the mature 150-250 page self-contained monograph target.
The next productive body work remains same-artifact expansion:

1. Expand the SW price/wage and investment/q derivations toward source-
   surpassing detail.
2. Expand the BGS C.22-C.38 level bank block further around old/new banker
   recursion and liquidity.
3. Add a readable mathematical equation-to-code appendix that maps equations
   to model objects without listing artifact paths.
4. Add a fuller human scientific verdict chapter only after the derivation
   and equation-to-code mapping are strong enough.
