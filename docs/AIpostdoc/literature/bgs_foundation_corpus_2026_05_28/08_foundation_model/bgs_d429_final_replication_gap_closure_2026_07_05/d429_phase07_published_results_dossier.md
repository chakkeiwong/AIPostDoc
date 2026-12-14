# D429 Phase 07 Result: Published Results Dossier

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE07_PUBLISHED_RESULTS_DOSSIER_CLASSIFIED_WITH_RESTRICTED_AND_BLOCKED_OBJECTS
```

## Classification Table

| object | status | evidence type | note |
| --- | --- | --- | --- |
| Figure 1 | bounded_reconstruction | author-path graph regeneration from local witness data | visual overlay still pending; not independent structural validation |
| Figure 2 | bounded_reconstruction | author-path counterfactual semantics regeneration | not exact Dynare validation and not exact OBC validation |
| Figure 3 | bounded_reconstruction | author-path counterfactual semantics regeneration | same limits as Figure 2 |
| Table 1 | author_path_exact_table_regeneration | exact sampler-backed table comparison | matches printed values at 3 dp for all rows |
| Table 2 | author_path_exact_table_regeneration | exact sampler-backed table comparison | matches printed values at 3 dp for all rows; `pac` mean lies outside the printed HPD interval |
| Figure 4 | author_path_full_draw_evidence | full draw-count sampler-backed evidence | not pixel identity |
| Figure 5 | author_path_full_draw_evidence | full draw-count sampler-backed evidence | not pixel identity |
| Appendix D.1 | author_path_exact_sampler_regeneration | exact sampler-backed comparison | 19/19 rows matched |
| Appendix N.18--N.24 | sampler_backed_dossier | trace dossiers | diagnostic only, not pixel-identical appendix reproduction |
| appendix-wide exact replication | blocked | missing objects / route limits | I--L remain blocked separately |

## What This Means

The published-results dossier is now classified enough for committee use. The main paper objects split into three useful families:

1. exact author-path table regeneration for Tables 1--2 and Appendix D.1;
2. bounded author-path figure regeneration for Figures 1--5;
3. sampler-backed diagnostic dossiers for Appendix N trace material.

## Nonclaims

This dossier does not claim:

- pixel-identical figure reproduction;
- independent Dynare structural validation of the figures;
- exact OBC validation;
- full RES appendix replication;
- final BGS truth.

## Phase 08 Handoff

Phase 08 may now decide whether the OBC/effect-size lane remains an accepted
approximation boundary or closes as a no-go certificate under current evidence.
