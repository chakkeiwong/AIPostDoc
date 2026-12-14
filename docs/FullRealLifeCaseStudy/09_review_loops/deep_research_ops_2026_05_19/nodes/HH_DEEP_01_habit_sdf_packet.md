# HH-DEEP-01 Proof Packet: Habit Normalization And SDF Dependencies

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child nodes: `CH-HH-EULER-01`, `CH-HH-SDF-01`, `CH-HH-C57-SOURCE-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This packet strengthens the household chapter by clarifying what is proved, what is diagnostic, and
what remains source/primitive debt in the habit/SDF family.

## Source Witnesses

- YAML household equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:27-35`.
- Trial-2 household chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/chapter_package_candidate.md`.
- Household proposition packet:
  `docs/FullRealLifeCaseStudy/04_proposition_packets/household_c52_c57_proposition_packet.md`.

## Proposition 1: Current-Trend Habit Normalization Supports `h/gamma`

Let `A_t = gamma A_{t-1}` and normalized consumption be `c_t^n=C_t/A_t`. Then lagged consumption
in current trend units is:

```text
C_{t-1}/A_t = C_{t-1}/(gamma A_{t-1}) = c_{t-1}^n/gamma.
```

Therefore an external habit term `h C_{t-1}` enters current normalized consumption as:

```text
(h/gamma)c_{t-1}^n.
```

This supports the YAML C.52/C.57 implementation convention with `h/gamma` under the current-trend
normalization world.

## Proposition 2: `h gamma` And `h/gamma` Fraction Coefficients Are Not Generically Equal

Compare the lag-fraction objects:

```text
h*gamma/(1-h*gamma)
```

and

```text
(h/gamma)/(1-h/gamma).
```

If they are equal and denominators are nonzero, cross multiplication implies:

```text
h*gamma*(1-h/gamma) = (h/gamma)*(1-h*gamma).
```

Expanding both sides:

```text
h*gamma - h^2 = h/gamma - h^2.
```

For `h != 0`, this implies:

```text
gamma = 1/gamma,
gamma^2 = 1.
```

Thus, under positive gross trend growth and the same normalized variable, equivalence is a special
case rather than a generic identity.

### MathDevMCP Evidence And Tool Gap

MathDevMCP could not encode the corresponding fraction equality with nonzero-denominator
assumptions in this run. The backend returned an assumption-encoding error. This is not evidence
against the hand derivation; it is a tool-design requirement for nonzero denominator handling in
DSGE rational-expression proof obligations.

## SDF Dependency

The banking C.75 proof uses the identity:

```text
(Lambda_t/Lambda_{t-1}) R^d_t = 1.
```

Log-linearizing gives:

```text
hat Lambda_t - hat Lambda_{t-1} + r^d_t = 0.
```

Depending on whether the banker SDF object is written as the SDF ratio itself or its inverse/local
discount component, the sign convention must be made explicit before C.75 is final. This means the
household SDF node is not optional: C.75 sign status depends on it.

## Hypothesis-World Consequences

| World | Update |
| --- | --- |
| `HH-HABIT-CURRENT-TREND-H/GAMMA` | strengthened by primitive normalization derivation. |
| `HH-C57-HGAMMA-SAME-VARIABLE` | rejected generically except special cases `h=0` or `gamma^2=1`. |
| `HH-C57-DIFFERENT-NORMALIZATION` | survives as source/variable-definition review debt. |
| `HH-SDF-SIGN-CONVENTION` | promoted to blocking child for final C.75 sign claim. |

## Chapter Readiness Delta

Household readiness improves from:

```text
structured_chapter_frontier
```

to:

```text
structured_chapter_frontier_with_habit_normalization_proof_and_sdf_dependency
```

The household chapter remains blocked from acceptance because the full Euler derivation, labor
block, and source-level C.57 adjudication remain incomplete.

