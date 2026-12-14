# Surface Of Record Decision Memo

Decision: select the limited B16 bridge as the surface of record for the next bounded validation stage, while explicitly rejecting promotion to final BGS candidate.

Why this is allowed: it is the strongest executable pydsge/Dynare bridge and now has clean selected-point synthetic replay evidence. Selecting it as a validation surface prevents further posterior or synthetic work from drifting across incompatible surfaces.

Why this is limited: the selected surface remains a restricted bridge. It does not resolve active-CBL/full-54 restoration, exact OBC counterfactual validation, official QE/CBL structural effect-size validation, posterior validity, or final BGS truth.

Surface decision:

| surface | surface-of-record status | final-candidate status | next action |
| --- | --- | --- | --- |
| limited B16 bridge | select_for_next_validation | not_final_candidate | use as named validation surface for bounded posterior/equivalent and pipeline work, with explicit nonclaims |
| ordinary active lamb_cbl/full-54 restoration | do_not_select | blocked | derive boundary-aware prior/likelihood or joint CBL contract before runtime |
| D131 no-CBL robustness branch | defer_as_robustness_comparison | robustness_not_main_section5 | keep as robustness comparison unless PI explicitly changes scientific target |
| joint lamb_cbl/NU_CBL reparameterization | do_not_select_yet | model_change_not_ready | write derivation and prior/identification contract before runtime |

Next validation targets:

| target | purpose | minimum next artifact |
| --- | --- | --- |
| limited B16 surface-of-record posterior/equivalent validation | test the strongest executable bridge without calling it final BGS truth | bounded posterior/equivalent validation plan with convergence/veto diagnostics or infeasibility certificate |
| single limited-B16 regeneration pipeline | turn selected-point evidence into an auditable one-command or documented pipeline on the named surface | pipeline manifest from DGP/data/mode through pydsge and Dynare likelihood/recovery outputs |
| surface-bound nonclaim chapter in committee report | make the report readable: what was tested, why it is useful, and why it is not final BGS truth | reader-facing prose replacing artifact-code language with surface-of-record explanation |
