# Senior PI Readout: D20

Date: 2026-06-18

D20 answered the EQ8 question left open by D17/D19. EQ8 looked silent before
because we were only hitting the model with monetary shocks. When we hit the
capital-accumulation shock directly (`e_i`), EQ8-A and EQ8-B separate cleanly.

The result is useful but narrow:

- all 16 isolated parser/Dynare runs passed;
- the small investment shocks are nonbinding, so this is not a ZLB policy result;
- EQ8-B has larger capital/investment maxima but smaller financial maxima than
  EQ8-A in this diagnostic;
- all eight candidates remain live;
- EQ8-A remains source/YAML-favored and EQ8-B remains the SW/Pfeifer comparator.

The next useful step is either to update the debug report with D17-D20 branch
signatures or to continue runtime debugging into the remaining BGS-specific
mechanism shocks: `e_lk`, `e_qe_b`, `e_qe_k`, and `e_cbl`.
