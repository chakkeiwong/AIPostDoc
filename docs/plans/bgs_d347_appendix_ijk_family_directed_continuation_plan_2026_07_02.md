# D347 Appendix I/J/K Family-Directed Continuation Plan

Date: 2026-07-02

## Objective

Run a larger bounded ordinary-family continuation for Appendix I/J/K from the
current best package-local candidates. The goal is to clear the local cloud
screen where possible, or produce a precise blocker ledger showing which
ordinary parameter families prevent covariance/sampler preflight.

## Starting Evidence

- D343: Appendix J blockers are ordinary interior/macro persistence directions.
- D344/D345/D346: Appendix I/K repeated-root geometry was source-audited and
  partially repaired; remaining top directions are now mostly `rho_i`,
  persistence/nominal-shape, and shock-scale families.
- D346 improved Appendix I and K materially but did not clear cloud screens.
- D341 remains the best current Appendix J continuation evidence.

## Evidence Contract

Question: Can a larger bounded deterministic continuation from the best current
I/J/K candidates reduce remaining local-cloud gains enough to nominate a
separate covariance/mode-certificate preflight?

Baseline/comparator:

- Appendix I/K: D346 candidates and D346 final clouds.
- Appendix J Q2/Q3: D341 candidates and D341 final clouds.

Primary pass criterion for a seed:

- complete local cloud;
- finite cloud rate at least `0.95`;
- improving cloud rate below `0.20`;
- best remaining cloud gain below `1.0`.

Partial-success criterion:

- complete finite cloud and monotone/material reduction in best remaining gain
  relative to the relevant comparator, with an updated family blocker ledger.

Veto diagnostics:

- source YAML/data/model edit;
- nonfinite base;
- incomplete final cloud;
- loss of parameter-name consistency;
- treating local-cloud improvement as posterior/covariance/sampler readiness.

Explanatory diagnostics:

- per-round gain and top families;
- final root values for I/K;
- final family blocker counts and top directions;
- candidate artifact hashes.

Nonclaims:

- D347 is not posterior mode certification, covariance certification, MCMC,
  sampler readiness, Appendix table/figure replication, final BGS replication,
  or paper-error evidence.

Artifact preserving result:

- package-local result, trace, cloud, route, and candidate files under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d347_appendix_ijk_family_directed_continuation_2026_07_02/`.

## Skeptical Plan Audit

Wrong-baseline risk: I/K must compare to D346, not D341; J must compare to
D341 because no D346 J pass exists.

Proxy metric risk: cloud-screen reduction is pre-sampler evidence only. D347
must not claim posterior validity.

Hidden-assumption risk: repeated deterministic improvements may chase local
kernel slope without reaching a usable mode. D347 must stop on bounded budget
and report the remaining family ledger instead of inventing convergence.

Environment risk: pydsge must use local cache directories; setup must reuse
D309 semantics.

Audit verdict: pass. The plan follows the current blocker evidence and remains
bounded and package-local.

## Runtime Budget

Default bounded runtime parameters:

- maximum rounds per seed: 16;
- maximum total posterior-kernel evaluations per seed: 4000;
- top directions per round: 24;
- step multipliers: `1.0`, `0.5`, `0.25`, `0.125`, `0.0625`.

## Stop Conditions

- Stop with `D347_APPENDIX_IJK_FAMILY_CONTINUATION_PASS` if all seeds clear the
  cloud screen.
- Stop with `D347_APPENDIX_IJK_FAMILY_CONTINUATION_PARTIAL` if at least one seed
  materially improves and remaining blockers are recorded.
- Stop with `D347_APPENDIX_IJK_FAMILY_CONTINUATION_BLOCKED` if setup or finite
  evaluation fails for all seeds.
