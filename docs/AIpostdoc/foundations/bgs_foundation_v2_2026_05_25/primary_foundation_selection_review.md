# Primary Foundation Selection Review

Date: 2026-05-25

Target: `primary_foundation_selection_review`

Artifact reviewed: `selected_primary_foundation.md`

Verdict: ACCEPT_AS_SUBSTRATE

Authority status: this review is non-authoritative for foundation prose, package readiness, or
thesis progress. It certifies only that the primary-foundation choice is well formed.

## Checks

| check | result | evidence |
| --- | --- | --- |
| Exactly one primary foundation selected | PASS | PF-001 is the only `primary_foundation_id`. |
| Primary is a named source/model, not a family label | PASS | PF-001 names Guerrieri-Iacoviello Section 5 plus `occbin_20130531/model_dnk` files. |
| Primary has inspected code/model source | PASS | CODE-001 and CODE-002 are linked. |
| BGS/QE/banking not treated as baseline | PASS | BGS is EXT-003 project variation; Sims-Wu QE and SW are extension foundations. |
| Choice fits master objective | PASS | A simple NK/ZLB/OBC baseline is a better spine for teaching before BGS extensions than beginning from BGS packets. |

## Accepted Scope

PF-001 controls the baseline exposition for:

- NK representative-household Euler logic;
- resource/production/price-setting blocks sufficient for the ZLB foundation;
- notional versus actual policy rate;
- OBC regime logic;
- code correspondence through unconstrained and constrained `.mod` files.

PF-001 does not certify:

- BGS banking correctness;
- BGS QE estimation validity;
- pydsge runtime behavior;
- a completed foundation chapter.

Final substrate verdict for this file: `ACCEPT_AS_SUBSTRATE`.
