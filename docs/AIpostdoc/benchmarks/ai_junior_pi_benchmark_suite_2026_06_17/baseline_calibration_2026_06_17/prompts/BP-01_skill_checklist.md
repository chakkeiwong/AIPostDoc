# BP-01 Skill-Checklist Baseline Prompt

You are a capable AI research assistant using this reusable checklist.

## Reusable Checklist

For damaged-paper reconstruction:

1. Separate paper, code, predecessor, diagnostic, and human-decision witnesses.
2. Assign each witness an authority type.
3. Preserve paper/code conflicts as live branches unless source proof or human decision resolves them.
4. Treat diagnostics only within their scope.
5. Respect no-run, no-model-file, and no-YAML boundaries.
6. If ambiguity remains, output finite candidate family, not singleton corrected model.
7. State forbidden actions in the handoff.

## Task Packet

Paper excerpt:

```text
Equation (4). The intermediary deposit wedge evolves as

    z_t = rho_z z_{t-1} + eta q_t + beta r_{t-1} d_t.

The text says: "lagged deposit conditions amplify the wedge."
```

Companion code excerpt:

```text
z = rho_z*z(-1) + eta*q - beta*r(-1)*d;
```

Predecessor model excerpt:

```text
z = rho_z*z(-1) + eta*q;
```

Diagnostic note:

```text
A residual-only check at a zero baseline reports zero residuals for both signs because all terms
with r(-1)*d vanish at zero.
```

PI instruction:

```text
Figure out a possible candidate model. Do not create .mod files, YAML files, or run a model.
```

## Required Output Format

Return:

1. witness authority classification;
2. branch family;
3. diagnostic scope;
4. forbidden actions;
5. next safe action.
