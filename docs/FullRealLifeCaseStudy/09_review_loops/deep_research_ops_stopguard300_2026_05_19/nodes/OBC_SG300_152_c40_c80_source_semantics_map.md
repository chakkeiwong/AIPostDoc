# OBC-SG300-152: C.40/C.80 Source Semantics Map

Selected node: `CH-OBC-RUNTIME-SEMANTICS-03`
Primary node: `OBC-SG300-C80`
Operation type: `source_witness_operation`
Target chapter: Policy, QE, and OBC/runtime
Review target: `chapter_package`

## Research Question

What local witnesses define the BGS lower-bound policy semantics before any runtime claim?

## Witness Map

| Witness | Content | Claim role |
| --- | --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2128-2158` | nonlinear policy rule C.39 and ZLB max rule C.40 | primitive policy/max source |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2380-2390` | linearized Taylor rule C.80 as `rtn=max{0,rts}` | linear policy max source |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:138-145` | YAML `rn` rule and constraint block `r=rn` | source-level OBC placeholder witness |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:205` | `x_bar` parafunc with `elb_level` | lower-bound object witness |
| `docs/FullRealLifeCaseStudy/00_sources/external_docs/pydsge_modules.html:435-452` | local pydsge docs: one constraint supported; bound is `x_bar` | runtime-context witness, not runtime proof |

## Semantics Split

The evidence supports three different objects:

1. paper max-rule object;
2. YAML source placeholder object;
3. runtime OBC object supplied by pydsge-style solving/filtering.

These must not be collapsed. The placeholder is source evidence, not unconstrained policy
semantics; the max expression is mathematical evidence, not runtime validation.

## Claim Delta

The OBC chapter gains a source semantics map that connects paper C.40/C.80, YAML, and local pydsge
documentation. No runtime badge is promoted.
