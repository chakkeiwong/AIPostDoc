# D147 Node 001: Shock-Extraction Source Contract

Verdict: `D147_SHOCK_EXTRACTION_CONTRACT_ACCEPTS_NONFINAL_COUNTERFACTUAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS`

Main decision:
Source inspection indicates author extraction used `bound_sigma=6`, but installed NPAS/CMA-ES does not enforce that as a hard box by default. A strict 6-filter-sigma residual-domain interpretation is therefore a defensible diagnostic repair candidate, not a final extraction policy.

Next nodes:
- rerun extraction with explicit bounded or bijective optimizer contract instead of post-hoc clipping
- run broader source-script-style counterfactual masks only after strict extraction-domain baseline is accepted across more draws
- investigate pydsge high-level simulate segfault before final code packaging
- integrate D147 shock-contract explanation into the human-readable committee report

Nonclaims:
- no independent counterfactual replication
- no committee readiness
- no source YAML/data/model edit
- no claim that the published paper is wrong
