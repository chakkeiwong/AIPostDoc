# REAL-SG300-141: Wage Phillips Source/YAML Map

Selected node: `CH-REAL-WAGE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-WAGE`
Operation type: `source_witness_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What local witnesses define the wage Phillips curve candidate C.68?

## Witness Map

| Witness | Content |
| --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2296-2318` | rendered C.68 wage Phillips curve and explanatory paragraph |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:42-43` | YAML wage Phillips equation |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:184-185` | `kappa_w` parafunc |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2255-2259` | efficient wage/MRS target `wh` from C.57 |

## Local Target

YAML implements:

```text
w = (1/(1+betabar*gamma))*w(-1)
  + (betabar*gamma/(1+betabar*gamma))*w(1)
  + (i_w/(1+betabar*gamma))*Pi(-1)
  - ((1+betabar*gamma*i_w)/(1+betabar*gamma))*Pi
  + (betabar*gamma/(1+betabar*gamma))*Pi(1)
  + kappa_w*(wh-w)
  + eps_w
```

## Claim Delta

The wage Phillips node now has a direct source/YAML map. Its primitive proof remains coupled to the
efficient wage object and the C.57 normalization branch.
