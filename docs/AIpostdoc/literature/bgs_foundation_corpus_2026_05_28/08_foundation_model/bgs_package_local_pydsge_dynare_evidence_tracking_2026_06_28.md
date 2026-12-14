# BGS Package-Local Pydsge/Dynare Evidence Tracking Note

Date: 2026-06-28

## Purpose

This note records what must be retained in Git to support claims about the BGS
package-local pydsge repair path and the Dynare comparison bridge.

## Scope

The repaired BGS artifacts are package-local. The installed upstream libraries
were not edited in this repository:

- installed pydsge: `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge`
- installed emcwrap: `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/emcwrap`
- installed grgrlib: `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/grgrlib`

The retained evidence is instead in package-local copies, scripts, candidate
YAML/data/mode files, Dynare `.mod` bridge files, result summaries, logs,
reports, PDFs, and selected runtime backends under this foundation tree.

## Pydsge Repair Evidence

The pydsge repair claim is not an upstream source-code patch claim. It is a
package-local runtime compatibility and candidate-surface claim. The key
evidence families are:

- `bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/`
  - records the historical `pydsge`/`emcwrap` author-style lane;
  - installs in-process compatibility shims for numba/grgrlib/sympy-era API
    mismatches;
  - preserves copied local YAML/data/mode inputs and a bounded DIME probe.
- `bgs_d92_*` through `bgs_d96_*`
  - record reconstructed prior-transform, DIME, and boundary-geometry checks;
  - support the nonclaim that exact native author-transform parity was not
    proven.
- `bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/`
  - contains the B16 package-local pydsge candidate inputs, including the final
    YAML/data/mode surface used by later B16 diagnostics.

## Dynare Comparison Evidence

The Dynare comparison claim is restricted and bridge-specific, not a full BGS
truth or exact implementation-identity claim. The key evidence families are:

- `bgs_d55_pydsge_dynare_alignment_2026_06_20/`
  - early pydsge/Dynare alignment extraction.
- `bgs_d67_*` through `bgs_d74_*`
  - pydsge-Dynare matching update, setup/loglike preflight, log-kernel
    decomposition, data-window/filter alignment, measurement covariance parity,
    objective-accounting bridge, and final matched finite-family report.
- `bgs_d75_*` and `bgs_d76_*`
  - D75-D restricted candidate and D76 matched-H replay bridge, including
    `d76_d75d_matchedH_replay.mod`.
- `bgs_d90_*`
  - runnable restricted Dynare posterior protocol and its explicit posterior
    diagnostic blockers.

## Final Endpoint Evidence

The final accepted endpoint is the strong-tau-with-limits B16 endpoint, not a
full BGS truth claim and not a proven Dynare-B16 identity claim. The key
evidence families are:

- `bgs_d125_*` and `bgs_d127_*`
  - restricted fallback report and long-replicate evidence.
- `bgs_d132_*` and `bgs_d136_*`
  - B16 long-replicate and strong-tau continuation evidence.
- `bgs_d137_*` and `bgs_d138_*`
  - final reader-facing PDF/report and final code/doc gate audit.

## Required Nonclaims

- No upstream pydsge library source edit.
- No original BGS source YAML/data/model edit.
- No exact pydsge-Dynare implementation identity for the final B16 endpoint.
- No active `lamb_cbl` repair.
- No full Section 5 or full 54-parameter BGS truth.
- No shock extraction, counterfactual readiness, or QE/CBL headline replication.
- No claim that any published BGS result is wrong. Non-replication or a
  restricted endpoint only supports `published_claim_unverified_under_current_reconstruction`
  unless a separate published-result challenge dossier supplies a
  source-faithful minimal contradiction and rules out local implementation,
  data, prior, sampler, measurement, normalization, and environment
  explanations.
