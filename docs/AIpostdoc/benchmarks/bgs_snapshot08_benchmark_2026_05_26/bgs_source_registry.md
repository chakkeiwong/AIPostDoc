# BGS Snapshot 08 Benchmark Source Registry

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Source substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry_review.md
```

Authority status: audit substrate only. This registry does not authorize foundation prose,
Snapshot 08 prose, BGS correctness claims, pydsge/Dynare execution claims, or AI-PostDoc
product-capability acceptance.

## Benchmark Source Rows

| benchmark_source_id | inherited_source_id | citation_or_path | source_type | exact_technical_locations_inspected | benchmark role | next-step use | caveats/non-claims |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-SRC-001 | SRC-001 | Luca Guerrieri and Matteo Iacoviello, "OccBin: A toolkit for solving dynamic models with occasionally binding constraints easily", Journal of Monetary Economics 70, 2015, pp. 22-38; DOI `10.1016/j.jmoneco.2014.08.005`; prior inspection copy `/tmp/occbin_jme_2015.pdf`; stable URL recorded in v2 substrate | paper | Section 2, pp. 23-24: OBC regimes M1/M2, constraint functions `g` and `h`, piecewise solution; Section 5, pp. 32-34: NK/ZLB model, household problem, budget constraint, Taylor rule Eq. (18), ZLB max Eq. (19), regime mapping; companion `model_dnk/Equations.tex` | candidate primary foundation spine for BGS benchmark | MS03 primary foundation choice; MS04 equation inventory | Prior PDF witness was in `/tmp`; use stable URL/DOI and inherited substrate caveat. Not BGS/QE/banking correctness. |
| BGS-SRC-002 | SRC-002 | OccBin repository `lucaguerrieri/occbin`, raw URLs under `https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/` | code/docs | `Equations.tex` equations (1)-(19); `dnk.mod` model equations 1-19 with `r = rnot`; `dnk_zlb.mod` with `r = 0`; `runsim_dnk.m` constraint strings `r<-(1/BETA-1)` and `rnot>-(1/BETA-1)` | executable-code witness for primary foundation | MS02 code registry; MS03 primary foundation choice; MS04 equation inventory | Code inspected by raw URL and cited, not run. No Dynare/OccBin execution claim. |
| BGS-SRC-003 | SRC-003 | Eric Sims and Jing Cynthia Wu, "Evaluating Central Banks' Tool Kit: Past, Present, and Future"; prior inspection copy `/tmp/sims_wu_chicagofed.pdf`; Chicago Fed URL recorded in v2 substrate | paper | Section 3, pp. 13-15: conventional policy Eq. (3.1), normal-time rate equality Eq. (3.2), ZLB Eq. (3.3), central-bank balance sheet Eq. (3.4), exogenous QE AR(1) rules Eqs. (3.5)-(3.6); Section 5 endogenous QE Eq. (5.1) | QE/ZLB extension foundation | MS04 equation inventory and BGS QE extension mapping | Extension source only, not primary foundation. No inspected executable code. |
| BGS-SRC-004 | SRC-004 | Frank Smets and Raf Wouters, "Shocks and Frictions in US Business Cycles", American Economic Review 97(3), 2007, DOI `10.1257/aer.97.3.586`; prior inspection copy `/tmp/smets_wouters_2007.pdf`; stable URL recorded in v2 substrate | paper | Model section pp. 586-591: resource constraint Eq. (1), consumption Euler Eq. (2), investment Eq. (3), Phillips curve Eq. (10), wage markup/wage equations Eqs. (12)-(13), monetary policy rule Eq. (14) | medium-scale real/nominal extension foundation | MS04 equation inventory and BGS medium-scale extension mapping | Too broad to be the single OBC baseline. No inspected executable code. |
| BGS-SRC-005 | SRC-005 | BGS paper fixture `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf`; text witness `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt`; rendered witness manifest recorded in v2 substrate | project paper/witness | Main text Section 2 pp. 7-8: utility Eq. (1), budget Eq. (2), bank balance sheet Eq. (3); Appendix C.4 policy Eqs. (C.39)-(C.43); Appendix I endogenous QE Eqs. (I.1)-(I.2); rendered witnesses for C.52-C.80 | BGS project variation / benchmark fixture | MS04 project-equation mapping; MS10 regression fixture rejection; later Snapshot 08 authorization evidence only if all gates pass | Not canonical baseline. Not a corrected BGS model. Does not authorize local-only BGS rescue or product-capability claims. |

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `canonical_source_registry_review.md` | `ACCEPT_AS_SUBSTRATE` | MS01 starting substrate | non-authoritative for prose/readiness |
| `substrate_readiness_verdict.md` | `SUBSTRATE_READY_FOR_CLAUDE_REVIEW__FOUNDATION_PROSE_BLOCKED` | confirms MS01 can proceed but prose is blocked | no foundation/Snapshot authorization |
| `source_equation_inventory.md` | accepted substrate with prose blocker | cross-check later equation rows | no displayed-equation prose permission |

## Minimum Floors

| floor | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| technically inspected canonical/extension sources >= 3 | 4 external/canonical-extension rows plus 1 project row | PASS | BGS-SRC-001 through BGS-SRC-004; BGS-SRC-005 is project variation |
| rows with exact technical locations = 100% | 5/5 | PASS | each row lists sections/equations/code files |
| BGS treated as benchmark/project variation, not baseline | 1/1 BGS row labeled variation | PASS | BGS-SRC-005 caveats |
| broad-family-only rows = 0 | 0 | PASS | every row inherits exact technical locations |

## Next Safe Frontier

If MS01 review accepts, proceed to:

```text
MS02 code registry/certificate
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
