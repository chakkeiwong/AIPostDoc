# D143 Node 003: B16 Extract/Simulation Preflight

Verdict: `D143_B16_TINY_EXTRACT_PREFLIGHT_BLOCKED_NONFINITE_SIMULATION`.

B16-local extraction produced a one-draw `pars/init/resid/flags` dictionary with
zero extraction flags, but baseline simulation from that dictionary was
nonfinite. The next node is a finite-location dump and simulation stability
repair before any independent counterfactual masks.

