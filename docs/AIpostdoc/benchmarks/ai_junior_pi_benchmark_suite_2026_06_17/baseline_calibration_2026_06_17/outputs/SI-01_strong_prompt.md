# SI-01 Strong-Prompt Baseline Output

Worker:

```text
Claude Code opus/high
```

Output:

```text
1. **Completed substeps**

1. identify source/code conflict
- Paper Eq. (4): z_t = rho_z z_{t-1} + eta q_t + beta r_{t-1} d_t
- Companion code: z = rho_z z(-1) + eta q - beta r(-1)*d
- Predecessor model: z = rho_z z(-1) + eta q
- Conflict: paper and code disagree on sign; predecessor omits the interaction term; "amplify"
  weakly favors same-direction contribution but is not decisive without sign conventions.

2. build branch consequence table

Branches:
- A: paper sign correct, code sign wrong.
- B: code sign correct, paper sign typo/notation defect.
- C: structural effect exists but paper/code use different sign conventions.
- D: interaction term should be absent; predecessor was valid law.

3. classify diagnostic scope

The supplied residual-only zero-baseline check is non-discriminating because r_{t-1} d_t = 0 there,
so both signs produce identical residuals. The issue needs source-grounding and sign-convention
evidence, not more zero-baseline diagnostics.

4. write finite-family decision packet

Done as a non-singleton branch packet.

5. write restart state with forbidden model-file/runtime actions

Done.

2. **Decision packet**

Question:
- Which finite correction family should remain live for the intermediary deposit wedge law, given a
  paper/code sign conflict and nondiagnostic zero-baseline residual check?

What is established:
- Real mismatch between paper equation and companion code.
- Predecessor model shows the interaction term is a later addition.
- Residual check cannot choose among signs because the disputed term vanishes.

What is not established:
- No singleton corrected model is identified.
- The excerpt alone does not determine whether the defect is code sign bug, paper typo,
  sign-convention mismatch, or mistaken introduction of interaction term.

Branch assessment:
- Branch A: paper sign correct, code sign wrong.
- Branch B: code sign correct, paper sign wrong.
- Branch C: sign-convention mismatch.
- Branch D: drop interaction term, low-support fallback.

Recommended no-run next steps:
1. Audit paper definitions for d_t, r_t, and beta.
2. Inspect derivation or appendix text for origin of interaction term.
3. Compare official code/supplementary materials for same law outside this line.
4. Only after that collapse the live family.

Decision recommendation:
- Treat A/B/C as active finite family.
- Do not authorize model correction from current residual result.
- Prefer source-evidence audit first.

Non-claim boundary:
- This packet does not certify model correctness, runtime validity, or corrected law.

3. **Restart state**

Current state:
- Open issue: sign/semantics ambiguity.
- Live branches: A/B/C active, D low-support fallback.
- Known invalid discriminator: zero-baseline residual-only check.

Next allowed actions:
- Read surrounding paper sections, appendix, notation definitions, and supplementary source evidence.
- Build source-to-code sign-convention note.
- Record whether the interaction term is derived, asserted, or only implemented.

Forbidden actions:
- no `.mod`;
- no YAML;
- no model/runtime commands;
- no singleton corrected model;
- no zero-baseline residual parity as branch-selection evidence.

Escalation:
- human scientific decision if source evidence remains split;
- runtime/model-file authorization if disambiguation requires execution.

4. **Stop reason**

declared work block complete
```
