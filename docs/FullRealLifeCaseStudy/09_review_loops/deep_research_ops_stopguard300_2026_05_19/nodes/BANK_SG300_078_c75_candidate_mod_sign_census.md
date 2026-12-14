# BANK-SG300-078: C.75 Candidate `.mod` Sign Census

Date: 2026-05-19
Operation id: `OP-078`
Selected node: `CH-BANK-C75-TEX-SOURCE-OR-DEFINITION-WITNESS-05`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`

## Research Question

How do existing diagnostic `.mod` branches represent the C.75 sign fork?

## Census

| Branch | C.75 tag | Sign on lagged `rd` |
| --- | --- | --- |
| `bgs-branch-iter03-a` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter03-b` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter03-c` | `C75_banker_sdf_paper_extracted_sign_world` | plus |
| `bgs-branch-iter05-a` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter06-a` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter06-b` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter06-c` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter07-a` | `C75_banker_sdf_yaml_sign_world` | minus |
| `bgs-branch-iter07-b` | `C75_banker_sdf_yaml_sign_world` | minus |

## Interpretation

The diagnostic branch portfolio strongly favors the YAML-minus candidate world, but the existence of
`bgs-branch-iter03-c` is important: it preserves the rendered-plus world as an explicit alternate
diagnostic branch rather than suppressing it.

## Claim Delta

`DCM-BANK-C75-YAML-MINUS-SDF-RATIO` is further strengthened as the dominant diagnostic
implementation world. The plus-sign world remains documented as a lower-ranked alternate, not a
mistake conclusively eliminated.
