# Rate Taxonomy And Timing Contract

Date: 2026-06-07

Scope:

```text
policy rates
real safe rates
deposit funding rates
risky asset returns
bond returns
risk-premium wedges
```

## Rate Ledger

| contract_id | object | source anchors | BGS/YAML target anchors | provisional convention | smallest diagnostic | non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| `IFR-001` | nominal policy rate | SW `.mod` Taylor rule lines 290-295; `SWMOD-SEQ-024` | YAML line 139 notional rule `rn`; constraint lines 143-144 `r=rn`; observable line 153 `FFR` | SW `r` maps to BGS notional policy object `rn` before the OBC/ZLB constraint; constrained `r` is a method-layer object | check policy row with and without constraint notation, without running pydsge | no OBC or ZLB validation |
| `IFR-002` | ex ante real safe rate | SW consumption Euler lines 269-273 uses `r-pinf(+1)`; BGS Fisher row line 47 | YAML line 47 `rr = r - Pi(+1)` | BGS `rr` is the ex ante real safe rate implied by the constrained policy rate | static sign and timing check in consumption Euler lines 27 and 93 | no claim about nonlinear timing under OBC |
| `IFR-003` | deposit funding rate | GK bank funding and excess-return rows `SEQ-GK2013-011` to `SEQ-GK2013-013`; BGS extension slices for C.72-C.76 | YAML line 48 `rd = rr + u`; lines 58, 60, 62, 64, 66, 111-112 | `rd` is the real deposit/funding return faced by banks; it is not the policy rate | verify all bank excess returns use `rd`, not raw `r` or `rn` | no proof of correct spread calibration |
| `IFR-004` | risky capital-claim return | canonical authority: SW rental-rate/value equation lines 258-268 and GK2013 capital-return row `SEQ-GK2013-005`; support: `GKGRAFT-001` | YAML line 25 `RK*rk`; line 58 `rk(+1)*RK`; line 111 `rk(+1)-rd` | BGS `rk` is a risky asset return deviation. SW `rk` in the firm block maps first to `mpk`, then into asset return through q valuation | cross-check `mpk` rows 17-19 against return rows 25, 58, and 111 | no direct token equality between SW `rk` and BGS `rk` |
| `IFR-005` | long-bond return | canonical authority: GK2013 long-bond return row `SEQ-GK2013-006`; support: `GKGRAFT-002`; BGS target C.79 | YAML line 60 bond shadow value; line 74 `RB*(rb+qb(-1)) = mat*qb`; line 112 `rb(+1)-rd`; line 113 `rk(+1)-rb(+1)` | `rb` is the long-bond return deviation and `qb` is the long-bond price deviation | verify bond return equations use `qb` and `rb`, not capital `q` or `rk` | no term-structure empirical claim |
| `IFR-006` | risk-premium wedge | SW header lines 10-17 and shock process lines 298-299; `SWDISC-002`; `SWSHOCK-002` | YAML line 48 `rd=rr+u`; line 129 `u`; consumption Euler lines 27 and 93 | SW `b` is a scaled risk-premium shock. BGS `u` is the risk-premium/deposit wedge. BGS `b` is bond stock and must never be mapped to SW `b` by token name | audit every `b` occurrence by type: SW shock, BGS bond stock, or BGS risk wedge `u` | no variance or prior mapping claim |
| `IFR-007` | banker SDF timing | GK banker SDF rows `SEQ-GK2013-011` to `SEQ-GK2013-013`; BGS C.75 note in extension slices | YAML line 64 uses `rd(-1)`; line 62 uses `omeg(+1)+rd` | the banker-SDF row carries a timing warning; do not repair it by intuition | isolate line 64 as a timing diagnostic in later candidate tests | no code edit authorized |

## Binding Rules

The rate interface is:

```text
rn = notional nominal policy rule
r  = constrained policy rate used by the OBC/ZLB method layer
rr = ex ante real safe rate
rd = deposit/funding real return
rk = risky capital-claim return
rb = risky long-bond return
u  = risk-premium/deposit wedge
```

The forbidden mappings are:

```text
SW b  -> BGS b
SW rk -> BGS rk without passing through the mpk/q return contract
BGS r -> SW r without noting rn/r constrained split
```

## Candidate-Search Implication

Later candidate worlds may introduce timing or rate-taxonomy branches only with a row like:

```text
break_type = rate_timing_or_wedge
source_anchor = SWDISC-002, SWMOD-SEQ-018, GKGRAFT-007, or BGS C.75
target_anchor = YAML line 48, 58, 60, 64, 111, 112, 139, or 144
diagnostic = static residual first; runtime only under a later run contract
```

## Contract Verdict

```text
RATE_TAXONOMY_AND_TIMING_INTERFACE_RECORDED
POLICY_DEPOSIT_SAFE_RISKY_RETURNS_SEPARATED
SW_RISK_PREMIUM_B_NOT_BGS_B
BANKER_SDF_TIMING_WARNING_CARRIED_FORWARD
NO_RUNTIME_OR_EMPIRICAL_VALIDATION
```
