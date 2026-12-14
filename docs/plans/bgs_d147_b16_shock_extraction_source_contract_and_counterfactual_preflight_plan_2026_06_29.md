# BGS D147 B16 Shock-Extraction Source Contract And Counterfactual Preflight Plan

Date: 2026-06-29

## Objective

Continue from D146 by deciding whether the finite one-entry shock-domain repair
is scientifically admissible. D146 showed that the D144 B16 extracted baseline
simulation fails under the original residual path, but that changing only
`e_u` at time `140` makes the full manual transition path finite with zero
flags. D147 must not promote that repair merely because it is numerically
convenient. It must first inspect the source/code contract for shock extraction
and then run only source-backed follow-on diagnostics.

## Evidence Contract

Question: Does the D146 finite baseline candidate follow from a defensible
shock-extraction/admissibility contract, or should the rank-0 extracted draw be
rejected or re-extracted before any counterfactual mask is trusted?

Baseline and comparators:

- D144 saved B16 extracted arrays and selected parameter vector;
- D145 one-step localization of the nonlinear financial-block failure;
- D146 finite manual-loop variants that change only residual shocks;
- author estimation script calling `mod.extract(..., bound_sigma=6)`;
- installed `pydsge`, `econsieve.npas`, and `grgrlib.cmaes` sources in the
  BGS py38 environment.

Primary decision criterion:

- D147 may nominate a counterfactual-preflight candidate only if the source/code
  inspection explains why the transformed shock path is defensible as one of:
  draw rejection, strict extraction-domain repair, bounded shock-domain
  clipping/truncation, or explicit nonfinal sensitivity analysis.

Veto diagnostics:

- treating `bound_sigma=6` as a hard raw-shock cap without checking the source;
- treating finite simulation as correctness;
- running counterfactual masks before a source-contract verdict exists;
- editing source YAML/data/model files;
- paper-error, committee-readiness, or independent-replication claims.

Explanatory diagnostics:

- compute shock magnitudes in innovation units and in parameter-sigma units;
- inspect whether `econsieve.npas` and `grgrlib.cmaes` impose a hard unit-box
  constraint by default;
- compare original, D146 one-entry finite candidates, and any source-backed
  strict-domain candidate under the manual `t_func` loop;
- if and only if the source-contract verdict accepts a nonfinal finite
  candidate, run a tiny manual-loop counterfactual mask preflight with clear
  nonclaims.

Nonclaims:

- no final BGS truth;
- no committee submission readiness;
- no independent counterfactual replication unless later gates pass;
- no active `lamb_cbl` repair;
- no synthetic correctness;
- no source YAML/data/model edit;
- no claim that the published BGS result is wrong.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D144 rank-0 draw | D144 selected highest-log-prob unique finite B16 draw | current live blocker comes from this exact draw | single draw may be nonrepresentative or extraction-fragile | compare shock units and source contract before mask run | baseline |
| manual `t_func` loop | D145/D146 showed high-level `mod.simulate` can segfault | safer localized transition diagnostic | may differ from final pydsge interface semantics | record method and nonclaim; inspect simulate crash separately later | diagnostic |
| `bound_sigma=6` source contract | author script | author-facing extraction call | may not be a hard cap if CMA-ES is unconstrained | read installed `npas.py` and `optimize.py`; compute coordinate units | hypothesis |
| shock clipping/truncation | D146 diagnostic variants | finite-path candidate only | can fabricate counterfactual evidence | require source-contract verdict and label as nonfinal unless justified | hypothesis |
| no Dynare runtime in D147 | D143-D146 blocker is extracted pydsge shock path | avoids mixing model-surface alignment with shock admissibility | could defer final pydsge-Dynare gate | ledger next action after D147 | reviewed scope |

## Skeptical Plan Audit

Wrong-baseline risk: D147 uses D144 arrays and D146 variants, not a newly
selected posterior draw.

Proxy-metric risk: Finite paths are only admissibility diagnostics. They do not
establish posterior validity, counterfactual replication, or paper correctness.

Missing-stop-condition risk: Stop after source-contract decision, optional tiny
manual-loop mask preflight if allowed, phase result, gap ledger, and senior-PI
readout.

Unfair-comparison risk: Any variant that changes more than the source-backed
shock-domain rule is explanatory only and cannot outrank the original.

Hidden-assumption risk: The author script suggests `bound_sigma=6`, but source
inspection is needed because `npas` may scale optimizer coordinates without
constraining them.

Environment mismatch risk: Default Python lacks `pydsge`; source/run commands
must use the BGS py38 environment or the existing D132/D91 compatibility shim.

Artifact-answer mismatch risk: A counterfactual output produced before the
source-contract verdict would not answer whether the baseline shock path is
legitimate.

Audit verdict:

```text
D147_PLAN_AUDIT_PASS_FOR_SOURCE_CONTRACT_FIRST_DIAGNOSTIC
```

## Work Order

1. Capture installed source witnesses for `pydsge.filtering.extract`,
   `econsieve.npas`, `grgrlib.optimize.cmaes`, and `pydsge.tools.simulate`.
2. Compute D144/D146 shock magnitudes in raw units, sigma units, and NPAS
   optimizer-coordinate units.
3. Decide whether `bound_sigma=6` was a hard extraction bound, a scale
   heuristic, or an ambiguous contract.
4. If source contract supports a finite diagnostic candidate, run a tiny
   manual-loop counterfactual mask preflight on original and accepted candidate
   paths. Otherwise, stop with exact blocked next nodes.
5. Write D147 result, node card, gap ledger update, and senior-PI readout.

## Allowed

- package-local scripts and outputs;
- source/code inspection;
- bounded manual-loop baseline and tiny manual-loop mask diagnostics;
- Claude read-only review if needed and available;
- node cards, gap ledger, and phase result.

## Forbidden

- source YAML/data/model edits;
- source package edits;
- branch deletion;
- unbounded posterior/MCMC;
- high-level `mod.simulate` promotion after known segfaults;
- final BGS truth, paper-error, or committee-readiness claims.

## Close Criteria

Accepted nonfinal preflight candidate:

```text
D147_SHOCK_EXTRACTION_CONTRACT_ACCEPTS_NONFINAL_COUNTERFACTUAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS
```

Blocked:

```text
D147_SHOCK_EXTRACTION_CONTRACT_BLOCKS_COUNTERFACTUAL_PREFLIGHT_WITH_EXACT_NEXT_NODES
```
