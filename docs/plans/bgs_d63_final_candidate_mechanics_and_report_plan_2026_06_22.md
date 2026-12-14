# BGS D63 Final-Candidate Mechanics And Report Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
```

Parent phase: D62 partial candidate repair.

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d63_final_candidate_mechanics_and_report_2026_06_22/
```

## Objective

Take the D62 best source-calibrated partial candidate through a bounded
Dynare mechanics confirmation and assemble a senior-PI-readable final-or-blocked
report. D63 does not reopen active `lamb_cbl`, active `pac`, or active `theta`
unless a new support derivation is written and audited first.

## Starting Candidate

```text
D62 candidate: d62i_phiy_lev_lcblsrc_zwsrc
D62 mode: local_inputs/d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat
```

Source-calibrated restrictions:

- active `phi_y`;
- active `LEV`;
- fixed source `zeta_w=0.7`;
- fixed source `lamb_cbl=2`;
- fixed source `pac=1`;
- fixed source `theta=0.95`;
- fixed source `rho_i=0.5`, `rho_w=0.7`, and `rho_z=0.7`.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Does the D62 source-calibrated partial candidate survive a bounded Dynare mechanics confirmation, and can it be reported honestly as final-or-blocked code/report evidence? |
| exact baseline/comparator | D62 finite/PD mode/covariance candidate `d62i_phiy_lev_lcblsrc_zwsrc` |
| primary pass criterion | parser exit 0; bounded MH mechanics exits 0; chain and log-kernel artifacts exist and are finite; report states exact fixed/active dimensions and nonclaims |
| veto diagnostics | missing mode file; nonfinite mode/covariance; source YAML/data/model edits; unbounded posterior/MCMC; shock extraction; final truth claim before final gates |
| explanatory diagnostics | acceptance ratio, chain/log-kernel shapes, finite counts, generated result artifacts, Dynare warnings, source/fixed-dimension table |
| not concluded if pass | posterior validity, convergence, parameter estimate, pydsge-Dynare equivalence, shock/counterfactual readiness, QE headline, full active 54-parameter surface, or unique BGS truth |
| preserving artifact | D63 package with plan, candidate copies, mode/hash manifest, bounded MH logs, mechanics inspection, final-or-blocked report, senior-PI readout |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: D63 uses D62 best candidate only, not old D56/D58 surfaces |
| proxy metric as final proof | PASS_WITH_LIMITS: short MH mechanics can only confirm executable mechanics, not posterior validity |
| missing stop condition | PASS: skip runtime if D62 mode/covariance is missing or nonfinite; stop before shock/counterfactual/posterior claims |
| unfair comparison | PASS: comparison is to D62 gate and prior D56B mechanics pattern only |
| hidden assumptions | PASS_WITH_RISK: fixed `lamb_cbl`, `pac`, and `theta` are candidate-family restrictions, not estimates |
| environment mismatch | PASS_WITH_RISK: Dynare-side mechanics only; pydsge-Dynare equivalence remains a non-certificate unless refreshed separately |
| artifact would not answer question | PASS: short finite chain/log-kernel plus report directly answer mechanics/report gate, not scientific truth |

Verdict:

```text
PASS_TO_EXECUTE_D63_BOUNDED_MECHANICS_AND_REPORT
```

## Execution Ladder

| step | action | close condition |
| --- | --- | --- |
| D63-A | create package, copy D62 candidate/mode/data, write hash manifest | all source and copy hashes recorded |
| D63-B | build mechanics-only `.mod` consuming D62 mode with `mode_compute=0`, `mh_replic=40` | parser passes |
| D63-C | run bounded Dynare mechanics | finite chain/log-kernel artifacts or classified blocker |
| D63-D | inspect artifacts | acceptance, finite counts, and warnings recorded |
| D63-E | write final-or-blocked report and senior-PI readout | exact remaining blockers/nonclaims stated |

## Allowed

- package-local copies/variants/scripts;
- bounded Dynare mechanics;
- source/code/mode hash manifests;
- read-only Claude review if useful;
- final-or-blocked report and senior-PI readout.

## Forbidden

- source YAML/data/model edits;
- branch deletion/demotion;
- external disclosure;
- unbounded posterior/MCMC;
- shock extraction/counterfactuals;
- active `lamb_cbl`, active `pac`, or active `theta` runtime without new support derivation;
- final BGS truth claims unless final code/doc gates pass.
