# E06: Dynare Bridge And Same-Surface Claim Ladder

## Background

Dynare entered the project as an independent executable discipline. It forced
the model to be written explicitly in a `.mod` object and made measurement
equations, observables, parameters, data, and likelihood accounting visible.
But Dynare was not the original author package. A Dynare match could support
same-surface implementation consistency without proving full BGS truth.

## Chronology

Early debugging tried to make many candidate surfaces run. The bridge became
scientifically useful only when it narrowed itself: compare pydsge and Dynare
on the same declared surface, same data, same parameter ordering, same mode,
same measurement covariance, and same likelihood accounting. D139A established
an older B16 bridge. D285 later gave the active-lambda multipoint bridge.
D296 gave synthetic same-surface parity with near-zero residuals on generated
data. The strongest claim was local and bounded: the retained restricted
active-lambda surface could be represented consistently across pydsge and
Dynare for specified tests.

## Artifacts Inspected

- `M04_dynare_bridge_and_same_surface_likelihood.md`
- `d56d_dynare_pydsge_matching_diagnostics.md`
- `d67_matching_update_report.md`
- `d139a_phase_result.md`
- `d285_phase_result.md`
- `d296_phase_result.md`
- `d296_synthetic_parity_summary.tsv`
- `d285_multipoint_likelihood_bridge.tsv`
- `d63_candidate_mh40_dynare_stdout.log`

## User Critique

The senior PI wanted a defensible route to final code and document, not a
collection of successful runtime fragments. A same-surface bridge helps only
if its claim is precise: what matches, under which surface, over which data,
with which tolerances, and what remains outside the claim.

## Failure Mechanism

Dynare can print authoritative-looking output even for tiny mechanics runs.
pydsge can load and evaluate a candidate that is not the final paper object.
Without a claim ladder, the agent is tempted to promote finite likelihoods,
posterior-looking tables, or bridge parity into stronger scientific claims.

## Repair

The bridge must be narrated as an evidence ladder: environment setup,
observable/data matching, parameter mapping, deterministic mechanics, actual
data likelihood comparison, synthetic parity, posterior mechanics, and
publication-result comparison. Each rung has its own claim rights and vetoes.

## Lesson

Cross-implementation agreement is powerful only when local, named, and
bounded.

## Design Implication

The controller needs an `evidence_class_ledger`. A bridge artifact must state
whether it supports parser parity, mechanics parity, likelihood parity,
synthetic recovery, posterior convergence, or publication replication. It may
not speak outside its rung.

## Falsifier

If full pydsge/Dynare identity were later proven over the entire BGS parameter
and model surface, this local-claim emphasis would become conservative. The
current evidence does not support that stronger conclusion.

## Deep Substrate Merge For V32/V33

The deep substrate gives E06 its claim ladder.

- `deep_episode_dossiers/M04_dynare_bridge_and_same_surface_likelihood.md`
  records same-surface likelihood as a bounded claim, not a global proof.
- `deep_episode_dossiers/M14_synthetic_data_recovery_and_validation.md`
  records that synthetic parity, known-truth recovery, amplitude feasibility,
  and posterior recovery are distinct rungs.
- `deep_episode_dossiers/M20_pydsge_yaml_runtime_compatibility_and_setup.md`
  records that pydsge preflight rows nominate candidates but do not certify
  same-surface scientific equivalence.

For V32, E06 supports the chapters on pydsge/Dynare executable witnesses and
proxy promotion. The bridge should be praised precisely because it became
modest: it proved important local consistency and refused to impersonate full
BGS truth.
