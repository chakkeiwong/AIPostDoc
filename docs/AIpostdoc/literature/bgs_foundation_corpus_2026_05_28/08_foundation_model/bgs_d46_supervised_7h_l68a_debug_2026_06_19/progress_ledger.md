# D46 Progress Ledger

| time/checkpoint | action | status | artifact | note |
| --- | --- | --- | --- | --- |
| start | created supervised D46 work order and plan | PASS | `work_order.md`; `docs/plans/bgs_d46_supervised_7h_l68a_debug_plan_2026_06_19.md` | user authorized 7h supervised run |
| pre-run | compiled runner and checked source hashes | PASS | `run/d46_l68a_setup_loglike_and_short_mcmc.py`; source hash output | source YAML hash `23219ecb...`; data hash `bd2a993...` before local-copy run |
| runtime launch | started bounded D46 runner under `timeout 25200` in `bgs-pydsge-py38` | RUNNING | `run/d46_l68a_setup_loglike_and_short_mcmc.py` | package-local local copies/variant only; no source edits authorized |
| first runtime result | local L68-A variant and setup passed; shared-start loglike gate blocked | PASS_WITH_FIXABLE_NODE | `run/d46_setup_loglike_short_mcmc_result.json`; `run/d46_prior_start_logprob_comparison.tsv` | L68-A setup same ndim/observables/prior contract; shared-start finite counts L68-A 87/108 vs L68-B 107/108 |
| node disposition | created and approved D46-NODE-001 | EXPAND_NOW | `node_cards/node_d46_001_l68a_shared_start_finite_fraction.md` | run bounded L68-A finite-start filtering and 5-step mechanics check without source edits |
| repair runtime result | D46 L68-A finite-start and 5-step mechanics pass | PASS_WITH_LIMITS | `run/d46_setup_loglike_short_mcmc_result.json`; `run/output/d46_l68a_5step_sampler.h5`; `run/d46_l68a_step_logprob_summary.tsv` | 108 finite starts after 108 attempts; backend `5 x 108 x 54`; 540/540 finite log-probs; 98 accepted moves |
| closeout | wrote supervisor review, senior-PI readout, and close record | PASS | `supervisor_review.md`; `senior_pi_readout.md`; `close_record.md` | next frontier D47 L68-A/L68-B branch synthesis and final-model gate |
