# Senior-PI Readout: D242 Active-CBL Full-BGS Contract

Date: 2026-06-30

D242 adds the new synthetic/known-truth blocker to the committee path by
preserving D240/D241 scope, then focuses on the largest remaining final-BGS
blocker: active CBL/full-54.

The important result is simple: active CBL cannot be treated as one scalar
debugging knob. The source implementation has five objects that must be
decided together: contemporaneous incentive effect, lagged cashflow, state
process, observable, and `NU_CBL`/prior support. The current evidence blocks
ordinary active `lamb_cbl`, lambda-zero paper-zero, and total bank-effect-zero
while retaining the CBL observable as final-BGS claims. The no-CBL branch is
robustness-only unless the submission target changes. Boundary-aware and joint
total-coefficient approaches are possible future model-design lanes, but they
need a written algebra/prior contract before runtime.

This is useful for the committee report because it makes the final-BGS
nonclosure precise rather than vague. It does not produce final BGS code.

