# D295 Phase Result: Selected-Surface Validation Transfer Audit

Verdict: `D295_SELECTED_SURFACE_VALIDATION_REMAINS_PARTIAL_RESTRICTED`

| evidence | surface | validation class | transfer to active-lambda | reason |
| --- | --- | --- | --- | --- |
| D285 active-lambda multipoint bridge | active-lambda paper-shadow | same-surface likelihood bridge | direct_but_partial | same active-lambda surface; four likelihood points; not synthetic or known-truth validation |
| D255 accepted-equivalent synthetic standard | D246 paper-shadow | restricted 0.15-amplitude accepted-equivalent synthetic code bridge | no | standard explicitly scoped to D246, not live active-lambda surface |
| D238 substitute-evidence certificate | limited-B16 / predecessor lanes | boundary certificate; generated-data known-truth still fails | no | predecessor evidence and failure boundary, not active-lambda validation |
| D293 selected-surface gate | active-lambda paper-shadow | partial restricted gate | already_partial | D293 correctly classifies validation on selected surface as partial_restricted_only |

D285 active-lambda bridge points: `4`.
Worst active-lambda likelihood residual: `0.3258014818303536`.

Nonclaims: no active-lambda synthetic/known-truth validation certificate, no
publication-grade posterior, no final full-BGS validation, and no exact-OBC
validation.
