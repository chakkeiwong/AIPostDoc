# BGS D174 Full-Path OBC Exactness Ledger Plan

Date: 2026-06-29

## Objective

Advance the full-path exact-OBC comparator blocker after D170 by producing a
whole-path, transition-by-transition exactness ledger from the strongest
existing pydsge-internal evidence (D153-D167). D174 must decide whether the
official-mask path has an accepted exact lower-bound replay, or whether the
committee report must state an approximation/nonvalidation boundary before any
official effect-size claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current pydsge-internal official-mask path provide full-path exact OBC validation, or does it fail with exact transition/event evidence? |
| baseline/comparator | D153 flag localization, D157 full-path horizon exactness table, D160 failure classifier, D163 full-vector export, D164 independent binding-sign comparator, D165 reconciliation, D167 q-vector timing audit, D170 route decision. |
| primary pass criterion | Every relevant official-mask transition has finite path evidence, source-timing-consistent selector vectors, an exact candidate or declared admissible lower-bound tolerance, and effect-size eligibility over the whole path. |
| blocked criterion | Any official-mask transition/event has no exact candidate and the remaining mismatch is not committee-acceptable as exact validation. |
| veto diagnostics | Event-level checks treated as whole-path proof; approximation treated as official effect-size validation; q-timing or inactive-vector reconciliation ignored; historical Dynare/OccBin candidates treated as accepted comparators; artifact counts substituted for transition evidence. |
| explanatory diagnostics | Event counts, flag counts, best-violation margins, timing pass/fail, inactive mismatch classification, full-vector availability, effect-size eligibility rows. |
| nonclaims | No official effect-size validation unless whole-path gate passes; no final BGS truth; no paper-error accusation; no source YAML/data/model edits. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d174_full_path_obc_exactness_ledger_2026_06_29/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D174 starts from D170 route decision and D153-D167 evidence, not a generic OccBin aspiration. |
| proxy promoted | PASS WITH GUARD: event-level source-timing evidence can support a blocker but cannot certify full-path exactness alone. |
| unfair comparison | PASS: Dynare/OccBin historical files are not used as accepted comparators unless separately revived and audited. |
| hidden assumptions | PASS WITH GUARD: lower-bound tolerance, q timing, inactive vector mismatches, and effect-size eligibility are explicit fields. |
| stale context | PASS: D170 is current route decision; D173 belongs to a separate synthetic blocker. |
| artifact mismatch | PASS: output is a transition/event ledger and committee-readable exactness verdict. |

Verdict:

```text
D174_PLAN_AUDIT_PASS_FOR_FULL_PATH_OBC_EXACTNESS_LEDGER
```

## Execution

1. Read D153-D167 source artifacts and verify required evidence exists.
2. Build a compact full-path exactness matrix:
   - mask/horizon/rank;
   - finite path status;
   - flag event count;
   - zero exact candidate count;
   - best violation margins;
   - q-timing support;
   - inactive-vector reconciliation status;
   - effect-size eligibility.
3. If the existing artifacts are enough, close with a precise whole-path
   verdict. If a specific safe row-level diagnostic is missing, run only that
   bounded diagnostic.
4. Write phase result, gap-ledger update, senior-PI readout, and master ledger
   patch.

## Allowed

- Package-local synthesis scripts/tables/reports.
- Bounded inspection of existing D153-D167 artifacts.
- Bounded pydsge diagnostic only if a single missing row-level check is
  identified.

## Forbidden

- Source YAML/data/model edits.
- Upstream library edits.
- Dynare/OccBin revival without a separate plan.
- Official effect-size validation if full-path exactness fails.
- Committee-ready or final-BGS claims.

## Closure Rule

Close D174 as one of:

```text
D174_FULL_PATH_OBC_EXACTNESS_ACCEPTED_EFFECT_SIZE_GATE_UNLOCKED
D174_FULL_PATH_OBC_EXACTNESS_BLOCKED_APPROXIMATION_BOUNDARY_REQUIRED
D174_FULL_PATH_OBC_LEDGER_BLOCKED_MISSING_REQUIRED_EVIDENCE
```

Only the first unlocks official effect-size validation. The second can support
a committee-readable nonclaim boundary but not official effect-size validation.
