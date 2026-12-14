# BGS Foundation v2 Selected Primary Foundation

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Objective-output contract: choose exactly one primary foundation before any foundation prose. This
file is a substrate decision, not an approval surface.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Primary Foundation Decision

| field | value |
| --- | --- |
| primary_foundation_id | PF-001 |
| primary_source_id | SRC-001 |
| primary_code_source_id_or_certificate | CODE-001 and CODE-002 |
| exact source/model selected | Guerrieri-Iacoviello OccBin New Keynesian ZLB model, specifically the Section 5 New Keynesian model and the companion `occbin_20130531/model_dnk` code pair `dnk.mod`/`dnk_zlb.mod` with `runsim_dnk.m` constraints. |
| scope controlled by primary foundation | Baseline macro foundation for: representative-household Euler logic, sticky-price/wage NK structure at a teachable level, Taylor-rule notional policy, actual policy rate under a lower-bound constraint, two-regime OBC interpretation, and source-to-code correspondence. |
| reason this is the closest teachable spine | It is a standard New Keynesian ZLB/OBC paper with a companion Dynare/OccBin example and explicit unconstrained/constrained model files. The BGS rescue needs a reader-facing baseline before QE/banking extensions; this source gives an inspectable baseline with real code without treating BGS as its own foundation. |
| reason project-specific variations are not the baseline | BGS adds QE, banking, Smets-Wouters medium-scale features, pydsge estimation, and project-specific data/OBC complications. Those are the object of rescue, not the baseline. Making BGS the primary foundation would recreate the failed logbook/fake-work path. |

## Extension Foundations

| extension_foundation_id | source_id | role | why not primary | mapping_to_primary_scope |
| --- | --- | --- | --- | --- |
| EXT-001 | SRC-003 | QE-at-ZLB and endogenous QE reaction rule extension | Sims-Wu is closer to QE policy than the simple NK/OBC baseline, but its model is larger and no executable code was inspected locally. | Map QE rules to the primary foundation's notional-policy and binding-ZLB objects. |
| EXT-002 | SRC-004 | Medium-scale SW real/nominal block extension | SW is the source for many BGS non-financial equations but lacks the OBC executable spine needed for this foundation target. | Map habit, investment, price/wage Phillips, and Taylor-rule extensions to the simpler GI NK/ZLB baseline. |
| EXT-003 | SRC-005 | BGS project-specific QE/banking/estimation variation | BGS is the target artifact to rescue and cannot serve as its own canonical foundation. | Map BGS equations and code blocks to PF-001 plus EXT-001/EXT-002, or record extension gaps. |

## Hard Veto Check

| veto | status | evidence |
| --- | --- | --- |
| More than one `primary_foundation_id` | PASS | Only PF-001 is declared. |
| Primary source is a family label rather than one inspected source/model | PASS | PF-001 names SRC-001 and the `model_dnk` code pair. |
| Project-specific BGS/QE/banking material is treated as the baseline | PASS | BGS is EXT-003 project variation only. |
| Primary choice review is missing or not `ACCEPT` | PENDING | Requires `primary_foundation_selection_review.md`. |
