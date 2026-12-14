# Backward Citation Closure Ledger

Date: 2026-07-29

This is a bounded technical triage of the 39 references in the primary
Maliar--Maliar--Winant (2021) Crossref record and rendered PDF. It is not a
complete backward survey. Six rows were selected because they cover distinct
roles needed by the research question.

| Source | Stable identity | Role | Why technically relevant | Source status | Current use | Non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| Aruoba, Fernandez-Villaverde, Rubio-Ramirez (2006) | DOI `10.1016/j.jedc.2005.07.008` | CLASSICAL_COMPARATOR | Accuracy and method comparison for dynamic equilibrium solvers | OpenAlex identity; closed OA location; publisher PDF attempt returned `429` | Comparator criteria and independent reference rationale | Not technically read in this pass |
| Judd, Maliar, Maliar (2011) | DOI `10.3982/QE14`; Econstor handle `10419/150320`; local SHA-256 `fac66df60c62dc0ce150efd3d4389dd6f1a6a7519ec0bdb34ed4d6cd0635eeea` | INTEGRATION_ACCURACY | Shows finite-simulation error and integration design materially affect solution accuracy | Public Econstor PDF inspected, 39 pages | Supports batch/integration and held-out accuracy hypotheses | Does not establish a neural-solver ranking |
| Maliar, Maliar (2015) | DOI `10.3982/QE364`; repository handle `10045/50907` | SIMULATION_PROJECTION_COMPARATOR | Closest predecessor for mixing simulated state coverage with projection/integration | OpenAlex identity and public handle inspected; direct PDF not recovered | Supports state-design and integration ablation rationale | Technical source copy remains blocked |
| Judd, Maliar, Maliar (2017) | DOI `10.3982/ECTA12791` | ERROR_STANDARD | Source for numerical error bounds and direct accuracy alternatives | OpenAlex identity; OA supplement location recorded; article not locally recovered | Supports independent-reference and error-bound diagnostics | No claim about exact local implementation |
| Azinovic, Gaegauf, Scheidegger (2022) | DOI `10.1111/iere.12575`; working DOI `10.2139/ssrn.3393482` | NEURAL_COMPETITOR | Closest post-2021 equilibrium-network comparator | OpenAlex/Crossref identity; publisher PDF returned `403`; no local technical copy | Candidate competitor for later source inspection | Not technically read in this pass |
| Winberry (2018) | DOI `10.3982/QE740`; Econstor handle `10419/217124`; local SHA-256 `71fb9d647fa5a42bd4daa6eb0477f9cf07df2f9e7983422552665a7e33cfe000` | ESTIMATION_BRIDGE | Connects reduced distribution representations to Bayesian estimation and MCMC | Public Econstor PDF inspected, 30 pages | Supports downstream likelihood/posterior criterion | Not a neural AiO method |

## Triage Of Remaining References

The remaining 33 rows are retained in the primary Crossref record and remain
uninspected or background-only. They include foundational dynamic programming,
heterogeneous-agent, complementarity, neural, and reinforcement-learning
sources. They must not be silently treated as irrelevant. Row-level reasons for
deferral are: background-only for the present estimator target, duplicate role
relative to a selected source, or deferred until a candidate family requires
the source.

## Decision

The ledger is sufficient for a bounded baseline and for nominating hypotheses.
It is not sufficient for selecting literature-supported improvement families or
for calling the eventual document a complete literature survey.
