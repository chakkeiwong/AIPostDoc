# Node Report: CH-DYN-SS-01

Node: `CH-DYN-SS-01`
Primary family: Dynare diagnostic portfolio
Target chapter: Dynare candidate portfolio and implementation-readiness gate
Target class: `mod_candidate_promotion`
Disposition: `expanded_with_badge_children`

## Research Question

What exact steady-state and promotion evidence is missing before the lead diagnostic branch
`bgs-branch-iter07-b` can move beyond diagnostic status?

## Source Witnesses

1. `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`
   reports source parse `ok`, equation/variable count `75/75`, timing `ok`, and residual smoke
   `73 equations ok, 2 unsupported, max residual 0.0`.
2. `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`
   contains placeholder parameter assignments and zero `initval` entries.
3. `docs/FullRealLifeCaseStudy/09_review_loops/overnight_ucb100_2026_05_19/mod_candidate_portfolio_update.md`
   says no candidate is implementation-ready and identifies the blocked badges:
   steady state, determinacy, OBC runtime, data contract, and likelihood readiness.
4. `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md` reports 17 branch
   reports and 14 generated diagnostic `.mod` files.

## Badge Audit

| Badge | Current status | Evidence | Promotion implication |
| --- | --- | --- | --- |
| parse | `pass_static` | branch report says source parse ok | supports diagnostic candidate only |
| count | `pass_static` | branch report says 75/75 | supports source-parity candidate only |
| timing | `pass_static` | branch report lists forward-looking variables | supports static timing badge only |
| residual | `partial_static` | zero-placeholder smoke has two unsupported equations | cannot promote to steady-state badge |
| steady_state | `blocked` | zero initvals and placeholder parameters are not an admitted steady state | child node required |
| determinacy | `blocked` | no admitted steady state or solution run | child node required after steady state |
| OBC_runtime | `blocked` | model uses `r=rn` placeholder; OBC runtime not validated | child node required |
| data_contract | `blocked` | observable/state covariance not instantiated | child node required |
| likelihood_readiness | `blocked` | no solved state-space/reference likelihood | not attempted |

## Artifact Deltas

### DYN-DELTA-01: Static Badge Separation

The branch now has a clearer separation between badges that are genuinely supported and badges that
remain blocked. Parse, count, and timing are static-diagnostic badges. They do not imply steady
state, determinacy, runtime OBC, data contract, likelihood readiness, or TFP readiness.

### DYN-DELTA-02: Placeholder Initvals Are Not Steady-State Evidence

The lead `.mod` branch assigns many parameters to placeholder values and sets initvals to zero.
This can be useful for parser/residual smoke testing, but it is not a branch-specific steady-state
derivation. The steady-state badge must require either a symbolic steady-state map, a calibrated
steady-state vector with source-cited assumptions, or an explicit no-steady-state certificate.

### DYN-DELTA-03: Determinacy Is Downstream Of Steady State

Determinacy cannot be ranked before the branch has an admitted steady state and solved linear
system. Therefore `CH-DYN-DET-01` is not a sibling to the current work; it is a child node whose
entry condition is a passed or precisely blocked steady-state node.

### DYN-DELTA-04: OBC Runtime Badge Is Orthogonal To Static Count

The static source-parity branch uses `r=rn`, which is consistent with a pydsge-style constrained
variable placeholder but cannot certify lower-bound behavior. OBC runtime validation needs a
separate typed complementarity/runtime path.

### DYN-DELTA-05: Data Contract Badge Must Reference Observable Ordering

The YAML observable list and final CSV column list differ: YAML declares 11 observables while the
final CSV has 17 semicolon-delimited columns including date and auxiliary/variant series. This
blocks data-contract promotion until included/excluded/auxiliary policy is fixed.

### DYN-DELTA-06: No New Branch Proliferation

No new `.mod` file is created by this node because the frontier problem is not a missing candidate
file. The existing portfolio already contains 14 diagnostic candidates. The correct action is badge
promotion/demotion, not branch proliferation.

### DYN-DELTA-07: Lead Candidate Rank

`bgs-branch-iter07-b` remains the lead broad diagnostic candidate because it has source parity,
static timing, and broad block coverage. Its rank is diagnostic-only because every dynamic/runtime
promotion badge remains blocked or partial.

### DYN-DELTA-08: Reduced Candidate Rank

`bgs-branch-iter05-a` remains useful as a reduced financial/QE closure slice. It should be used as a
mechanism microscope, not as the lead full-branch candidate.

### DYN-DELTA-09: OBC Fixture Rank

The three OBC fixture candidates are not competitors for full-model implementation. They are
semantic fixtures that separate literal max, product-zero arithmetic, and pydsge placeholder worlds.

### DYN-DELTA-10: No-Mod Certificate Rule Refined

For future implementation-relevant child nodes, a no-mod certificate is valid only if the node
cannot specify an honest diagnostic world. It is not valid merely because the branch is uncertain.

## Child Nodes

| Child | Entry condition | Purpose |
| --- | --- | --- |
| `CH-DYN-SS-01a-PARAMFUNC-PARITY` | current node admitted as badge audit | derive/check steady-state parameter functions from YAML `parafunc` |
| `CH-DYN-SS-01b-STEADY-VECTOR` | parameter-function map exists | build explicit branch steady-state vector or no-steady-state certificate |
| `CH-DYN-DET-01` | steady-state vector admitted | attempt safe determinacy badge or precise block |
| `CH-DYN-DATA-01` | data contract node admitted | map observables/states/covariance to branch |

## Claim Status Changes

- `bgs-branch-iter07-b` is strengthened as lead diagnostic candidate.
- `bgs-branch-iter07-b` is not promoted to implementation-ready.
- The steady-state blocker is now narrowed to parameter-function parity plus steady-vector
  construction.

