# Banking C.71 And C.76 Derivation Attempt

Date: 2026-05-16T22:32:37+05:00
Dossier: `banking_c71_c75_c76_c77`
Status: attempted; parent remains blocked.

## Primitive Template

A Gertler-Karadi-style intermediary block usually contains:

```text
net worth = gross returns on assets - gross deposit repayment
continuation value = expected discounted franchise value
incentive constraint = continuation value >= divertible fraction of assets
new banker entry = startup transfer tied to previous intermediated assets
```

## C.71 Target

C.71 should be derived from an incentive/leverage constraint. The required proof needs:

- precise page-image witness for the C.71 expression;
- definitions of continuation-value components;
- divertibility/leverage parameter mapping;
- timing of bank-held capital and bond assets.

Without those objects, C.71 remains blocked. The block is now precise: it is not "unknown"; it is
missing a page-reviewed incentive-constraint derivation.

## C.76 Target

C.76 is an old-banker net-worth law. A term-by-term derivation should start from:

```text
N_t^old = theta / gamma * [
  asset returns on prior bank-held capital and bonds
  - deposit repayment
  + valuation and spread terms
]
```

The earlier leading-factor conflict is closed for the tested sub-block, but the full law still
needs every return, asset, lag, and growth-normalization term derived.

## Research Result

The next proof obligations are sharper:

1. page-review C.71 and derive the incentive constraint;
2. decompose C.76 into asset-return, deposit-repayment, valuation, survival, and growth terms;
3. compare each derived term to paper and YAML witnesses;
4. keep C.75 and C.77 admitted local subclaims separate from the unresolved parent block.
