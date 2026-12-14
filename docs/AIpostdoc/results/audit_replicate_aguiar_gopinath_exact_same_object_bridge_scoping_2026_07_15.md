# Aguiar-Gopinath Exact-Same-Object Bridge Scoping Result

Date: 2026-07-15

Milestone: `arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping`

Verdict:
`POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED`

## Outcome

The ten theoretical point moments in Aguiar and Gopinath (2007), Table 5
panel A, specification 1 now have a row-complete, source-grounded computational
map. The preferred bridge is to solve the normalized model at first order,
reconstruct nonstationary log output, consumption, and investment with
`G_(t-1)`, apply the two-sided HP filter with lambda 1600 in the frequency
domain, and integrate the filtered spectra to obtain population variances,
lag-one autocovariances, and contemporaneous cross-covariances. Unfiltered
output-growth moments follow from
`Delta log(Y_t) = Delta log(yhat_t) + g_(t-1)`.

This route directly targets population point moments and removes the Monte
Carlo error inherent in the accepted `full_v3` comparator. It is ready for a
separately authorized implementation test, not implemented or executed here.

The complete printed Table 5 object remains blocked. The paper says its
parenthetical model standard errors use the delta method, but the corpus lacks
the Table 4 parameter covariance matrix and historical Jacobian convention.
Marginal parameter standard errors do not identify those covariance terms.
Mexico specification-1 mean growth is also ambiguous: the paper sends
nonestimated parameters to Table 3, which omits `mu_g`, while Pfeifer imports
the fully estimated column-4 value of 0.66 percent. That value is retained only
as a labeled transfer hypothesis with sensitivity checks.

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Select spectral population point-moment bridge and close scoping | Pass: all ten point rows have a paper-grounded observable, transformation, population operator, and scaling rule | Pass at scoping: no finite-simulation promotion, no hidden 512-grid default, no author-code overclaim, no empirical substitution, no implementation/runtime | Specification-1 `mu_g`; historical integration convention; missing parameter covariance and delta-method convention | Seek a separate exact Tier C authorization for the frozen point-moment implementation contract | Numerical agreement, complete printed Table 5 replication, paper correctness, author-runtime identity, GMM/data replication, publication readiness, universal capability, or product readiness |

## Candidate Verdict

The source-faithful spectral bridge ranks first because the paper explicitly
states first-order log-linear solution, `G_(t-1)` reconstruction, theoretical
moments from solution coefficients, HP-filtered business-cycle levels, and
unfiltered output growth. The required spectral integration is a reviewed
mathematical consequence of those statements, not a recovered historical
algorithm.

Historical author code/runtime ranks second. A verified Table 5 program could
supersede or refine the reconstruction, but bounded public search recovered
only an official working-paper/GHH illustration and the existing third-party
published-paper reconstruction. Failure to recover author code is not evidence
that it does not exist.

Empirical data/GMM reconstruction ranks third for this narrow question. It is
scientifically valuable but targets a different object and requires a new
human scope, data-vintage contract, transformation audit, instruments, and
weighting evidence.

## Default And Assumption Audit

- `beta=0.98` is the paper-primary branch; Pfeifer's `1/1.02` value is at most
  an explanatory comparator.
- `mu_g=log(1.0066)` is a transfer hypothesis, with explanatory sensitivity at
  `log(1.0051)` and `log(1.0081)`; none is silently promoted as an uncontested
  specification-1 paper fact.
- first-order solution, `G_(t-1)` timing, HP lambda 1600, unfiltered growth,
  and NX as an output share are source requirements.
- Dynare's documented 512-point filtered-theoretical-moment grid is a software
  convenience, not a scientific default. The future run must demonstrate
  rowwise convergence on a doubling ladder.
- the accepted `full_v3` finite simulation is explanatory only; it cannot
  validate or select the same-object bridge.
- delta-method standard errors remain blocked rather than approximated from a
  diagonal covariance matrix.

## Independent Review

Claude Opus at max effort completed a bounded read-only primary review of the
five scoping artifacts and named source spans. No fallback was used. It
returned:

```text
VERDICT: AGREE
```

The reviewer specifically accepted the lagged trend transfer, HP
cross-spectrum treatment, output-growth identity, ten-row completeness,
default classifications, numerical diagnostics, and authority boundary. The
review record is
`docs/reviews/audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_review_bundle_2026_07_15.md`.
This is a review witness, not scientific proof or implementation authority.

## Artifact Inventory

| Artifact | Role |
| --- | --- |
| `07_derivation_notes/table5_theoretical_moment_operator_map.md` | State-space, trend, HP, growth, and ten-row population operators |
| `07_derivation_notes/exact_same_object_candidate_evidence_matrix.md` | Ranked evidence classes, candidates, falsifiers, and scientific verdict |
| `07_derivation_notes/theoretical_moment_default_assumption_ledger.md` | Provenance, failure modes, early diagnostics, and promotion status |
| `03_code_and_replication_sources/exact_same_object_public_search_record.md` | Durable public-source access/search evidence and nonclaims |
| `07_derivation_notes/table5_theoretical_point_moment_bridge_contract.md` | Frozen future evidence contract and exact authorization surface |
| `docs/reviews/audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_review_bundle_2026_07_15.md` | Bounded review contract and `AGREE` record |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `e265fa43126d27cc1da1ac6075f36a6cb1a29d97` |
| Commands | Static source inspection with `rg`, `sed`, `nl`, `sha256sum`; lane and parent mission-control validators; bounded Claude read-only review via the approved worker wrapper |
| Environment | Repository Python 3 for validators; shell text inspection; no install |
| CPU/GPU status | No numerical/model process; no GPU detection or initialization; CPU/GPU not applicable to static scoping |
| Data version | Primary extract SHA-256 `4dc4514750f3103112184c920f972c55d27227a0241b173af7410747c247f702`; pinned Pfeifer model SHA-256 `4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07` |
| Random seeds | N/A; no stochastic run |
| Wall time | Not captured as a single wrapped command; static scoping limitation |
| Output artifacts | Five corpus scoping artifacts, one review record, and this consolidated result |
| Plan | `docs/plans/audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_2026_07_15.md`, SHA-256 `dca82b2e81601e9e40e869a9cf34833129837a809aafdd438ad007412c896d4e` |
| Result | `docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_2026_07_15.md` |

## Local Verification

- both lane and repository-level mission-control validators accepted with no
  errors or warnings;
- the focused mission-control/scientific-frontier suite passed `72/72`; and
- the full Audit-Replicate suite passed `493/493` in 74.08 seconds.

These were static/controller tests only. They did not execute Dynare, Octave,
MATLAB, a scientific model, a target-paper numerical comparison, network, or
GPU work.

## Ledger Separation

- Engineering correctness: source anchors, row inventory, hashes, artifact
  boundaries, and mission-control validation are inspectable. No solver or
  implementation correctness is claimed.
- Numerical validity: no numerical result was produced. The future contract
  requires synthetic state-space agreement, zero-frequency checks, covariance
  checks, determinacy/stability checks, and grid convergence before any point
  moment is interpreted.
- Scientific interpretation: the spectral bridge is the strongest defensible
  same-point-object reconstruction. Exact historical identity, printed
  standard errors, and `mu_g` provenance remain uncertain.

## Negative-Result Classification

The inability to recover complete printed Table 5 is a source-evidence
failure, not an implementation failure and not evidence against the economic
model. It weakens only a complete exact-replication claim. The ten point
moments remain viable through the selected spectral bridge. Recovery of the
parameter covariance matrix, author code, or a documented delta-method
convention would rescue the printed-standard-error layer.

## Post-Run Red Team

Strongest alternative explanation: the proposed operator may be a modern,
mathematically natural population analogue while the authors used a different
finite frequency grid, state augmentation, or endpoint convention. The paper's
compressed description cannot establish historical byte-for-byte algorithm
identity.

What would overturn the decision: verified author code with a materially
different operator; a mathematical defect in the lagged trend/HP transfer; or
failure of independently extracted state-space and grid-convergence checks
under the frozen contract.

Weakest evidence: `mu_g` for specification 1 and the complete delta-method
uncertainty layer. Neither may be repaired by silently importing column-4
values or diagonal covariance assumptions.

## Handoff And Authority Boundary

Milestone 12 closes `complete_with_limits`. The next frontier is an explicit
human decision on whether to authorize implementation of the frozen
theoretical point-moment bridge contract. This scoping result does not
authorize source/model authoring, state-space extraction, Dynare/Octave/model
execution, numerical integration treated as scientific evidence, another
branch/retry, empirical-data work, install, network, GPU, publication,
commit/push, destructive action, or claim/default/product promotion.
