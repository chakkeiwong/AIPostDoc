# Typo And Inconsistency Log

This log records source or local ambiguities without silently repairing them.

| Location | Observation | Status | Required action |
| --- | --- | --- | --- |
| Published paper, Section 4.4 and local archived notebook | Fischer--Burmeister conventions appear with sign/order variants (`a+b-sqrt` versus equivalent negative convention) | Convention-equivalent only after checking residual squaring and weights | Preserve the selected sign in code alignment and check that downstream objective is unchanged |
| Published paper, Section 4.1 prose and equations (31)--(32) | The Bellman-policy complementarity ratio displays `beta E[V_w(s')] / u'(c)` even though equation (21), `w'=R(w-c)+exp(y)`, implies `beta R E[V_w(s')] / u'(c)` by the chain rule | Wrong relative to the stated transition unless `R=1` or the derivative is redefined to absorb `R`; neither is stated and the calibration uses `R=1.04` | Retain `R` in a source-faithful derivation, flag the published omission, and do not infer whether it reached Bellman code because the captured companion notebook implements only the Euler route |
| Published paper, Section 2.3 | AiO identity is stated for independent draws but finite-batch gradient variance is not a convergence certificate | Not a typo; a claim boundary | Add estimator variance/bias diagnostics to experiments |
| Archived notebook | Notebook describes the companion to a 2019 working paper while the supplied source is the 2021 journal article | Version/provenance distinction | Treat notebook as official companion-style implementation evidence, not exact journal-version replication until compared |
| Archived notebook, Cells 21 and 24 | `Residuals` declares innovation arguments as `(e_r, e_delta, e_q, e_p)`, while the AiO objective calls it as `(e_r, e_delta, e_p, e_q)` | Wrong relative to the notebook's shock definitions and function body | Correct the permanent/transitory shock call order in any reproduction and add a distinct-value regression test |
| Local SmallNK versus official Dynare `gali_2015.mod` | The systems share NKPC/dynamic-IS/Taylor-rule families, but natural-rate, natural-output, shock, and Taylor-rule definitions differ | Related reduction, not exact source identity | Report results as local SmallNK; do not call them Galí or official Dynare replication evidence |
| Local risky-debt note | MathDevMCP reports partial rigor coverage and unresolved assumption-routing items | Open | Keep the note as extension/study material; resolve before using any equation as a promoted implementation target |
