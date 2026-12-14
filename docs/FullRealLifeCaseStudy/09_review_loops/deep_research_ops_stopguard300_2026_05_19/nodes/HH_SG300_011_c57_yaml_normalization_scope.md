# HH-SG300-011: C.57 YAML `h/gamma` Normalization Scope

Date: 2026-05-19
Operation id: `OP-011`
Selected node: `CH-HH-C57-SOURCE-TEX-WITNESS-02`
Primary node: `HH-SG300-C57`
Target chapter: Household block
Review target: `documented_candidate_model`

## Research Question

Can the YAML `h/gamma` C.57 normalization be committed as a documented candidate model while the
rendered `h*gamma` witness survives?

## Evidence

- Rendered C.52 source uses `h/gamma` in the habit Euler coefficients:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2231-2237`.
- Rendered C.57 source uses `h gamma`:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2255-2259`.
- YAML household MRS equations use `h/gamma`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:29-30,95-96`.
- MathDevMCP certified:
  `(h/g)/(1+h/g) = h/(g+h)` and
  `(1-h/g)/(sig_c*(1+h/g)) = (g-h)/(sig_c*(g+h))`
  under nonzero denominator assumptions.

## Candidate Scope

The documentable world is:

```text
C.57 uses the same growth-normalized habit convention as C.52 and YAML, namely h/gamma.
```

This is coherent with YAML and C.52, but conflicts with the rendered C.57 witness.

## Claim Delta

The YAML `h/gamma` C.57 world becomes candidate-documentable. The rendered `h*gamma` world remains
surviving source evidence, so no final typo claim is admitted.
