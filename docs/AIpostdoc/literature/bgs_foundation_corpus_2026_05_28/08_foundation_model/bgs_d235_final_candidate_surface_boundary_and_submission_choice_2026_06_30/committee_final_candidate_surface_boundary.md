# Final Candidate Surface Boundary And Submission Choice

Verdict: `D235_FINAL_SURFACE_BOUNDARY_RECORDED_LIMITED_SUBMISSION_CHOICE_REQUIRED`

The project has a surface of record, but not a final BGS model. The surface of
record is limited B16: it is the strongest executable pydsge--Dynare bridge,
has preserved same-surface likelihood evidence, has a limited posterior
interpretation, and now has a reproducibility surface. That makes it the right
target for bounded validation work.

It does not make limited B16 the final BGS model. The active-liquidity and
full-54 restoration problem is a real model-design boundary, not a missing
runtime command. In the source/code evidence, central-bank liquidity affects
the bank incentive constraint through both `lamb_cbl` and `NU_CBL`; a zero
`lamb_cbl` value does not automatically remove the total incentive effect; the
lagged old-bank CBL cashflow, the CBL AR(1) state, the CBL observable, and the
`NU_CBL` recursion each need a declared treatment. No current active-CBL/full-54
surface has passed that contract.

Therefore there are two legitimate committee paths. A limited-surface-only
report can be written if it says exactly that: limited B16 is a restricted
reconstruction and validation surface, not the final BGS model. A final-BGS
report cannot be submitted yet, because it would require a source-backed
active-CBL/full-54 candidate plus posterior, OBC/effect-size, regeneration, and
synthetic validation gates.
