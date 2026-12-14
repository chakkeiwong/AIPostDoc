# Proposition Packet: Banking And Intermediary Block

Date: 2026-05-16T15:02:00+08:00
Dossier ID: `banking_c71_c75_c76_c77`
Objective class: `research_salvage`
Admission consequence: selected propositions are usable as subclaims; the full banking chapter
remains `blocked_pending_derivation` and `blocked_docket_only`.

## Reader Setup

The banking block is the key candidate mechanism in the BGS pilot. The economic intuition is that QE
can work through intermediary balance sheets, asset returns, and spreads. The forensic problem is
that the paper, YAML, and extracted equations do not initially line up cleanly. Phase 10a therefore
treats the paper, YAML, rendered page images, diagnostic `.mod` files, and related literature as
witnesses rather than authorities.

The propositions below are not a corrected banking model. They are local mathematical artifacts
that rank candidate worlds and tell us which branch choices deserve further work.

## Proposition 1: Deposit-Return Identity Implies The C.75 Negative Sign World

### Economic Object

C.75 is part of the banker stochastic discount factor. The disputed term is the contribution of the
lagged household deposit return.

### Witnesses

- Paper text around the banker SDF uses the identity `Lambda_t/Lambda_{t-1} * R^d_t = 1`.
- The extracted paper-side C.75 witness appears to contain a positive deposit-return term.
- YAML line 64 contains a negative deposit-return term:
  `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)`.
- Phase 3d showed that the same-sign paper/YAML mapping differs by `2*OM*rd`.

### Assumptions

1. `R^d_t` is a gross deposit return.
2. `r^d_t` denotes the first-order log deviation of `R^d_t`.
3. `X_t = Lambda_t/Lambda_{t-1}` is the household SDF component entering the banker SDF.
4. The banker-survival/value component linearizes to
   `theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t)` under the local witness convention.

### Proposition

Under the assumptions above, the household SDF component in C.75 contributes

```text
- OM * rd_{t-1}
```

not

```text
+ OM * rd_{t-1}.
```

### Proof

From the paper-side primitive identity,

```text
X_t R^d_t = 1.
```

Take first-order log deviations around the steady state. The log deviation of a product is the sum
of log deviations, and the log deviation of the constant one is zero:

```text
hat X_t + r^d_t = 0.
```

Therefore

```text
hat X_t = - r^d_t.
```

Multiplying by the steady-state scale `OM` gives the local SDF contribution:

```text
OM * hat X_t = - OM * r^d_t.
```

Adding the banker-survival/value contribution yields

```text
OM * omeg_t =
  - OM * rd_{t-1}
  + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

This is exactly the YAML-minus sign world under the local symbol mapping. The plus-sign world differs
from the derived expression by `2*OM*rd`.

### Conclusion

The YAML-minus C.75 branch is the dominant primitive branch. The paper-plus witness remains review
debt because it may still be a page-crop/transcription issue, a notation convention not yet found,
or a real paper typo. This proposition does not by itself prove a paper error.

## Proposition 2: The Apparent C.76 Gamma-Theta Conflict Is A Text-Extraction Artifact For The Tested Leading Factor

### Economic Object

C.76 is the old-banker net-worth law. Earlier text extraction suggested a leading `gamma*theta`
factor, which conflicted with YAML line 66. Rendered page review later showed the factor as
`theta/gamma`.

### Witnesses

- Rendered PDF page 57: visual review shows `theta/gamma` for the relevant leading factor.
- YAML line 66 contains the matching normalized old-banker net-worth expression.
- The prior text-extraction reading produced a nonzero symbolic residual.

### Assumptions

1. The rendered page image is the higher-reliability witness for the leading factor than lossy text
   extraction.
2. The comparison is restricted to the tested old-banker leading-factor sub-block.
3. Full timing and all terms in C.76 are not yet independently derived from banker primitives.

### Proposition

For the tested leading-factor sub-block, the visual `theta/gamma` reading matches the YAML
normalization, while the lossy `gamma*theta` reading generically does not.

### Proof

Let `A` denote the common bracketed old-banker term being multiplied by the survival/growth factor.
Under the visual page reading and YAML normalization, the residual is

```text
C76_VISUAL_FACTOR_RESIDUAL = 0.
```

Under the lossy text-extraction reading, the residual is

```text
C76_TEXT_EXTRACTION_FACTOR_RESIDUAL = A*theta*(gamma^2 - 1)/gamma.
```

This expression is not generically zero. It vanishes only under special cases such as `A=0`,
`theta=0`, or `gamma^2=1`, none of which is the generic model mapping needed for a full DSGE block.

### Conclusion

The leading-factor contradiction is closed as a parser/text-extraction artifact for the tested
sub-block. The full C.76 law remains blocked until all old-banker terms and timing conventions are
derived from primitives and page-reviewed.

## Proposition 3: The C.77 Aggregate-Asset YAML World Is Not Generically Equivalent To The Bank-Held Paper World

### Economic Object

C.77 is the new-banker entry law. The paper-side witness ties startup net worth to previously held
bank assets. YAML line 68 uses aggregate capital and bond variables. The question is whether this is
an innocent alias or a substantive branch choice.

### Witnesses

- Paper C.25/C.77: entering bankers receive funds based on previous banking-sector asset holdings.
- YAML line 68: new-banker entry uses aggregate `k` and `b`.
- Paper C.82/C.83 and YAML market-clearing lines imply aggregate assets include household,
  banking-sector, and central-bank/QE holdings.
- Gertler and Karadi (2011) supports the general primitive that entering-bank funds are tied to
  previously intermediated assets.

### Assumptions

1. Let `kb` and `bb` denote bank-held capital and bond deviations.
2. Let `k` and `b` denote aggregate capital and bond deviations.
3. Market clearing decomposes aggregates into household, bank, and QE/central-bank components:

```text
k = KH/K * kh + KB/K * kb + eps_qe_k,
b = BH/B * bh + BB/B * bb + eps_qe_b.
```

4. QE/central-bank holdings may be active, so `eps_qe_k` and `eps_qe_b` cannot be assumed zero
   unless explicitly imposed as a branch restriction.

### Proposition

The YAML aggregate-entry expression is generically different from the paper bank-held entry
expression. Equivalence requires restrictive alias/closure conditions.

### Proof

Substitute the market-clearing decompositions into the YAML aggregate-entry expression and subtract
the paper bank-held entry expression. The residual is

```text
omega/gamma * [KB_Y*(KH/K*(kh-kb) + eps_qe_k)
             + QB*BB_Y*(BH/B*(bh-bb) + eps_qe_b)].
```

For the residual to be zero generically, both bracketed components must vanish:

```text
KH/K*(kh-kb) + eps_qe_k = 0,
BH/B*(bh-bb) + eps_qe_b = 0.
```

Those are not generic consequences of market clearing. They are additional restrictions. Even if
household and bank holdings happen to move together, active QE leaves the residual

```text
omega/gamma * (KB_Y*eps_qe_k + QB*BB_Y*eps_qe_b).
```

Thus the aggregate YAML expression and bank-held paper expression are not the same object without
extra assumptions.

### Conclusion

The paper-bank-held C.77 branch is the dominant primitive branch. The YAML aggregate branch survives
as a special-case alias, implementation shortcut, source-generation artifact, or possible code bug.
The evidence does not yet justify choosing among those surviving worlds.

## Why The Banking Dossier Remains Blocked

The propositions above are useful and should be included in a later thesis-grade chapter, but they
do not admit the banking chapter as a whole. The blocked items are:

1. C.71 still needs page-image review and derivation from the banker incentive constraint.
2. C.76 still needs a full term-by-term old-banker net-worth derivation.
3. Lagged assets and returns in the banking law still need timing audit.
4. The C.77 YAML aggregate branch still needs source/runtime explanation before it can be labelled
   shortcut, alias, source-generation artifact, or bug.

## Tool-Design Lessons

1. ResearchAssistant should automatically render page crops when OCR/text extraction creates
   algebraically consequential sign or scaling differences.
2. MathDevMCP should provide banker-block derivation templates: SDF identity, old-banker law,
   new-banker entry, market-clearing closure, and aggregation.
3. DynareMCP should treat diagnostic branch files as microscopes and preserve branch assumptions in
   machine-readable form.
4. The cross-MCP orchestrator should allow subclaims to be admitted while keeping the parent chapter
   blocked; otherwise agents either overclaim or freeze.
