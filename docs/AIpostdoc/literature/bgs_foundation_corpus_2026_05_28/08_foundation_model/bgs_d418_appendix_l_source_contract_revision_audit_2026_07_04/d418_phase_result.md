# D418 Appendix L Source-Contract Revision Audit Result

Date: 2026-07-04 HKT

Verdict:

```text
D418_APPENDIX_L_UNDERCLOSED_CONTRACT_GEOMETRY_CONFIRMED
```

D418 continued after D417 by auditing the Appendix L finite approximation
against the official Appendix L text, D391 source-contract rows, D402
source-preferred YAML candidate, and D415 monotone-boundary profiles.

## Source Audit

The D415 `theta`-plus climb is not source-backed as a standalone repair. D415's
center has `theta=0.9525`; the official Table L.8 posterior mean and mode are
lower, about `0.876` and `0.897`. Moving `theta` upward therefore follows a
local approximation surface, not the printed Appendix L posterior neighborhood.

The `chi` climb is more subtle. D415's `chi=0.3925` is near Table L.8's
posterior mean around `0.395`, but the local surface still improves upward.
That points to borrower-share/aggregation/private-loan-scale sensitivity rather
than a clean `chi` parameter repair.

D391 already identified the source-omitted contracts that can generate this
geometry:

- private-loan stock or bank private-loan balance-sheet scale;
- aggregate patient/borrower consumption and labor split;
- exact BAA/private-loan observable transformation and covariance route;
- numerical borrower-debt stabilizer choices.

## Bounded Sensitivity

D418 then ran one bounded package-local contract-sensitivity diagnostic under
the correct historical pydsge environment:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

The first `python3` run failed because the active `tfgpu` environment did not
contain `pydsge`; that run is an environment probe only, not evidence. The
valid rerun produced:

```text
finite variants = 4/5
baseline scale 0.10 lprob = -10945.249655621996
scale 0.05 lprob = -10934.149727385708
best center gain vs baseline = 11.099928236288179
scale 0.20 = nonfinite at center
best remaining theta-plus-four gain = about 28.44 to 30.73
```

Interpretation: private-loan scale is a real scientific sensitivity, not a
cosmetic parameter. But it does not clear the monotone geometry. Even the
best finite scale sensitivity still has a large `theta`-plus local profile
gain. Debt-stabilizer variants are finite but do not materially repair the
geometry.

Primary artifacts:

```text
run/d418_contract_monotone_map.tsv
run/d418_hypothesis_node_table.tsv
run/d418_contract_sensitivity_summary.tsv
run/d418_contract_sensitivity_profile.tsv
run/d418_appendix_l_contract_sensitivity_result.json
node_cards/d418_node_appendix_l_underclosed_contract_geometry.md
```

## Decision

Appendix L remains finite but not sampler-ready. The next legitimate frontier
is D419: either a narrowly bounded follow-up on private-loan scale/aggregation
contract hypotheses, or a stronger Appendix L blocker certificate stating that
the public source omits the private-loan quantity/aggregation/stabilizer
contracts needed for a defensible posterior/output route.

Nonclaims: D418 does not establish an Appendix L posterior mode, covariance,
sampler, Table L.8 replication, Figures L.16--L.17 replication, exact author
code, paper error, or final BGS completion.
