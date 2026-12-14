# D123 Work Order

Date: 2026-06-27

Objective: diagnose and repair the D122 runtime-performance mechanism so the
restricted fixed-low-`lamb_cbl` posterior gate can be executed under a realistic
dedicated runtime protocol.

Allowed: package-local timing scripts, short bounded DIME diagnostics, local
runtime logs, partial backend inspection, and same-lane runner variants.

Forbidden: source YAML/data/model edits, active `lamb_cbl` restoration,
unbounded posterior/MCMC, shock/counterfactuals, or final BGS truth claims.
