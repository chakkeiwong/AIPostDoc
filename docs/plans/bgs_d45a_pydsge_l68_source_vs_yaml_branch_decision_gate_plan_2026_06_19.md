# BGS D45A pydsge L68 Source-vs-YAML Branch Decision Gate Plan

Date: 2026-06-19

Master-program row: `0.859EG`

## Objective

Use D44's semantic audit to decide the next executable debugging lane before any
longer pydsge sampler run. The decision centers on L68:

```text
D43 pydsge/YAML lane: L64-A / L68-B / EQ8-A
planning-leading Dynare candidate: L64-A / L68-A / EQ8-A
```

D45A must prevent model-identity drift. It should decide whether to continue
author-code replication on the YAML branch world, or create a branch-preserving
pydsge L68-A variant/alignment plan before comparing pydsge runtime evidence to
`cand_l64a_l68a_eq8a`.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Given D44's L68 mismatch, what is the next lane that best leads toward a credible final BGS model without conflating author-code mechanics with the planning-leading Dynare candidate? |
| exact baseline/comparator | D43 mechanics pass for official pydsge YAML `L64-A/L68-B/EQ8-A`; D44 semantic audit; D29 branch ledger; source-led delta atlas; Dynare planning-leading candidate `L64-A/L68-A/EQ8-A`. |
| primary criterion | Produce a decision matrix and select the next lane with explicit rationale, artifacts required, forbidden claims, and stop conditions. |
| veto diagnostics | choosing longer MCMC without naming the branch world; treating pydsge YAML as oracle; treating source-static L68-A as executable without a variant/alignment artifact; editing source YAML/data/model; deleting L68-B or L68-A; claiming final BGS model. |
| explanatory diagnostics | lane option table, endpoint-backward score, next-artifact requirements, non-claims. |
| not concluded | no branch truth, final BGS model, posterior validity, convergence, pydsge-Dynare equivalence, counterfactual, shock extraction, or headline QE claim. |
| preserving artifact | D45A decision gate package, close/readout/check records, and master-program update. |

## Options

| option | description | when appropriate |
| --- | --- | --- |
| `D45A-OPT1_AUTHOR_CODE_REPLICATION_LANE` | Continue pydsge as official YAML `L64-A/L68-B/EQ8-A`, with longer pilots labeled as author-code branch only. | Best if the immediate goal is reproducing author pydsge outputs and later comparing to paper results. |
| `D45A-OPT2_BRANCH_PRESERVING_L68A_VARIANT_LANE` | Build a reviewed package-local pydsge L68-A variant or equivalent alignment plan before using pydsge evidence for `cand_l64a_l68a_eq8a`. | Best if the immediate goal is final-model adjudication between source-static planning-leading candidate and author-code witness. |
| `D45A-OPT3_PARALLEL_TWO_LANE_PROTOCOL` | Maintain both lanes: author-code YAML L68-B sampler ladder and source-static L68-A variant/alignment ladder, with separate labels and no cross-claim. | Best if resources allow but requires more governance and runtime later. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D45A explicitly distinguishes D43 pydsge YAML from Dynare planning-leading candidate. |
| proxy metric risk | PASS: no sampler metric is a branch-promotion criterion here. |
| missing stop condition | PASS: D45A stops after decision gate; no runtime/model edit. |
| hidden assumption risk | PASS_WITH_LIMITS: both L68 branches remain live; gate chooses work order, not truth. |
| artifact-answer mismatch | PASS: decision matrix directly answers the next-lane question. |

Execution may proceed.

## Forbidden Claims And Actions

- No MCMC, posterior, counterfactual, shock extraction, IRF, or longer sampler
  run.
- No source YAML/data/model edit.
- No branch deletion.
- No claim that D43 validates `cand_l64a_l68a_eq8a`.
- No final BGS model or BGS correctness claim.
