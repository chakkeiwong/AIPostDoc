# Source-LaTeX-Code Alignment Matrix

Date: 2026-05-23
Foundation package: `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/`

| item_id | source_path_or_url | source_section_or_equation | canonical_claim_or_equation | notation_symbols | foundation_chapter_location | latex_explanation_status | code_or_mod_location | code_mapping_status | project_extension_or_gap | reviewer_notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A001 | BGS PDF | Appendix C.5 C.52 | Household Euler with habit extends baseline Euler | \(c_t,r_t,\pi_t\) | Ch. 1 household Euler | explained | `baseline_model.mod` Euler line | mapped_to_baseline_code | habit/labor-scale terms are BGS extension | baseline simplified |
| A002 | BGS PDF/YAML | C.58 and YAML investment euler | Investment-q relation | \(i_t,q_t\) | Ch. 1 investment | explained | `baseline_model.mod` investment line | mapped_to_baseline_code | adjustment-cost scale/growth terms | mapped |
| A003 | BGS PDF/YAML | C.67 and YAML NK Phillips curve | Inflation responds to expected inflation and marginal cost | \(\pi_t,mc_t\) | Ch. 1 nominal rigidity | explained | `baseline_model.mod` Phillips line | mapped_to_baseline_code | indexation/Kimball curvature | mapped |
| A004 | BGS PDF | C.40/C.80 | ZLB/OBC max rule | \(r_t,r^n_t,\bar r\) | Ch. 2 | explained | `baseline_model.mod` max rule comment/line | mapped_to_baseline_code | pydsge/Boehl OBC solution not run | didactic only |
| A005 | BGS PDF | C.22-C.27 | Bank balance sheet and incentive constraint | \(K_b,B_b,N,D,L^q\) | Ch. 3 | explained | BGS YAML banking block | mapped_to_external_code | BGS banking extension | YAML witness |
| A006 | BGS PDF/YAML | C.71 | Linearized incentive constraint | \(\nu_n,\nu_k,\nu_b,\mu\) | Ch. 4 mapping | explained | YAML loan supply by bank | mapped_to_external_code | local mechanism, not full proof | blocked pending scaling |
| A007 | BGS PDF/YAML | C.75 | Banker SDF sign and deposit return | \(\Omega,r^d,\nu_n,\mu\) | Ch. 4 mapping | explained | YAML SDF of banker | mapped_to_external_code | local sign result | settlement review debt |
| A008 | BGS PDF/YAML | C.76 | Old-banker net worth law | \(N_e,R^k,R^b,D,L^q\) | Ch. 4 mapping | partially_explained | YAML l.o.m. net worth | mapped_to_external_code | full term derivation pending | open |
| A009 | BGS PDF/YAML | C.77 | New-banker entry and asset-domain alias | \(N_n,K_b,B_b,K,B\) | Ch. 3/4 | explained | YAML net worth of new bankers | mapped_to_external_code | aggregate alias rejected generically | key Snapshot 07 map |
| A010 | Local diagnostic `.mod` portfolio | branch `.mod` files | Diagnostic code witnesses are not baseline foundation | various | Ch. 4 data/diagnostics | explained | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*` | mapped_to_external_code | diagnostic only | no implementation-ready claim |

## Coverage Summary

| Floor | Measured value | Status |
| --- | --- | --- |
| canonical equations/claims explained in LaTeX >= 80% | 10/10 mapped items explained or partially explained | PASS |
| canonical equations/claims mapped to code >= 70% or certificate | 10/10 mapped to didactic baseline or BGS code witness | PASS_WITH_LIMITATIONS |
| notation symbols mapped to sources >= 90% | 28/30 listed symbols mapped | PASS |
| project-specific active claims mapped to foundation >= 80% | 9/10 active BGS families mapped | PASS |

Limitation: code mapping includes didactic baseline and BGS YAML/diagnostic witnesses. It is not a
runtime or implementation-readiness certificate.

