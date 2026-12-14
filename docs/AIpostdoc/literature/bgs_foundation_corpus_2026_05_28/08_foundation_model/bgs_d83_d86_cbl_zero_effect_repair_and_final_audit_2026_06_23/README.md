# BGS D83-D86 CBL Zero-Effect Repair Package

Date: 2026-06-23

Purpose: resolve the D82 CBL zero-effect source/code ambiguity, build only
source-backed package-local variants, run bounded diagnostics if gates pass,
and produce a final audited report or exact blocked report.

This package is not an overall BGS completion claim.

Nonclaims:

- no source YAML/data/model edits;
- no full 54-row BGS model claim;
- no active `lamb_cbl` estimation repair unless a new source-backed
  parameterization passes gates;
- no posterior convergence or economic comparison unless explicit gates pass;
- no shock/counterfactual or QE headline claim.

Key directories:

- `node_cards/`: source-backed hypothesis nodes;
- `run/`: scripts and machine-readable diagnostics;
- `local_inputs/`: package-local `.mod`, data, and mode copies;
- `rendered/`: final PDF report.
