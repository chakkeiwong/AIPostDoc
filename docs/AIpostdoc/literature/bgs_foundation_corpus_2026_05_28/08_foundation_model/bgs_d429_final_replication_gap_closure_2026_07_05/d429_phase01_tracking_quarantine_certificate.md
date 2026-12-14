# D429 Phase 01 Tracking Quarantine Certificate

Date: 2026-07-05 HKT

## Purpose

This certificate resolves the Phase 01 fallback-review concern that Phase 02
could hide reliance on untracked or modified artifacts.

## Quarantine Rule

Until a later explicit tracking or diff-review gate accepts them, the following
artifact families are quarantined for final-surface authority:

| artifact family | current state | Phase 02 status |
| --- | --- | --- |
| D296 same-surface synthetic validation | untracked | may be cited only as quarantined background; cannot promote, reject, or certify a final surface |
| D386 ridge-spread bounded posterior diagnostic | untracked | may be cited only as quarantined background; cannot promote, reject, or certify a final surface |
| D288 full-draw Figure 4--5 evidence | tracked but modified | may be cited only after bounded diff review or as quarantined background |
| current committee report TeX/PDF/text | tracked but modified | may be cited only for D428 baseline language after diff review; cannot be final-surface authority |
| D429 current phase artifacts | untracked working artifacts | may govern current execution; not final scientific evidence until tracking decision is executed |

## Allowed Phase 02 Authority Basis

Phase 02 may use only:

- official RES main paper and appendix PDFs already tracked in git;
- tracked D285 package-local pydsge YAML, Dynare `.mod`, data, mode, bridge
  script, and bridge outputs;
- tracked D266/D270 published-result/source-output witnesses where the question
  is published-output provenance, not surface promotion;
- direct source/code inspection performed inside Phase 02 and preserved in
  Phase 02 artifacts;
- current D429 plan artifacts as execution-control records only, not scientific
  evidence.

## Frozen Candidate Set For Phase 02

Phase 02 may inspect exactly these candidate-surface classes:

1. restricted active-lambda paper-shadow;
2. full active-CBL/full-54;
3. total-CBL or liquidity-coefficient reparameterization;
4. no-CBL or zero-liquidity-effect robustness;
5. blocker-certified restricted reconstruction.

Any additional candidate discovered during inspection must be recorded as a
new node proposal and deferred unless it can be evaluated using the allowed
authority basis above.

## Stop / Deferral Rule

If a candidate requires D296, D386, modified D288, or modified report evidence
to be promoted or rejected, Phase 02 must defer that candidate and write a
tracking/diff-review prerequisite. It must not smuggle those artifacts into
the final-surface decision.

No git staging is performed by this certificate.
