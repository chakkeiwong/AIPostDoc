# D429 Phase 02 Result: Final Surface Authority

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE02_FINAL_SURFACE_AUTHORITY_PASS_WITH_RESTRICTED_SURFACE_OF_RECORD
```

## Decision

The current frozen evidence supports the restricted active-lambda paper-shadow
surface as the live surface of record. It does not support promotion to a final
full-BGS active-CBL/full-54 surface under the quarantined evidence fence.

## Evidence Basis Used

- D428 restricted committee-submission report.
- D291 surface-of-record consistency patch.
- D295 selected-surface validation transfer audit.
- Tracked D285 package-local pydsge/Dynare bridge witnesses.
- Official RES main paper and appendix excerpts on liquidity, incentive
  compatibility, and the published low `lambda_CBL` interpretation.

## Key Source/Code Delta

The official paper and appendix make liquidity a real model object:

- liquidity injections are exogenous emergency injections into the bank
  balance sheet;
- liquidity relaxes the incentive compatibility constraint;
- liquidity follows its own AR(1) process;
- when `lambda_CBL = 0`, liquidity has no effect.

The tracked D285 restricted surface encodes a concrete package-local version of
that channel. But the allowed evidence does not close the remaining step from
that restricted surface to a defended final full-BGS active-CBL/full-54 surface.

## Candidate Outcomes

| candidate | status | reason |
| --- | --- | --- |
| restricted active-lambda paper-shadow | retained as current surface of record | supported by D428/D291/D295 and the tracked bridge witnesses |
| full active-CBL/full-54 | blocked_current_evidence | needs a source-backed repair of the active-liquidity/full-54 delta |
| total-CBL or liquidity-coefficient reparameterization | blocked_or_narrow_extension | extension hypothesis only; not a final-surface authority candidate |
| no-CBL or zero-liquidity-effect robustness | blocked_for_final_surface | useful only as robustness/nonclaim material |
| blocker-certified restricted reconstruction | currently_defensible | the current frozen evidence clearly supports this and it avoids hidden authority leakage |

## Local Checks Actually Run

- Phase 02 decision matrix written.
- Phase 02 CBL/liquidity derivation delta sheet written.
- Schema check on the decision matrix passed.
- No runtime, no posterior, no source edits, no model-file edits.

## Nonclaims

D429 does not yet claim final full-BGS recovery, pydsge-Dynare final matching,
publication-grade posterior convergence, exact OBC validation, synthetic
known-truth recovery, or appendix I--L same-object closure.

## Phase 03 Handoff

Phase 03 may now begin on the permitted selected surface. The Phase 03 task is
not final-BGS promotion by itself; it is to produce the pydsge-Dynare matching
certificate or noncertificate for the retained restricted surface.
