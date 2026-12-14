# D118 Active `lamb_cbl` Model-Design Decision Package

Date: 2026-06-27

Verdict:

```text
D118_ACTIVE_LAMBCBL_DECISION_PACKAGE_ACCEPTS_RESTRICTED_MAIN_POSTERIOR_LANE_WITH_SEPARATE_MODEL_DESIGN_LANE
```

D118 is a no-new-runtime decision package. It uses BGS paper/YAML evidence and
prior package-local runtime/profile evidence to decide lane routing after D117.

Artifacts:

| artifact | purpose |
| --- | --- |
| `source_runtime_evidence_matrix.md` | paper/YAML/runtime evidence for the `lamb_cbl` decision |
| `active_lamb_cbl_model_design_decision_package.md` | senior-PI-readable decision package |
| `senior_pi_readout_d118.md` | compact readout |
| `d118_phase_close_record.md` | phase close and nonclaims |

No source YAML/data/model files were edited. No new posterior, MCMC, shock
extraction, or counterfactual runtime was run.
