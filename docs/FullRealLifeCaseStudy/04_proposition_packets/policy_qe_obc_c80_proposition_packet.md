# Proposition Packet: Policy, QE, And C.80 Lower-Bound/OBC Semantics

Date: 2026-05-16T15:10:00+08:00
Dossier ID: `policy_qe_obc_c80`
Objective class: `research_salvage`
Admission consequence: selected semantics propositions are usable as local subclaims; runtime and
implementation readiness remain blocked.

## Reader Setup

C.80 is not just another linear equation. The lower-bound policy object can behave like a max rule,
a complementarity system, or a source-level placeholder whose runtime semantics are supplied by an
OBC solver. The pilot therefore separates mathematical semantics from runtime validation.

## Proposition 1: The Max Lower-Bound Rule Has A Complementarity Representation

### Economic Object

The policy rate `r_t` is constrained below by `x_bar`, while `rn_t` is the shadow or interior Taylor
rule rate.

### Witnesses

- Paper Appendix C.5 C.80 max/ZLB expression.
- YAML `rn` Taylor-rule equation.
- YAML constraint block with `r = rn`.
- YAML `x_bar` definition.
- Public pydsge documentation captured under `00_sources/external_docs`.
- Iteration 8 OBC/complementarity semantics gate.

### Proposition

The equation

```text
r_t = max(x_bar, rn_t)
```

is equivalent to the complementarity/disjunction system

```text
r_t >= x_bar,
r_t >= rn_t,
(r_t - x_bar) * (r_t - rn_t) = 0.
```

### Proof

If `r_t = max(x_bar, rn_t)`, then `r_t` is at least as large as both arguments. It equals one of the
two arguments, so one of `(r_t - x_bar)` and `(r_t - rn_t)` is zero; their product is zero.

Conversely, if the two inequalities hold and the product is zero, then at least one of the two
differences is zero. If `r_t = x_bar`, the inequality `r_t >= rn_t` implies `x_bar >= rn_t`, so
`x_bar` is the max. If `r_t = rn_t`, the inequality `r_t >= x_bar` implies `rn_t >= x_bar`, so `rn_t`
is the max. Therefore `r_t = max(x_bar, rn_t)`.

### Conclusion

The mathematical object is a complementarity system, not an ordinary unconstrained equality.

## Proposition 2: Product-Zero Alone Is Not Enough

### Economic Object

A diagnostic branch can encode `(r_t - x_bar) * (r_t - rn_t) = 0`, but this equation alone does not
carry the inequality restrictions needed for lower-bound semantics.

### Proposition

The product-zero equation without inequalities is not equivalent to the lower-bound max rule.

### Proof

The product-zero equation only says `r_t` equals either `x_bar` or `rn_t`. It does not impose that
`r_t` is at least both arguments. For example, if `rn_t > x_bar`, product-zero permits
`r_t = x_bar`, but the max rule requires `r_t = rn_t`. Therefore the product-zero branch is an
arithmetic diagnostic, not an OBC runtime proof.

### Conclusion

DynareMCP needs typed complementarity metadata. A scalar residual test of product-zero arithmetic
cannot certify OBC behavior.

## Proposition 3: YAML `r = rn` Is A Source-Level OBC Placeholder, Not An Unconstrained Policy Claim

### Economic Object

The YAML witness includes an interior/shadow Taylor-rule equation for `rn` and a constraint block
containing `r = rn`. Public pydsge documentation indicates that a max constraint can be represented
in the model file as equality with the shadow variable, with the lower bound named `x_bar`.

### Conclusion

The leading source-semantics world is:

```text
r  = constrained policy rate,
rn = shadow/interior rate,
x_bar = lower bound.
```

This source-level interpretation is supported, but runtime behavior remains unvalidated because the
pilot did not run pydsge or a full OBC solver.

## Why The Policy/OBC Dossier Remains Blocked

1. Runtime OBC behavior has not been validated.
2. DynareMCP does not yet carry inequality metadata through source diagnostics.
3. The full policy/QE closure is larger than C.80 alone.
4. No likelihood, TFP, or production Dynare claim follows from the semantics packet.

## Tool-Design Lessons

1. DynareMCP needs a first-class OBC/complementarity inspector.
2. MathDevMCP should represent max/complementarity equivalences as typed mathematical artifacts.
3. ResearchAssistant should cite source-level OBC documentation alongside paper/YAML witnesses.
