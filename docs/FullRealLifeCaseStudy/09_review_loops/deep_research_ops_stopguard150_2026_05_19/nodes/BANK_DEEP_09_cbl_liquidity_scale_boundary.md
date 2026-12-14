# BANK-DEEP-09 Packet: CBL Liquidity Scale Boundary

Date: 2026-05-19
Operation id: `OP-055`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-CBL-SCALE-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation isolates the central-bank-liquidity scaling issue in the banking block. The paper
notes that liquidity injections have zero steady state and are absolute deviations; the YAML net
worth law scales `cbl(-1)` by `(R-RCBL)/Y`. This is not a contradiction, but it is a measurement and
normalization boundary that must be explicit before a full banking chapter or `.mod` promotion.

## Source Witnesses

- Paper C.71 note on `L^q_t` absolute deviations:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2331-2339`.
- Rendered/linearized C.76 source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2362-2370`.
- YAML old-banker net-worth law:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:66`.
- YAML CBL process and observable:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:133,155`.

## Boundary

Paper source:

```text
L^q_t denotes absolute deviations instead of log-deviations.
```

YAML net-worth law:

```text
... + (R-RCBL)/Y*cbl(-1) ...
```

YAML observable:

```text
CBL : 0 + cbl
```

The chapter therefore needs a scale convention:

```text
absolute liquidity deviation L^q
-> model variable cbl
-> GDP/output scaling Y
-> observable CBL data units
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| CBL term can be ignored in banking normalization | `rejected` |
| paper admits absolute-deviation liquidity convention | `admitted` |
| YAML applies output-scale normalization to `cbl` in C.76 | `admitted` |
| exact paper/YAML CBL scale derivation | `blocked_pending_measurement_normalization` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
CBL_absolute_deviation_and_output_scale_boundary_explicit
```

This adds a precise remaining scale task to the banking chapter and links it to the data/measurement
contract.

