# D346 Appendix I/K Root-Repaired Continuation Plan

Date: 2026-07-02

## Objective

Continue debugging Appendix I/K after D345 by running bounded deterministic
mode-continuation from source-backed root-repaired warm starts. The immediate
goal is to determine whether the Appendix I/K blocker can move from repeated
root geometry to either a cleared local cloud screen or a precise remaining
ordinary-mode-search blocker.

## Inputs

- D344 root-parameterization audit.
- D345 ordered-root restart screen.
- Appendix K nominated D345 candidate:
  `appendix_k_extended_1983q1_2019q4_hybrid_mid_high_ordered_root_restart_candidate.json`.
- Appendix I best D345 diagnostic restart:
  `yaml_calibration`, which did not pass D345's full criterion but reduced the
  best remaining root-pair gain relative to D341.

## Evidence Contract

Question: Can bounded deterministic continuation from source-backed asymmetric
root warm starts clear or materially sharpen Appendix I/K pre-sampler mode
readiness?

Baseline/comparator:

- D341 Appendix I/K final candidates and final local clouds;
- D345 Appendix K nominated candidate and Appendix I best diagnostic restart.

Primary pass criterion:

- complete local cloud;
- finite cloud rate at least `0.95`;
- improving cloud rate below `0.20`;
- best remaining cloud gain below `1.0`.

Partial-success criterion:

- complete finite cloud with lower best remaining cloud gain than D341 and a
  changed top-blocker family that is no longer root-pair dominated.

Veto diagnostics:

- nonfinite base;
- incomplete cloud;
- source YAML/data/model edit;
- root asymmetry lost without an explicit diagnostic reason;
- any attempt to treat a local-cloud pass as posterior/sampler certification.

Explanatory diagnostics:

- total kernel gain;
- accepted move count;
- moved root values and root gaps;
- top remaining cloud directions classified by family.

Nonclaims:

- D346 is not a posterior mode, covariance matrix, MCMC, sampler-readiness,
  Appendix I/K table/figure replication, or final BGS replication certificate.
- D346 does not prove any published-paper error.

Artifact preserving result:

- package-local run tables and phase result under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d346_appendix_ik_root_repaired_continuation_2026_07_02/`.

## Skeptical Plan Audit

Wrong-baseline risk: D345's Appendix I `yaml_calibration` did not pass the full
restart screen. It may be used only as a diagnostic warm start, not as a
nominated candidate.

Proxy-metric risk: posterior-kernel/cloud improvements are mode-readiness
evidence only. They cannot certify posterior validity or appendix replication.

Hidden-assumption risk: root repairs may only improve likelihood by changing
measurement fit rather than solving the stationarity geometry. D346 must
classify remaining directions after continuation.

Environment risk: reuse D309/D341 setup and local pydsge cache directories.

Audit verdict: pass. The plan uses D344/D345 evidence and stays bounded and
package-local.

## Stop Conditions

- Stop with `D346_ROOT_REPAIRED_CONTINUATION_PASS` if both Appendix I and K
  clear the declared cloud screen.
- Stop with `D346_ROOT_REPAIRED_CONTINUATION_PARTIAL` if at least one seed
  materially sharpens or nominates a next candidate but a blocker remains.
- Stop with `D346_ROOT_REPAIRED_CONTINUATION_BLOCKED` if neither seed improves
  over D341/D345 or setup/evaluation fails.
