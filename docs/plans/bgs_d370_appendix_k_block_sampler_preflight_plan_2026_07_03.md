# BGS D370 Plan: Appendix K Block Sampler Preflight

Date: 2026-07-03 HKT

## Objective

Use D369's failure-family classification to test a source-safe block sampler
preflight for Appendix K. D370 asks whether family-block updates can improve
full-54 sampler mechanics relative to the broad incoherence seen in D368.

D370 is not a publication-grade posterior run. It is a bounded block-sampler
preflight and short mechanics diagnostic.

## Starting Evidence

- D368 full-54 chains were finite and moving, but only `8/54` dimensions passed
  the split-chain proxy.
- D369 classified broad incoherence across persistence, nominal/real rigidity,
  shock-scale, measurement/steady-state, financial/CBL, policy/spread-rule, and
  QE-root families.
- D369 recommended a transformed/block full-54 sampler, not simply longer
  random-walk chains.

## Evidence Contract

Question: Do source-safe family-block updates make Appendix K full-54 mechanics
more coherent than the D368 all-at-once random-walk diagnostic?

Primary pass criteria:

- Block proposal clouds pass finite/source-guard gates for every block.
- A bounded block-update sampler runs four chains to completion.
- Stored log probabilities are finite and chains move in every block.
- Source-root guard rejection remains at most `0.05`.
- R-hat proxy pass fraction improves over D368's `8/54`, with the target floor
  `20/54` for a "block preflight improvement" verdict.
- No final convergence claim is made unless the much stronger `80%` pass
  fraction is met, which is not expected here.

Veto diagnostics:

- Any block has finite cloud rate below `0.75` or guard rejection above `0.10`.
- Block sampler has zero movement in a material block.
- Root-gap collapse.
- Best gain over D361 exceeds `2.0`.
- Treating D370 as final posterior convergence or Appendix replication.

## Default And Assumption Audit

Block families:

- Provenance: D369 failure-family classifier.
- Justification: D368 failed broadly by family, so block scheduling is the
  closest delta from the evidence.
- Failure mode: family blocks may still ignore cross-family posterior
  correlations.
- Early diagnostic: compare R-hat pass fraction to D368, not to a final
  convergence standard.
- Promotion status: preflight hypothesis.

Block scales:

- Provenance: D366 proposal covariance and D368 acceptance/finiteness.
- Justification: use conservative family scales to maintain finite movement.
- Failure mode: too small scales may improve acceptance without solving
  mixing.
- Early diagnostic: movement per block and R-hat proxy improvement.
- Promotion status: diagnostic setting.

## Skeptical Plan Audit

D368's failure was not a setup/runtime failure; it was incoherence across many
parameters. A block sampler is justified, but a short block preflight can only
show improvement or lack of improvement. It cannot certify final posterior
validity.

Audit verdict: pass. Execute bounded block-sampler preflight.

## Planned Steps

1. Load D361 candidate, D366 proposal, D368/D369 diagnostics.
2. Define parameter blocks by D369 families.
3. Test per-block proposal clouds.
4. If block clouds pass, run four bounded block-update chains.
5. Compute block movement summaries, R-hat proxy, watched spreads, and route.
6. Write phase result and next-debug recommendation.

## Stop Conditions

- Stop as blocked on setup/alignment failure.
- Stop after cloud blocker without running sampler.
- Stop as weak/partial if block sampler runs but does not improve D368.
- Stop before publication-grade posterior inference, Appendix replication, or
  final BGS truth claims.
