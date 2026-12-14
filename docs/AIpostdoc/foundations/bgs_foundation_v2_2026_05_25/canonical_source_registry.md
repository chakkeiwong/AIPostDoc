# BGS Foundation v2 Canonical Source Registry

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Objective-output contract: pre-prose source substrate for a BGS foundation package. This file is
not a literature survey and is not an approval surface. It records inspected technical source
locations that can support equation, notation, derivation, code, and comparator work.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Canonical Source Rows

| source_id | citation_or_path | source_type | exact_technical_locations_inspected | model_family | mechanism_covered | derivation_material_present | notation_material_present | code_link_or_code_source_id | primary_candidate_status | inspection_notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SRC-001 | Luca Guerrieri and Matteo Iacoviello, "OccBin: A toolkit for solving dynamic models with occasionally binding constraints easily", Journal of Monetary Economics 70, 2015, pp. 22-38; DOI `10.1016/j.jmoneco.2014.08.005`; inspection copy `/tmp/occbin_jme_2015.pdf` downloaded from `https://www.matteoiacoviello.com/research_files/JME_2015.pdf` | paper | Section 2, pp. 23-24: regimes M1/M2, constraint functions `g` and `h`, piecewise solution definition; Section 5, pp. 32-34: New Keynesian ZLB model, household problem, budget constraint, Taylor rule Eq. (18), ZLB max Eq. (19), regime mapping paragraph; repository companion `occbin_20130531/model_dnk/Equations.tex` | New Keynesian OBC/ZLB | canonical OBC logic and teachable NK/ZLB baseline | yes | yes | CODE-001, CODE-002 | primary_candidate | Best source-code pair for a foundation spine because it is standard, inspectable, and has explicit baseline/constrained code. It is not BGS/QE/banking. |
| SRC-002 | OccBin repository `lucaguerrieri/occbin`, raw URLs under `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/` for `Equations.tex`, `dnk.mod`, `dnk_zlb.mod`, `runsim_dnk.m`; inspected 2026-05-25 | code/docs | `Equations.tex` equations (1)-(19); `dnk.mod` model equations 1-19 plus `r = rnot`; `dnk_zlb.mod` same model with `r = 0`; `runsim_dnk.m` constraint strings `r<-(1/BETA-1)` and `rnot>-(1/BETA-1)` | executable New Keynesian ZLB example | source-to-code equation bridge and OBC regime switch | partial | yes | CODE-001, CODE-002 | primary_candidate | Companion source for SRC-001. This is code evidence, not a substitute for the paper. |
| SRC-003 | Eric Sims and Jing Cynthia Wu, "Evaluating Central Banks' Tool Kit: Past, Present, and Future"; inspection copy `/tmp/sims_wu_chicagofed.pdf` downloaded from Chicago Fed conference URL `https://www.chicagofed.org/~/media/others/events/2019/monetary-policy-conference/monetary-policy-tools-sims-wu-pdf.pdf` | paper | Section 3, pp. 13-15: conventional policy Eq. (3.1), normal-time rate equality Eq. (3.2), ZLB Eq. (3.3), central-bank balance sheet Eq. (3.4), exogenous QE AR(1) rules Eqs. (3.5)-(3.6); Section 5, endogenous QE rule Eq. (5.1); Appendix summary listing monetary-policy equations | medium-scale QE/ZLB macro-finance | QE-at-ZLB policy extension and endogenous QE reaction rule | yes | yes | no inspected executable code | extension_candidate | Directly relevant because BGS Appendix I says its endogenous QE rules follow Sims-Wu. It is extension foundation, not the baseline. |
| SRC-004 | Frank Smets and Raf Wouters, "Shocks and Frictions in US Business Cycles", American Economic Review 97(3), 2007, DOI `10.1257/aer.97.3.586`; inspection copy `/tmp/smets_wouters_2007.pdf` downloaded from `https://users.econ.umn.edu/~erm/data/sr531/literature/US_SW07/SW2007.pdf` | paper | Model section pp. 586-591: resource constraint Eq. (1), consumption Euler Eq. (2), investment Eq. (3), Phillips curve Eq. (10), wage markup/wage equations Eqs. (12)-(13), monetary policy rule Eq. (14) | medium-scale New Keynesian DSGE | real/nominal core, habit, investment adjustment, price/wage rigidities, Taylor rule | yes | yes | no inspected executable code | extension_candidate | BGS repeatedly states that its non-financial block follows Smets-Wouters, so this source anchors notation and extension mapping. It is too broad to be the single OBC baseline. |
| SRC-005 | BGS paper fixture `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf`; text witness `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt`; rendered witness manifest `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/rendered_witness_manifest.md` | project paper/witness | Main text Section 2 pp. 7-8: utility Eq. (1), budget Eq. (2), bank balance sheet Eq. (3); Appendix C.4: policy Eqs. (C.39)-(C.43); Appendix I: endogenous QE Eqs. (I.1)-(I.2); rendered witnesses for C.52-C.80 | BGS QE model | project-specific variation to be mapped onto the canonical foundation | yes | partial | CODE-003, CODE-004 | project_variation | BGS is not the canonical foundation. It is the target whose claims must be mapped as extensions, deviations, blockers, or gaps. |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| canonical sources technically inspected >= 3 | 4 canonical/extension sources plus 1 project source | PASS | SRC-001 through SRC-004 contain exact inspected technical locations. |
| rows with exact technical locations = 100% | 5/5 | PASS | Every row names sections/equations/files. |
| broad-family-only rows = 0 | 0 | PASS | No row is only "Smets-Wouters-style" or "Gertler-Karadi-style". |

## Review Verdict Placeholder

This file cannot authorize foundation prose until `canonical_source_registry_review.md` returns
`ACCEPT`.
