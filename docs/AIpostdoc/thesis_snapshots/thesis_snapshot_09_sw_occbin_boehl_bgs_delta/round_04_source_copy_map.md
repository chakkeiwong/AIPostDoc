# Round 4 Source-Copy Map

Date: 2026-06-16

Purpose: record how Round 4 copied source mathematical sequence/order with
notation harmonization and same-TeX repairs. This sidecar does not certify the
PDF as final or self-contained.

## Source-Copy Rows

| map id | source family | source location | source sequence borrowed | TeX destination | same-TeX repair |
| --- | --- | --- | --- | --- | --- |
| R4-OBC-01 | Guerrieri--Iacoviello 2015 OccBin | local text extract around section 2.4 and equations (5)-(6) | scalar asset-price law -> max policy rule -> compare binding-spell durations -> verify slackness | `Scalar Asset-Price Example: Why Duration Matters` | Added equations `occbin-scalar-source` through `occbin-two-period-verify`. |
| R4-OBC-02 | Boehl 2021 efficient OBC | local text extract equations (11)-(21) | spell pair `(l,k)` -> expected path conditional on pair -> inequalities before/during/after spell | `Scalar Spell Check In Boehl Notation` | Added scalar `(0,1)`, `(0,2)`, and `(1,2)` verification rows. |
| R4-BGS-01 | BGS Appendix C.4/C.5 | local text extract C.39-C.43 and C.80-C.81 | notional policy rule -> max actual rate -> liquidity process -> QE processes | `BGS Policy, ZLB, QE, And Measurement Hooks` | Added source-order map, log-linear notional rule, actual-vs-notional warning, and liquidity level-to-observable translation. |
| R4-BGS-02 | BGS Appendix C.4/C.5 | local text extract C.46-C.51 and C.78-C.85 | tax rule/government budget -> bond return -> asset clearing -> observed QE scaling | `BGS Linearized Financial Block` | Added source-order derivation for fiscal row, long-bond return row, purchase residuals, and observable scaling. |
| R4-COH-01 | Cross-source notation audit | GK/SW/OccBin/Boehl/BGS chapters in current TeX | notional vs actual rate, gross vs net, bank-held vs total, level vs log, measurement vs model quantity | `Coherence Rules That The Delta Must Preserve` | Added reader-facing coherence table and branch-guard interpretation. |
| R4-BGS-03 | BGS Appendix C plus OccBin/Boehl method chapters | C.39-C.40, C.80, OccBin and Boehl spell sections | max row -> selector for constrained object -> spell inequality checks | `BGS Policy, ZLB, QE, And Measurement Hooks` | Added BGS spell-index derivation `bgs-notional-rate-selector` through `bgs-transition-spell-check`. |

## Verdict

Round 4 did not attempt a full rewrite of every BGS Appendix C row. It repaired
the highest-priority remaining source-copy gaps: OBC spell intuition and BGS
policy/fiscal/purchase row source order. The PDF remains a draft, but it is
now materially more source-led and self-contained than the Round 3 draft.

## Non-Claims

No BGS branch truth, runtime readiness, `.mod` readiness, estimation result, or
final debugged model is claimed.
