# D303 OBC No-Local-Reopening-Route Certificate

Date: 2026-07-02

Verdict:

```text
D303_OBC_NO_LOCAL_REOPENING_ROUTE_CERTIFIED
```

D303 certifies that the current package-local OBC lane has no legitimate local
reopening route left after D261, D286, D290, and D294. This is a boundary
certificate, not an OBC success claim.

| route | description | current status | local action left |
| --- | --- | --- | --- |
| R1 | pydsge-internal exact replay on selected active-lambda surface | blocked | none_without_zero_official_events_or_corrected_mask |
| R2 | simple timing-shift rescue | blocked | none_simple_shift_exhausted |
| R3 | stronger horizon/search sensitivity | blocked | none_existing_stronger_search_reinforces_blocker |
| R4 | quantitative approximation-error bound | blocked | none_diagnostic_ratios_are_not_same_object_bounds |
| R5 | source-backed corrected official mask object | not_available | none_current_public_route_has_no_corrected_object |
| R6 | independent timing-aware Dynare/OccBin comparator | not_available | none_without_building_new_comparator |

## Required Evidence To Reopen

| id | required evidence |
| --- | --- |
| R1 | exact replay with zero official-mask no-exact-candidate events or source-backed corrected mask object |
| R2 | timing-aware independent comparator, not another simple shift |
| R3 | a different accepted exact solver/comparator or corrected mask object |
| R4 | same-object exact-vs-approximation error bound for headline effects at selected dates |
| R5 | official/source correction identifying a different mask object, followed by rerun |
| R6 | timing-aware comparator implementing official masks and headline quantities with accepted exactness checks |

Nonclaims: no final BGS truth, no paper-error claim, no accepted OBC
approximation, no structural QE/CBL effect-size validation, and no claim that
private or corrected official materials do not exist.
