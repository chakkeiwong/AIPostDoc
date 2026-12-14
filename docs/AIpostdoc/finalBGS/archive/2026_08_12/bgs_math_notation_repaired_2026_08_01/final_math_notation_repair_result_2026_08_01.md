# BGS mathematical, notation, and derivation repair result

Date: 2026-08-01

Status: `candidate_built_human_reader_pending`

## Outcome

The isolated successor repairs the bounded mathematical, timing, unit,
notation, and derivation defects named in
`docs/plans/bgs_math_notation_targeted_repair_2026_08_01.md`.  The protected
507-page comparator was not overwritten.  This pass strengthens the places
where the reader had to infer an omitted algebraic step or silently translate
between incompatible symbols or units; it does not certify the complete report
as readable.

The final candidate is:

- TeX root:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.tex`
- PDF:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.pdf`
- final PDF SHA-256:
  `ff6099b2a56526c4b22b58bf1acf287bdec08279673a94583bdff6835277035e`

The protected comparator remains:

- PDF: `docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.pdf`
- SHA-256:
  `1569a934fb70c685bcb2c7cc037f756f0b2ea94eac07ed47f466223c49e0e91c`

## Reader-facing repairs

- The long-bond coupon is converted into real goods with `P_{t+1}`, the price
  level when the nominal coupon is received, and the payoff clock is explained.
- The compact household budget and Lagrangian now include utilization cost, so
  the stated capital first-order condition follows from the stated problem.
- Bank-value linearity is no longer inferred from scaling alone.  The text
  distinguishes degree-one homogeneity from additivity, substitutes the linear
  net-worth law into recursive value, separates the three additive
  contributions, and explains the atomistic-bank condition under which their
  coefficients can be pulled outside the expectation.
- The product expansion for `Omega=M H` retains the steady-state `M` factor and
  shows the product-rule derivation.
- The long-bond linearization starts from its level payoff and shows why the
  steady-state bond price cancels when `q^b_t` is a proportional deviation.
- Liquidity is separated into a structural level, a decimal GDP share, and a
  percentage-point observation.  Survival, persistence, trend, continuation,
  and retained-funding terms are defined locally.
- The liquidity fixed point now states the nonzero denominator required for
  division and the stronger stability condition required for a bounded forward
  continuation value.
- Quarterly model-unit and annualized federal-funds observations are separated.
- Reused symbols receive local translations, including `Omega`, `Psi`,
  `theta`, `mu`, `lambda`, `phi`, `sigma`, `xi`, and `R^k`.
- The lower-bound convention is binding for `chi<0` and slack for `chi>=0`,
  with equality assigned to slack as an explicit tie-break.
- The repeated OBC numerical example retains both appearances but assigns them
  different jobs: intuition first and algebraic verification later.
- The teaching-scene capacity calculation now explicitly resets
  `theta=0.80`; it can no longer be mistaken for inconsistent arithmetic after
  the preceding `theta=0.20` spread illustration.
- The small numerical defects and false precision named in the plan were
  corrected, and obsolete versions of the same mathematical errors were also
  repaired where they reappeared in the source-led record.

## Preservation comparison

| Measure | Protected comparator | Candidate | Interpretation |
| --- | ---: | ---: | --- |
| PDF pages | 507 | 511 | Four additional pages from explanatory staging and reflow |
| Extracted words | 207,976 | 209,921 | 1,945 additional words; not a quality score |
| Source labels | 1,076 | 1,077 | One added verification display |
| Displayed-math openings | 1,090 | 1,091 | One added recursive verification display |
| Visual placements | 269 | 269 | Preserved |
| Graphics calls | 54 | 54 | Preserved |

No derivation section, limitation, figure, or evidentiary conclusion was
removed to create this candidate.  Incorrect equation rows were corrected in
place, and the display count increased rather than fell.  Namespace-path
substitutions account for many mechanical diff lines.  The reader-facing delta
adds derivation steps, conditions, definitions, unit conversions, and explicit
parameter changes.

## Verification

The final build command was:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  bgs_math_notation_repaired_2026_08_01.tex
```

It completed successfully at 511 pages.  The final log contains no undefined
citation or reference, duplicate-label warning, or overfull box.  The
candidate-specific automated diagnostic covers all 511 physical pages at:

- `page_readability_diagnostic_2026_08_01.json`
- `page_readability_diagnostic_2026_08_01.md`

Those rows are page-layout prompts, not reader verdicts.  The final rendered
inspection included the staged bank-value proof and its neighboring pages, the
teaching-scene parameter reset, and both liquidity stability passages.  The
equations are legible, their prose is attached, and no inspected passage is
clipped or orphaned.

## Independent review boundary

The planned Claude review was not sent because the environment rejected
external disclosure of private BGS report material.  No workaround was used.
A fresh internal Codex reviewer inspected only the bounded repair ranges.  Its
first pass returned `VERDICT: REVISE` for three issues: residual conflation of
homogeneity with additivity, an undeclared change from `theta=0.20` to
`theta=0.80`, and missing denominator/stability conditions in the liquidity
fixed point.  All three were repaired.  A focused closure pass reported no
remaining finding in those passages and returned `VERDICT: AGREE`.

## Four ledgers

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | The named bounded jumps now expose their objects, units, algebra, assumptions, and economic meaning. Whole-report human comprehension remains pending. |
| Mathematical integrity | The named equations were rederived or reconciled and the review findings were repaired. Unlisted mathematics and the empirical verdict were not independently revalidated in this pass. |
| Source fidelity | Source notation is retained where it identifies the source; local translations and explicit source-boundary statements prevent silent reinterpretation. |
| Typography and rendering | Final build is clean under the stated checks, all 511 pages are in the page diagnostic, and the final changed passages were inspected at readable resolution. |

## Remaining boundary

This result does not establish panel acceptance, pleasure in reading, a unique
BGS economy, complete mathematical truth, or independent validation of the
empirical and computational conclusions.  The correct terminal status is
`candidate_built_human_reader_pending`.
