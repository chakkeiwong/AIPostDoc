# Method Source Access And Scope Record

Date: 2026-07-14

## Selected-Surface Dependency

The selected first diagnostic uses the already reported Table 4 column-1
parameters and computes Table 5 specification-1 moments. It does not estimate
parameters, reproduce standard errors/J-tests, or construct the permanent
component. Therefore only the debt-elastic stationarity device is a material
external method dependency for this phase.

Schmitt-Grohe and Uribe (2003), *Closing Small Open Economy Models*, was read
from the existing local NBER working-paper copy:

`docs/AIpostdoc/audit_replicate_controller/second_paper_screening_2026_07_13/sgu_2003_nber_w9270.pdf`

SHA-256: `ea8f3111a8adb737c74fef508ec0b8a7e5b65a415bb45cc443dae0f153f4c881`.

Section 3 equations (23)-(28) define the debt-elastic interest rate, household
Euler equation, and aggregate-debt closure. With
`p(d)=psi_2*(exp(d-d_bar)-1)` and `beta*(1+r)=1`, the steady-state premium is
zero and steady debt is pinned to `d_bar`. The paper's sensitivity discussion
reports little business-cycle effect from varying the small stationarity
parameter widely, but that is source evidence for the device, not proof for the
Aguiar-Gopinath calibration.

## Deferred Dependencies

| Source | Public access result | Why deferred rather than counted read |
| --- | --- | --- |
| Hansen (1982), DOI `10.2307/1912775` | OpenAlex and Semantic Scholar locate publisher/JSTOR records but no open PDF; author-hosted probe was DNS-unavailable | required for GMM weighting, inference, and J-test claims, none selected now |
| Cochrane (1988), DOI `10.1086/261569` | indexed publisher record is closed; a historical UC3M/CiteSeer route was identified but host was DNS-unavailable | required for independent random-walk variance derivation, not Table 5 simulation |
| Beveridge-Nelson (1981), DOI `10.1016/0304-3932(81)90040-4` | indexed publisher record is closed; public institutional probe was DNS-unavailable | required for decomposition claims, not Table 5 simulation |

These rows are access blockers, not evidence that no public copies exist. Their
metadata, abstracts, and citations were not substituted for technical reading.
Any later GMM, random-walk-share, or decomposition phase must reopen them.

