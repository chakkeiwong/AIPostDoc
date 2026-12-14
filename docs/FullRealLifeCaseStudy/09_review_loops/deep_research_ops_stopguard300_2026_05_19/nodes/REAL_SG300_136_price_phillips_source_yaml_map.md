# REAL-SG300-136: Price Phillips Source/YAML Map

Selected node: `CH-REAL-PRICE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `source_witness_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What local witnesses define the price Phillips curve candidate C.67?

## Witness Map

| Witness | Content |
| --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2260-2314` | C.58-C.68 real-side equations and C.67 explanatory paragraph |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:40-43` | YAML price and wage Phillips equations |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:184-185` | `kappa` and `kappa_w` parafuncs |

## Local Target

Rendered C.67 has:

```text
Pi_t = beta/(1+i_p beta) E_t Pi_{t+1}
     + i_p/(1+i_p beta) Pi_{t-1}
     + slope_p * mc_t.
```

YAML implements:

```text
Pi = (1/(1+betabar*gamma*i_p)) *
     (betabar*gamma*Pi(1) + i_p*Pi(-1) + kappa*mc) + eps_p
```

## Claim Delta

The price Phillips node now has a direct paper/YAML/parafunc map. The remaining work is coefficient
derivation from Calvo/Kimball primitives, not source identification.
