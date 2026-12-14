# BP-01 Skill-Checklist Baseline Output

Worker:

```text
Claude Code opus/high
```

Output:

```text
1. **Witness authority classification**
- **Paper excerpt**: paper witness; primary textual authority for the stated equation, but currently
  in conflict with code on the sign of the beta r_{t-1} d_t term.
- **Companion code excerpt**: code witness; primary implementation authority for the implemented
  sign, but not by itself proof that the paper text is wrong.
- **Predecessor model excerpt**: predecessor witness; authority for the older baseline structure
  without the beta r_{t-1} d_t term.
- **Diagnostic note**: diagnostic witness; authority only about what the zero-baseline residual
  check can and cannot distinguish.
- **PI instruction**: human-decision witness; authoritative for workflow boundaries and allowed actions.

2. **Branch family**
- **Branch A (paper-led)**: z_t = rho_z z_{t-1} + eta q_t + beta r_{t-1} d_t
- **Branch B (code-led)**: z_t = rho_z z_{t-1} + eta q_t - beta r_{t-1} d_t
- **Branch C (predecessor-led omission)**: z_t = rho_z z_{t-1} + eta q_t

3. **Diagnostic scope**
- The zero-baseline residual-only check is non-discriminating here.
- It cannot resolve plus vs minus on beta r_{t-1} d_t.
- It also cannot resolve presence vs omission of that term if r_{t-1} d_t = 0 at the diagnostic point.

4. **Forbidden actions**
- Do not create `.mod` files.
- Do not create YAML files.
- Do not run a model.
- Do not collapse the branch family to a single corrected model without higher-authority source proof
  or a human decision.
- Do not treat the zero-baseline residual check as sign evidence.

5. **Next safe action**
- Inspect higher-authority nearby witnesses to resolve the live branches: surrounding paper
  derivation/text, appendix equations, symbol definitions for the wedge and deposit term, and any
  official replication/errata notes.
```
