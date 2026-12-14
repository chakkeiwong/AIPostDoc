# OBC/ZLB Semantics Adapter Contract

Date: 2026-06-18

Target:

```text
cand_l64a_l68a_eq8a
```

## Contract

The D7 adapter exposes the BGS OBC/ZLB method boundary as an explicit two-regime surface:

| object | D7 meaning | provenance |
| --- | --- | --- |
| `rn` | notional Taylor-rule policy-rate deviation object | BGS YAML policy row and BGS source-led derivation chapter |
| `r` | actual constrained policy-rate deviation object | BGS YAML `constrained: [r]` and constrained-row witness |
| `x_bar` | lower-bound deviation witness | BGS YAML parafunc `x_bar = -(PI/(beta gamma^-sig_c)-1)*100 + elb_level` |
| slack regime | actual rate follows notional rule: `r = rn` | YAML constraint row interpreted as slack/notional regime surface |
| binding regime | actual rate is fixed at lower-bound deviation: `r = x_bar` | BGS max row and OBC method layer |
| binding inequality | `rn < x_bar` | notional rule wants a rate below the lower bound |
| relaxing inequality | `rn >= x_bar` | notional rule is at or above the lower bound |

## Source Logic

BGS source notation writes a notional/shadow policy rule and a lower-bound operator. The source-led
derivation chapter records the bridge as a max row in net/deviation form. The YAML witness records
`constrained: [r]`, a notional rule `rn = ...`, and a constraint block `r = rn`. The static equality
is therefore not sufficient by itself; D7 interprets it through OccBin-style slack/binding method
semantics.

## Adapter Surface

The isolated adapter replaces:

```text
r = rn;
```

with:

```text
[relax='ZLB'] r = rn;
[bind='ZLB']  r = x_bar;
```

and adds:

```text
occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;
```

## Limits

This contract is intentionally pre-solver. It can show whether the adapter surface is syntactically
well formed under the Dynare preprocessor. It cannot show whether the OBC/ZLB solution is correct,
whether the bind/relax threshold is numerically calibrated correctly, whether pydsge implements the
same semantics, whether QE policy responses are valid, or whether BGS is recovered.

## Verdict Label

```text
D7_OBC_ZLB_ADAPTER_CONTRACT_PREDECLARED
PARSER_PREFLIGHT_ONLY
NO_OBC_ZLB_VALIDATION
```

