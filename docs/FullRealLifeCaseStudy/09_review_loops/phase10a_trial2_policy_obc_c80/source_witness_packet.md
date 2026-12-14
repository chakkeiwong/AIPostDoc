# Trial-2 Policy/QE/OBC C.80 Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 4 of 10

## Purpose

This packet records witnesses for the lower-bound/OBC package. The goal is to distinguish four
objects that are easy to collapse incorrectly:

1. the mathematical max rule;
2. the complementarity system with inequalities;
3. an arithmetic product-zero diagnostic;
4. a pydsge-style source placeholder whose runtime semantics are not validated here.

## Witnesses

| ID | Grade | Path/source | Object | Evidence use |
| --- | --- | --- | --- | --- |
| `W-PDF-BANK-57-C80` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page57_c72_c81.png` | rendered page with C.80 lower-bound expression | paper witness for `max` lower-bound semantics |
| `W-YAML-RN` | A | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, line 139 | Taylor/shadow-rate equation for `rn` | source witness for interior rate |
| `W-YAML-QE-B` | A | YAML line 140 | QE bond AR(2)/policy response equation | surrounding QE policy witness |
| `W-YAML-QE-K` | A | YAML line 141 | QE capital AR(2)/policy response equation | surrounding QE policy witness |
| `W-YAML-CONSTRAINT` | A | YAML lines 143-144 | constraint block `r = rn` | pydsge-style placeholder witness |
| `W-YAML-XBAR` | A | YAML line 205 | `x_bar` lower-bound definition | lower-bound parameter witness |
| `W-PROP-OBC` | B | `docs/FullRealLifeCaseStudy/04_proposition_packets/policy_qe_obc_c80_proposition_packet.md` | prior complementarity propositions | local proof scaffold |
| `W-ITER09-SCORE` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md` | OBC branch scorecard | branch-world evidence |
| `W-ITER09-REPORT` | B | `docs/FullRealLifeCaseStudy/08_reports/tree_search_iteration_9_safe_action_queue_report.md` | safe-action queue report | tool-design and diagnostic evidence |
| `W-MOD-OBC-MAX` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-max/diagnostic_candidate_mod.mod` | literal max diagnostic branch | unsupported literal max world |
| `W-MOD-OBC-PRODUCT` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/diagnostic_candidate_mod.mod` | product-zero diagnostic branch | arithmetic complementarity artifact |
| `W-MOD-OBC-PLACEHOLDER` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-placeholder/diagnostic_candidate_mod.mod` | source placeholder branch | placeholder/runtime distinction |
| `W-BR-OBC-MAX` | B | branch report for iter09 max | fail-closed unsupported max diagnostics | DynareMCP evidence |
| `W-BR-OBC-PRODUCT` | B | branch report for iter09 product | product-zero passes residuals but lacks inequalities | DynareMCP evidence |
| `W-BR-OBC-PLACEHOLDER` | B | branch report for iter09 placeholder | `r=rn` fails constrained-regime residual as standalone equality | DynareMCP evidence |

## Witness Conflicts

- Paper C.80 is a max expression.
- YAML source contains a constraint block equality `r = rn`, not literal max.
- Product-zero arithmetic can be tested in a diagnostic branch but does not carry inequalities.
- The source placeholder may be correct for an OBC runtime, but runtime behavior was not tested
  because pydsge execution is outside the approved scope.

## Forbidden Witness Use

- Do not treat `r=rn` as ordinary unconstrained policy behavior.
- Do not treat product-zero residual success as OBC correctness.
- Do not treat literal `max` parser failure as a model failure.
- Do not claim pydsge runtime semantics without running an approved runtime fixture.
