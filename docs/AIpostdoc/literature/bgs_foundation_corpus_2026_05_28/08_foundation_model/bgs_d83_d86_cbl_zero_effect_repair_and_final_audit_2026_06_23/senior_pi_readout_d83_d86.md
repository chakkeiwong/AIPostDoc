# Senior PI Readout: D83-D86

Date: 2026-06-23

D83-D86 did not produce the final debugged BGS code. It did clarify the CBL
decision.

The current-code `lambda_CBL=0` candidate is not the same as the paper's
"liquidity injections have no effect" claim because `NU_CBL` and the lagged
CBL net-worth term remain active. The proper paper-zero candidates are H2
and H3. Both are source-backed, parse, and print finite initial objectives, but
they do not yet write usable mode/replay artifacts.

Current best runnable restricted candidate remains D75-D/D76/D77 with
`lamb_cbl=0.149`.

Next useful phase: D84 should repair H2/H3 using a process-group-safe Dynare
runner. Do not run posterior or economic comparison until a paper-zero candidate
clears comparable code gates.
