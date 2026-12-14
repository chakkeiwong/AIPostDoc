# Senior-PI Readout: D245 Paper-Shadow-Omission Preflight

Date: 2026-06-30

D245 built the exact package-local candidate files for the paper-shadow-omission
branch. The pydsge YAML and Dynare `.mod` deltas are intentionally tiny:
remove `NU_CBL` from the direct CBL incentive coefficient and set the CBL shadow
value to zero/non-propagating. The lagged CBL cashflow, CBL state process, CBL
observable, and inherited fixed `lamb_cbl=0.149` support are preserved. Active
`lamb_cbl` estimation and prior/support remain absent from the limited-B16
candidate. The inherited Dynare
`estimation(...)` command and old runtime-authorization comments are removed
from the D245 MOD copies.

Local validation passes. This does not mean active CBL is repaired. It means
the next bounded runtime question can now be posed in a separate plan: can the
package-local paper-shadow-omission candidate parse/setup and form a
same-surface pydsge/Dynare bridge?
