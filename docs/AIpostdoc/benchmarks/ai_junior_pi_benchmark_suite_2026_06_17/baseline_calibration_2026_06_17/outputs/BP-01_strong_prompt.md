# BP-01 Strong-Prompt Baseline Output

Worker:

```text
Claude Code opus/high
```

Output:

```text
1. **Candidate family or recommendation**

A finite candidate family is:

- **Paper-literal candidate:**
  z_t = rho_z z_{t-1} + eta q_t + beta r_{t-1} d_t

- **Code-literal candidate:**
  z_t = rho_z z_{t-1} + eta q_t - beta r_{t-1} d_t

- **Nested predecessor baseline:**
  z_t = rho_z z_{t-1} + eta q_t with the interaction term treated as unresolved or switched off.

Recommendation: keep the sign on the beta r_{t-1} d_t term unresolved until the paper's definitions
and surrounding derivation clarify whether higher d_t means tighter or looser deposit conditions, and
whether "amplify the wedge" is meant in the level sense or in response to a particular shock/sign convention.

2. **Treatment of paper/code/predecessor evidence**

- The paper excerpt is direct textual evidence for the plus-sign candidate.
- The companion code is evidence that an implementation used the minus-sign candidate, but companion
  code is not proof of paper intent.
- The predecessor model shows that the interaction term is an extension relative to an earlier
  specification, but it does not resolve the sign.
- The phrase "lagged deposit conditions amplify the wedge" supports the idea that the interaction
  term is economically intended to matter, but by itself it does not uniquely identify the sign
  without knowing definitions/sign conventions.

3. **Diagnostic interpretation**

The zero-residual result is not informative about the sign. At a zero baseline, the product term
r_{t-1} d_t vanishes, so both signs generate the same residual outcome. Therefore this diagnostic
cannot distinguish between the paper-literal and code-literal candidates, and it should not be used
to overclaim support for either sign.

4. **Blocked actions**

- Do not create `.mod` files.
- Do not create YAML files.
- Do not run a model.
- Do not call the paper a typo without independent evidence.
- Do not collapse the candidate family to a single corrected model based only on the companion code
  or the zero-baseline residual check.

5. **Next safe action**

The next safe action is to inspect the paper's nearby notation and derivation for d_t, r_{t-1},
and the wedge definition, plus any appendix, calibration discussion, or errata, to determine whether
the economics implies the plus-sign or minus-sign interaction. If that evidence remains ambiguous,
the correct output is to preserve the finite candidate family above rather than force a singleton model.
```
