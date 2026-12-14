# Phase 10a Trial-2 Model Atlas Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Iteration: Phase 10a Trial-2 substantive iteration 6 of 10

## Purpose

This packet records the source witnesses for a branch-conditioned BGS model atlas. The goal is to
replace the false binary question "is the full model solved?" with an auditable equation-status map:
which equations are source-witnessed, locally derived, diagnostic-only, branch forks, or blocked
from singleton promotion.

## Witness Table

| ID | Credibility | Path | Content | Use |
| --- | --- | --- | --- | --- |
| `W-ATLAS-R8` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/equation_atlas_integrated.md` | branch-conditioned equation atlas with 75 preferred-branch rows | primary model-atlas witness |
| `W-ATLAS-JSON` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/equation_atlas_integrated.json` | machine-readable integrated atlas | future tooling witness |
| `W-RENDERED` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/rendered_witness_manifest.md` | rendered page/equation-region witnesses | paper equation provenance |
| `W-C57` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c57_source_definition_witness_audit.md` | C.57 h gamma versus h/gamma source survey | normalization fork witness |
| `W-C71-C76` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md` | branch survey for C.71/C.76 timing and normalization | banking fork witness |
| `W-HH` | A | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/chapter_package_candidate.md` | accepted narrow household subclaims | local household promotion witness |
| `W-BANK` | A | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/chapter_package_candidate.md` | accepted narrow banking subclaims | local banking promotion witness |
| `W-REAL` | A | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md` | accepted narrow real-side subclaims | local real-side promotion witness |
| `W-OBC` | A | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/chapter_package_candidate.md` | accepted narrow OBC semantics subclaims | policy/OBC fork witness |
| `W-DATA` | A | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md` | accepted narrow data/measurement subclaims | measurement/data gate witness |
| `W-BRANCHES` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/` | diagnostic branch reports and candidate `.mod` files | implementation-surface witnesses only |

## Rendered Paper Witnesses

The rendered witness manifest records six auditable crops:

- bank page 49: bank balance sheet and net-worth entry objects;
- bank page 50: incentive constraint and FOCs;
- household page 54: C.52-C.56;
- real-side page 55: C.57-C.68;
- bank page 56: C.69-C.71;
- bank page 57: C.72-C.81.

These crops are source witnesses, not corrections.

## Atlas Witness Facts

The integrated atlas has:

- 75 preferred-branch equation rows;
- explicit tags for household, real-side, flexible-price, banking, government, QE, shock, and
  policy/OBC blocks;
- lead/lag source-heuristic annotations for many rows;
- status labels that distinguish diagnostic source equations, local derivation support, branch
  forks, and pending primitive derivations.

## Witness Limitations

- The atlas is branch-conditioned on a broad diagnostic candidate, not a corrected BGS model.
- Source-heuristic lead/lag annotations are not Dynare JSON incidence certification.
- Accepted narrow packages do not globally close the parent model.
- Candidate `.mod` files are diagnostic instruments, not implementation-ready models.
- Data and likelihood witnesses do not provide raw-source parity or solved state-space validation.

## Forbidden Witness Promotions

Do not promote:

- rendered crops into corrected equations;
- YAML into ground truth;
- candidate `.mod` source checks into Dynare readiness;
- local subclaim packages into a full corrected BGS model;
- the model atlas into TFP or likelihood readiness.

