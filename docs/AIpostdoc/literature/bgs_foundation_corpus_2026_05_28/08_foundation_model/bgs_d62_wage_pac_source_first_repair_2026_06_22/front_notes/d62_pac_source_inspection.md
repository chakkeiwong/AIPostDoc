# D62 PAC/Household-Holdings Source Inspection

Date: 2026-06-22

## Question

Should `pac` be treated as an active estimated parameter in the near-final BGS
candidate family, or as a source-calibrated GK/GK2013 household-arbitrage
curvature while the rest of the code is debugged?

## Source Findings

| source | finding | implication |
| --- | --- | --- |
| BGS YAML lines 33-35 | household capital and bond holdings satisfy `pac*KH*kh=(RK/R)*(rk(+1)-rd)` and `pac*BH*bh=(RB/R)*(rb(+1)-rd)` | `pac` scales household direct-holding demand responses to excess returns |
| BGS YAML line 244 | `pac=1` with comment `hhs portfolio adjustment costs (calibration by GK=1)` | source/code witness treats `pac=1` as a calibration |
| BGS YAML line 367 | active prior is gamma with mean `2.0`, standard deviation `4.0` | estimated PAC family differs from source calibration and is very diffuse |
| SW alignment `SWBGS-MACRO-008` | SW has no household direct-holding counterpart | PAC cannot be repaired from the SW macro backbone |
| GK foundation notes `DU-093` to `DU-098` | household holdings have convex costs; demands are proportional to excess returns divided by the curvature parameter | PAC maps to GK/GK2013 household arbitrage curvature |
| GK graft row `GKGRAFT-011` | GK2013 household holdings map to BGS rows 33-35 and 75-77 | source-backed BGS candidate may fix PAC to the GK calibration while classifying active-PAC estimation separately |

## Decision

Treat source-calibrated `pac=1` as the planning-leading candidate-family
restriction. Active-PAC estimation remains an optional/extended family until a
separate support and identification argument is accepted. Run at most one
bounded active-PAC stress test with source wage/persistence support to determine
whether the old lower-bound failure was merely a wage/persistence confound.

## Nonclaims

Fixing PAC is not a posterior estimate and does not prove household-arbitrage
curvature. It only aligns the debug candidate with the explicit source
calibration and GK household-holdings derivation.

