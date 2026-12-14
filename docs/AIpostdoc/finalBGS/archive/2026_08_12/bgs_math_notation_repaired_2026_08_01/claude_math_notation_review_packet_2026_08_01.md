# BGS mathematical and notation repair: read-only review packet

Status: `EXTERNAL_REVIEW_BLOCKED_FRESH_CODEX_REVIEW_COMPLETED`

The trusted Claude invocation was rejected by the environment's external-
disclosure policy because the packet contains private BGS report material.  No
retry or workaround was attempted.  A fresh internal Codex reviewer instead
read only the bounded passages listed below.  Its first pass returned
`VERDICT: REVISE` with three findings; after repair, its focused closure pass
returned `VERDICT: AGREE`.  This substitution does not clear the human-reader
boundary.

## Role

Codex is supervisor and executor.  Claude was the planned fresh read-only
reviewer; after the disclosure block, a separate fresh Codex instance applied
the same read-only scope.  The reviewer could not edit files, run experiments,
launch agents, or change repository state.

## Question

Do the listed repaired passages correctly and intelligibly resolve the
confirmed mathematical, timing, unit, derivation, and notation defects without
deleting technical content or introducing a new contradiction?

Findings must identify an exact file and line, state the claimed target, state
what the displayed derivation actually computes, and explain any mismatch.
Stylistic preference alone is not a blocking finding.

## Reader standard

The target is a technically serious chemist, physicist, or researcher without
prior DSGE knowledge. A passage should introduce the economic object and its
date/units, stage each nontrivial algebraic step, explain the physical or
economic meaning, and say why the result matters for the paper or code.

## Protected comparator

- PDF: `docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.pdf`
- SHA-256:
  `1569a934fb70c685bcb2c7cc037f756f0b2ea94eac07ed47f466223c49e0e91c`
- 507 pages, 207,976 extracted words, 1,076 labels, 1,090 displayed-math
  openings, 269 visual placements, and 54 graphics calls.

The comparator remains unchanged. The candidate is isolated at:

- source root:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.tex`
- source directory:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01/`
- PDF:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.pdf`
- PDF SHA-256:
  `ff6099b2a56526c4b22b58bf1acf287bdec08279673a94583bdff6835277035e`

## Review scope

Read only this packet and these ranges:

1. `parts_ii_iii_causal_reader_route.tex:112-140`
   - nominal coupon converted to real goods at its realization date;
2. `parts_ii_iii_causal_reader_route.tex:319-380`
   - bank-value conjecture, degree-one scaling, explicit recursive
     substitution, coefficient meanings, and failure case;
3. `chapter_8_appendix_family_derivations.tex:43-100`
   - local notation translations, utilization cost in both household budget
     and Lagrangian, and relation to the capital first-order condition;
4. `chapter_8_appendix_family_derivations.tex:238-256`
   - decimal liquidity share versus percentage-point observable;
5. `chapter_7_reader_route.tex:84-100`
   - quarterly model-unit federal-funds bridge versus later annualized
     observation;
6. `chapter_7_reader_route.tex:320-360`
   - BGS bank-value cross-reference and local `mu`/`lambda` translations;
7. `chapter_7_reader_route.tex:470-515`
   - first-use definitions for survival `theta`, liquidity persistence
     `rho_cbl`, and the liquidity fixed point;
8. `part_iv_candidate_and_evidence_route.tex:30-112`
   - product expansion for `Omega=M H`, including the steady-state `M`
     multiplier and sign branches;
9. `part_iv_candidate_and_evidence_route.tex:295-435`
   - long-bond level-to-linear derivation, `xi` translation, liquidity
     share/percentage conversion, C.76 trend-factor anchor, and fixed point;
10. `sme_scene_bank.tex:107-132` and `sme_scene_bank.tex:175-205`
    - concise linearity routing and promise inequality replacing an undefined
      carrying-capacity shortcut;
11. `sme_scene_obc.tex:139-195`,
    `parts_ii_iii_causal_reader_route.tex:1335-1515`, and
    `parts_ii_iii_causal_reader_route.tex:1845-1890`
    - separate teaching roles for the repeated numerical OBC example, local
      `phi`/`sigma` translations, and one strict/weak inequality convention;
12. `sme_scene_efficient_obc.tex:1-125`,
    `mathematical_teaching_bridge.tex:220-250`, and
    `bgs_mathematical_economic_teaching_reconstruction.tex:7230-7270`
    - `Omega` and `Psi` translations at the switch from banking/yields to OBC
      solution matrices;
13. `parts_v_vi_scientific_reader_route.tex:520-545`
    - numerical precision of the liquidity coefficient;
14. `concept_first_frontmatter.tex:210-242`
    - corrected two-period utility illustration.

Out of scope: re-reviewing the complete 511-page report, judging the empirical
evidence, selecting a unique BGS candidate economy, or certifying human-panel
readability.

## Mathematical source checks already performed

### Coupon date

The bond is bought at real price `q_t`, pays one nominal unit at `t+1`, and can
be resold at real price `q_{t+1}`. The nominal coupon therefore buys
`1/P_{t+1}` goods when received. This agrees with the later nominal price
`P_t q_t` and nominal-to-real return conversion.

### Bank-value linearity

For an atomistic bank, prices, returns, the aggregate state, and the augmented
discount factor are held fixed when its own portfolio positions vary. The
funding identity and next-period net-worth law are linear in private claims,
bonds, and internal funds. The passage now distinguishes degree-one scaling
from additivity and verifies the three-term value function by direct
substitution into the recursive value equation.

### Household utilization cost

The expanded household problem elsewhere already included
`-a(Z_t)K_{t-1}` and the capital condition contained the corresponding future
utilization cost. The compact budget and Lagrangian now contain the same term,
so the stated first-order condition follows from the stated problem.

### Product expansion

For `Omega_t=M_t H_t`,

```text
d Omega = H dM + M dH,
dH = theta[(1+mu) nu_n hat(nu_n) + nu_n mu hat(mu)].
```

Since `H dM = Omega hat(M)`, the second contribution retains the steady-state
factor `M`. No `M=1` normalization is imposed.

### Long-bond linearization

Starting from

```text
R^b_t = [xi + kappa_b Q^b_t] / Q^b_{t-1},
R^b_t = R^b(1+r^b_t),
Q^b_t = Q^b(1+q^b_t),
```

first-order expansion gives

```text
R^b Q^b (r^b_t+q^b_{t-1}) = kappa_b Q^b q^b_t,
R^b (r^b_t+q^b_{t-1}) = kappa_b q^b_t.
```

The steady-state price cancels because `q^b_t` is a proportional deviation.

### Liquidity trend factor

Appendix C.76 places the lagged funding saving
`(R^d_{t-1}-R^L_{t-1})L^q_{t-1}` inside the surviving-bank payoff. Survival
supplies `theta`; balanced-growth stationarization of the payoff bracket
supplies `gamma`.

## Build and preservation evidence

Command:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  bgs_math_notation_repaired_2026_08_01.tex
```

Run from `docs/AIpostdoc/finalBGS`; exit status 0. The final log contains no
undefined citations/references, duplicate labels, or overfull boxes.

The supervisor's final rendered check found and corrected a transcription
defect before independent review: the bond and internal-funds contributions in
the recursive bank-value substitution had lost the additive operator between
them. They now appear on separate additive lines in equation (4.39), so the
display computes the three contributions described in the surrounding prose.

Candidate comparison after the repair:

| Measure | Comparator | Candidate | Role |
| --- | ---: | ---: | --- |
| PDF pages | 507 | 511 | regression screen only |
| extracted words | 207,976 | 209,921 | regression screen only |
| labels | 1,076 | 1,077 | one added verification display |
| displayed-math openings | 1,090 | 1,091 | one added verification display |
| visual placements | 269 | 269 | content-preservation screen |
| graphics calls | 54 | 54 | content-preservation screen |

The candidate-specific page diagnostic covers all 511 pages at
`page_readability_diagnostic_2026_08_01.json`. Repaired pages and adjacent
pages were rendered and inspected at full-page resolution. The added
derivations fit the page, and no corrected passage has an empty body, detached
heading, clipped equation, or overfull line. These checks do not establish
reader acceptance.

## Fresh Codex review result

The first bounded pass found:

1. two summaries still blurred degree-one homogeneity with additive linearity
   and cited the conjecture rather than the recursive verification;
2. a teaching calculation moved from `theta=0.20` to `theta=0.80` without
   declaring the second arithmetic illustration's new parameter; and
3. two liquidity fixed-point formulas divided by their denominator without
   stating either the nonzero requirement or the stronger bounded-forward-
   value stability condition.

The candidate now distinguishes homogeneity from recursive additivity and
cites `eq:reader-p23-linear-value-verification`, explicitly resets the second
illustration to `theta=0.80`, and states both
`1-beta theta rho_cbl(1+mu) != 0` and the stronger stability condition
`beta theta rho_cbl(1+mu) < 1` before each division.  The focused closure pass
reported no remaining finding in these three locations and ended
`VERDICT: AGREE`.

## Pass criteria

Return `VERDICT: AGREE` only if all of the following hold:

- the coupon date and real-unit conversion are internally coherent;
- the value-function passage no longer infers additivity from homogeneity
  alone and its recursive substitution is valid under its stated atomistic-
  bank assumptions;
- the compact household problem is consistent with its capital first-order
  condition;
- the `Omega=M H` product expansion retains every required steady-state factor;
- the long-bond linearization uses consistent level/proportional units;
- liquidity level, share, percentage-point, persistence, and trend-factor
  meanings are explicit and coherent;
- lower-bound equality has one stated convention;
- symbol reuse is translated locally before it can mislead the reader;
- no listed repair introduces a material mathematical contradiction or a new
  unexplained jump.

Return `VERDICT: REVISE` for any concrete mathematical error, missing required
assumption, unit/timing inconsistency, invalid derivation step, or local
exposition gap that would still force a technically trained reader to supply a
nontrivial missing step.

## Known limits and nonclaims

Even if this review agrees, do not conclude:

- that the complete report meets the teaching standard;
- that a human committee reader accepts it;
- that one candidate BGS economy is uniquely correct;
- that the empirical or computational conclusions are independently verified;
- that a language-model review establishes mathematical truth.

The maximum conclusion is that these bounded repairs contain no concrete
remaining blocker found by the reviewer. The candidate remains
`candidate_built_human_reader_pending`.

## Requested verdict

Findings first, ordered by severity. End with exactly one of:

```text
VERDICT: AGREE
```

```text
VERDICT: REVISE
```
