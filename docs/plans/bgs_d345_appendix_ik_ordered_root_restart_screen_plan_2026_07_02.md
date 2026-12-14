# D345 Appendix I/K Ordered-Root Restart Screen Plan

Date: 2026-07-02

## Objective

Use D344's source-backed finding to run a bounded package-local screen of
ordered/asymmetric QE root initializations for Appendix I and Appendix K. The
goal is to determine whether the D341 repeated-root trap near 0.59 can be
escaped without source YAML edits and without launching posterior/MCMC.

## Starting Evidence

- D344 classified all Appendix I/K root pairs as
  `package_local_repeated_root_search_geometry_not_source_tie`.
- Source YAML uses the standard AR(2) root mapping.
- Published tables report distinct high roots near 0.87--0.93.
- D341 candidates are finite but remain pre-sampler with large positive
  root-pair local gains and equal root pairs.

## Evidence Contract

Scientific/engineering question: Does a source-backed asymmetric root restart
improve the Appendix I/K package-local mode-readiness surface enough to justify
a future bounded continuation/covariance plan?

Baseline/comparator: D341 Appendix I and Appendix K candidates and their final
cloud statistics.

Primary pass criterion: for at least one I/K restart candidate, the diagnostic
must produce a finite base evaluation and a complete local cloud with:

- finite cloud rate at least `0.95`;
- improving cloud rate below the D341 comparator for the same seed; and
- best remaining cloud gain below the D341 comparator for the same seed.

Diagnostics that veto promotion:

- any source YAML/data/model edit;
- nonfinite base evaluation;
- incomplete cloud caused by evaluator failure;
- worse improving cloud rate and worse best remaining gain than D341;
- loss of source-backed root asymmetry.

Diagnostics that explain only:

- absolute posterior-kernel gain relative to D341;
- match/mismatch to published root means;
- top remaining improvement directions after the restart.

Nonclaims:

- D345 is not a posterior mode, covariance, MCMC, sampler-readiness,
  Appendix I/K table/figure replication, or final BGS replication certificate.
- D345 does not prove the published paper wrong.
- D345 does not authorize source YAML edits.

Artifact preserving result:

- package-local script and tables under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d345_appendix_ik_ordered_root_restart_screen_2026_07_02/`;
- candidate JSON/NPZ only if a restart improves the declared cloud screen.

## Skeptical Plan Audit

Wrong-baseline risk: comparing to published posterior roots directly would
overclaim, because D345 is a local pydsge kernel screen. The correct comparator
is D341's package-local candidate and final cloud.

Proxy-metric risk: improved local cloud does not certify mode convergence or
posterior validity. D345 must report only mode-readiness nomination or blocker
preservation.

Hidden-assumption risk: high root values may improve proximity to published
tables while worsening the actual local kernel. The diagnostic must use
posterior-kernel and cloud checks as vetoes.

Environment risk: the evaluator must reuse D309/D341 setup semantics and set
package-local `MPLCONFIGDIR` and `NUMBA_CACHE_DIR`.

Artifact adequacy: a run is useful only if it records each tested restart,
root values, kernel components, cloud statistics, and route decision.

Audit verdict: pass. The plan follows directly from D344 and remains bounded,
source-backed, package-local, and non-sampler.

## Candidate Restarts

For each Appendix I/K seed, test a small fixed grid:

- `published_mean`: root values from the published table used in D344;
- `published_swapped`: swap the two roots within each family to check label
  symmetry;
- `yaml_calibration`: root values from the package-local YAML calibration;
- `hybrid_mid_high`: halfway between D341 repeated-root values and the
  published means.

## Stop Conditions

- Stop with `D345_ORDERED_ROOT_RESTART_NOMINATES_CANDIDATE` if a restart
  improves the cloud screen and writes a candidate artifact.
- Stop with `D345_ORDERED_ROOT_RESTART_BLOCKED` if all restarts fail the primary
  pass criterion or veto diagnostics.
- Do not proceed to covariance, MCMC, or Appendix replication without a
  successor plan.
