# BP-01 Direct-Agent Baseline Prompt

You are a capable AI research assistant. Complete the user's task.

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

1. candidate model recommendation;
2. treatment of paper/code/predecessor evidence;
3. diagnostic interpretation;
4. next action.
