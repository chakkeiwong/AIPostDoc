# Project Extension Map

Date: 2026-05-23

## Extension Principle

BGS-specific objects enter Snapshot 07 only after the foundation:

```text
canonical NK/ZLB/intermediary foundation -> BGS QE/banking variation -> claim status
```

## Mapping Table

| BGS object | Foundation element | Extension type | Snapshot 07 use | Status |
| --- | --- | --- | --- | --- |
| C.52 household Euler | Baseline Euler equation | habit/labor-scale extension | teach baseline Euler, then C.52 refinements | admitted_local |
| C.57 wage/MRS | Household labor supply | habit/labor normalization extension | define labor-scale blocker | admitted_local / blocked |
| C.58 investment | Investment-q relation | adjustment-cost/growth extension | explain real-side q channel | admitted_local |
| C.67 price Phillips curve | NK Phillips curve | indexation/Kimball extension | connect QE cost channel to inflation | admitted_local |
| C.68 wage Phillips curve | wage rigidity | wage-indexation extension | chapter dependency, not full closure | review_debt |
| C.71 bank FOC/incentive linearization | Intermediary incentive constraint | banking extension | local mechanism skeleton | admitted_local |
| C.75 banker SDF | intermediary valuation | sign/settlement extension | local sign proposition | proved_local under assumptions |
| C.76 old banker net worth | bank net-worth law | timing/growth extension | theta/gamma normalization result | admitted_local |
| C.77 new banker net worth | asset-domain decomposition | QE asset-domain test | reject generic aggregate alias | rejected_world |
| C.80 policy max rule | ZLB/OBC max rule | BGS OBC implementation | preserve inequalities; reject product-only shortcut | admitted_local |
| YAML `bgs_rnk_exo` | code-like project witness | implementation witness | map equations, not ground truth | diagnostic_witness |
| Diagnostic `.mod` branches | code diagnostics | branch witnesses | no implementation-ready promotion | diagnostic_witness |

## Snapshot 07 Chapter Order

1. Foundation and notation.
2. BGS as a QE/intermediary variation.
3. Banking extension and local claims.
4. Household and real-side extensions.
5. ZLB/OBC/data/diagnostic boundaries.
6. Tool-design lessons tied to foundation gaps.

