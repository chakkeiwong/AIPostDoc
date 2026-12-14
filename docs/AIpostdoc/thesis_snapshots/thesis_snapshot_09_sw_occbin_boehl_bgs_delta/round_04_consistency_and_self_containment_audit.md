# Round 4 Consistency And Self-Containment Audit

Date: 2026-06-16

Artifact under audit:
`thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex`

## Checks

| check | result | evidence |
| --- | --- | --- |
| Same-artifact TeX delta | Pass | Added new mathematical sections and derivations in the existing TeX. |
| Source order preserved for OBC method | Pass | GI2015 scalar example precedes Boehl spell-pair translation. |
| Source order preserved for BGS rows | Pass with remaining scope | Added C.39-C.43 and C.78-C.85 order; not every Appendix C row is fully derived. |
| Notional/actual rate distinction | Pass | Added policy max source-order note, BGS selector, and coherence table. |
| Gross/net lower-bound distinction | Pass | Coherence table flags normalization requirement. |
| Bank-held/total stock distinction | Pass | Coherence table and C.77 branch discussion preserve the distinction. |
| Zero-steady-state liquidity | Pass | Liquidity absolute-deviation rule appears in bank block and coherence table. |
| Measurement scaling leakage | Pass | QE observable scaling is stated as measurement, not bank optimization. |
| Branch truth overclaim | Pass | Final stop section preserves branch uncertainty. |
| Runtime/model debugging leakage | Pass | No `.mod`, YAML, runtime, simulation, estimation, or debugging action taken. |

## Self-Containedness Verdict

Improved but not final. The Round 4 draft now explains the lower-bound method
and BGS policy/fiscal/purchase rows more completely. A first-year
macro-finance PhD reader still may need source support for some SW appendix
details and unrepaired BGS Appendix C rows, but the largest remaining OBC and
policy-row opacity gaps are materially narrowed.

## Next Honest Frontier

Before model-file debugging, build a complete source-annotated BGS Appendix C
row table that assigns every remaining equilibrium, observable, shock, and
measurement row to one of:

```text
copied source row
source-compressed derivation filled in the TeX
source ambiguity requiring branch node
implementation-only witness
deferred because not needed for the first candidate family
```
