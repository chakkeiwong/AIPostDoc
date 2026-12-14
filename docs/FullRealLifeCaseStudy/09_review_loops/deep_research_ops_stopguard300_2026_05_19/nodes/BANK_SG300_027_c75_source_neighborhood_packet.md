# BANK-SG300-027: C.75 Source-Neighborhood Packet

Date: 2026-05-19
Operation id: `OP-027`
Selected node: `CH-BANK-C75-SOURCE-GENERATION-PROOF-03`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Which source neighborhood must a future C.75 source-generation proof inspect?

## Source Neighborhood

| Source lines | Object |
| --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:1997-2005` | banker value function with household multiplier ratio |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2087-2094` | definition of bank stochastic discount factor `Omega` |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2097-2107` | value function verification equations C.35-C.37 |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2353-2362` | C.74/C.75 rendered loglinear source neighborhood |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:62-64` | YAML `nu_n` and C.75 minus branch |

## Claim Delta

The future C.75 proof target is no longer "find a TeX witness" generically. It is a concrete
source-neighborhood derivation problem spanning the multiplier ratio, `Omega`, C.74, and C.75.
