# HH-SG300-083: C.57 Candidate `.mod` Normalization Census

Date: 2026-05-19
Operation id: `OP-083`
Selected node: `CH-HH-C57-TEX-SOURCE-OR-NORMALIZATION-DEFINITION-05`
Primary node: `HH-SG300-C57`
Target chapter: Household block
Review target: `documented_candidate_model`

## Research Question

Which diagnostic `.mod` branches contain explicit C.57 wage-MRS equations, and what normalization
do they use?

## Census

| Branch | Equations found | Normalization |
| --- | --- | --- |
| `bgs-branch-iter07-a` | `C57_wage_mrs_ricardian`, `C57_wage_mrs_h2m` | `h/gamma` |
| `bgs-branch-iter07-b` | `C57_wage_mrs_ricardian`, `C57_wage_mrs_h2m`, flexible-side analogues | `h/gamma` |

Earlier narrower banking branches do not carry the full household C.57 equations, so they cannot
vote on the C.57 normalization fork.

## Claim Delta

The implemented full-household diagnostic branches consistently use the YAML/current-trend
`h/gamma` world. This strengthens `DCM-HH-C57-YAML-H-OVER-GAMMA`, but still does not decide the
rendered paper source.
