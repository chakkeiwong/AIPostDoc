# D60 Gap Ledger

Date: 2026-06-22

## Final-Code Gate Status

| gate item | D60 status |
| --- | --- |
| runnable package-local Dynare or pydsge/Dynare matching code | package-local Dynare variants run, but none pass final code gate |
| finite/PD mode/covariance or justified alternative gate | blocked; all D60-D/E source-backed variants have finite modes but nonfinite Hessians |
| bounded mechanics diagnostic | not reached because mode/covariance gate fails |
| parameter/observable/data mapping documented | partially documented from D56-D59; D61 must revisit persistence/policy/data mapping |
| exact remaining nonclaims stated | yes, in `d60_phase_result.md` |

## Final-Doc Gate Status

| gate item | D60 status |
| --- | --- |
| senior-PI-readable report | `senior_pi_readout_d60.md` written |
| current best code artifact paths | listed in `d60_phase_result.md` |
| source/code delta reasoning for repaired or blocked dimensions | D60-D/E source-support reasoning documented in plan and node cards |
| table of remaining blockers | present in `d60_phase_result.md` |
| no governance-only progress claims | pass; D60 reports runtime/source-backed diagnosis only |

## Open Scientific/Engineering Gaps

| gap | evidence | next justified action |
| --- | --- | --- |
| persistence-boundary covariance sink | `rho_z`, then `rho_i`, then `rho_i/rho_p/rho_w` full-row failures under source support | D61 inspect policy/data/persistence identification before more runtime |
| banker survival admissibility | active `theta` gives negative `N_N/N_Y` and negative `OM_den` in D60-D | derive source-backed admissibility condition or transformed support |
| CBL amplification vs independent CBL blocker | active `lamb_cbl` near source under support, but covariance fails via persistence rows | treat CBL as coupled to persistence/banker geometry; do not isolate as solved |
| active `phi_y` | D59/D60 clues point to `rho_i` row but D60 did not repair it | include in D61 policy-persistence audit |
| active `pac` | D60 found root/persistence/singularity interactions | include in D61 root/persistence audit |

## Stop Rule Applied

D60-E hit the declared stop condition. Source `rho_z` support did not repair
active `LEV` or `lamb_cbl`; it migrated/worsened the covariance failure to
other persistence rows. Freezing `rho_i`, `rho_p`, and `rho_w` next would be an
unbounded cascade unless D61 first produces source/code/data-identification
rationale.
