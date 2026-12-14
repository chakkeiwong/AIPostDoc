# BGS Foundation Execution Plan

Date: 2026-05-23
Objective-output contract: `foundation_layer`
Package path: `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/`

## Objective

Build a canonical foundation layer before Snapshot 07 rewriting. The foundation teaches a standard
New Keynesian DSGE model with a ZLB/occasionally-binding-constraint layer and then maps BGS
QE/banking objects as extensions, deviations, or open gaps.

## Evidence Contract

Question:

Can a macro-finance reader learn a canonical no-QE baseline before reading BGS-specific QE and
banking variations?

Baseline/comparator:

Snapshot 06, which starts from BGS artifact packets and later explains mechanisms. Snapshot 07 must
instead start from a foundation spine and then treat BGS as variation.

Primary criterion:

The package contains `foundation_chapters.tex`, `notation_contract.md`,
`source_latex_code_alignment_matrix.md`, `project_extension_map.md`, and a baseline
`baseline_model.mod` or certificate. The foundation chapters explain the baseline model before BGS
variation.

Veto diagnostics:

- literature survey without foundation chapters;
- LaTeX foundation without code/model alignment;
- code/model artifact without source-to-LaTeX alignment;
- Snapshot 07 rewriting before this package is written;
- BGS treated as baseline instead of variation.

Explanatory-only diagnostics:

- exact canonical `.mod` run status;
- source coverage gaps that do not prevent a teachable baseline;
- whether the baseline is minimal rather than full Smets-Wouters scale.

Not concluded:

- BGS correctness;
- implementation-ready Dynare model;
- solved OBC runtime;
- posterior or likelihood readiness;
- thesis-grade completion.

Artifact preserving result:

`final_foundation_report.md`.

## Assumption And Default Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Canonical spine = NK + ZLB/OBC + financial-intermediary extension | BGS introduction cites ZLB, GK-style banking, and QE channel; YAML and Appendix C include SW-style real/nominal blocks and banking equations | This is the closest teachable foundation for BGS without making BGS itself the baseline | Foundation too broad or eclectic | Candidate registry compares alternatives and records why no single source dominates | reviewed default |
| Baseline `.mod` is didactic/unrun | User forbids pydsge and package installs; Dynare runtime not assumed | Gives executable discipline without claiming implementation readiness | Reader may confuse with certified model | Header and gate mark it as unrun instructional baseline | convenience baseline |
| BGS YAML is witness, not ground truth | Local source manifest | Prevents code from overriding paper/economic derivation | Snapshot 07 could inherit YAML bugs | Alignment matrix marks YAML as project variation | reviewed default |
| Snapshot 07 rewrite after foundation package even if coverage is partial | Explicit PI override | Produces a better artifact despite Snapshot 06 disaster | Foundation weakness may propagate | Coverage gate labels limitations and non-claims | hypothesis |

## Selected Foundation Stack

1. Smets-Wouters/New Keynesian sticky-price/sticky-wage baseline for the real and nominal core.
2. Guerrieri-Iacoviello OccBin/ZLB logic for piecewise monetary-policy constraints.
3. Gertler-Karadi-style financial-intermediary incentive constraint and net-worth channel.
4. BGS QE paper and YAML as project-specific variation with central-bank asset purchases,
   banking/liquidity extensions, and nonlinear Bayesian/OBC implementation.

## Stop Condition

Proceed to Snapshot 07 rewriting after all required package files exist, `foundation_coverage_gate.md`
records the honest coverage status, and `final_foundation_report.md` states what is and is not
certified.

