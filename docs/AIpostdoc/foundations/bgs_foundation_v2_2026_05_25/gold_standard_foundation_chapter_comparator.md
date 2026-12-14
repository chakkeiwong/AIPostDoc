# BGS Foundation v2 Gold-Standard Foundation Chapter Comparator

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Comparator source path/citation: Guerrieri and Iacoviello (2015), Section 5 "A new Keynesian
model with the zero lower bound", plus companion `occbin_20130531/model_dnk/Equations.tex` and
`dnk.mod`/`dnk_zlb.mod`; Smets and Wouters (2007), model section pp. 586-591, for medium-scale
chapter density expectations.

Objective-output contract: define the expected scholarly density before foundation prose. This file
is substrate only and does not approve any prose.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Comparator Standard

| dimension | comparator evidence | required density_or_quality | how foundation draft will be scored |
| --- | --- | --- | --- |
| citation density | GI Section 5 explicitly cites Galí (2008), Fernández-Villaverde et al. (2012), and later maps to an online appendix; SW model section states its CEE/SW lineage and gives equation-level descriptions. | Every subsection that introduces a mechanism must cite a source row and at least one equation/section location. Generic "standard NK" prose is not enough. | Score 0 if a mechanism has no adjacent source reference; score 1 only if source row and equation/section are visible near the claim. |
| derivation density | GI gives the household problem, budget constraint, policy rules, lower bound, and regime mapping before discussing simulation; SW writes the log-linear equations and interprets coefficients. | Every displayed equation must be accompanied by `source_equation_id`, `notation_id`, `derivation_obligation_id`, and code/certificate status. For baseline equations, derivation status must be complete or explicitly blocked with no presentation as established. | Score by equation: pass only with 100% ID linkage and status; any unlinked displayed equation fails the chapter. |
| notation provenance visibility | GI distinguishes gross `R_t`, notional `Z_t`, inflation `Pi_t`, and regime functions; code uses `r`, `rnot`, `dp`. SW defines log-linear variables and steady-state starred variables. | First use of every core symbol must state source provenance and gross/log/timing status. Renamings must cite notation IDs. | Score 0 if symbols appear by agent convenience; score 1 only if notation ID and source are visible or referenced adjacent to first use. |
| source-equation traceability | GI paper equations (15), (18), (19) and `Equations.tex` tags (1)-(19) can be crosswalked to code equations. | Each foundation equation must trace to `source_equation_inventory.md`; simplified/baseline transformations must cite derivation rows explaining terms dropped. | Score requires an equation-by-equation matrix, not paragraph summaries. |
| code correspondence | OccBin companion files contain `dnk.mod`, `dnk_zlb.mod`, `runsim_dnk.m`, and parameter/steady-state files; BGS has YAML witnesses. | Baseline code alignment must name code source IDs and code block IDs; if not run, status must say `cited_not_run`, not executable. | Score 0 if code is only mentioned generally; score 1 only if row-level code blocks are linked. |
| reader-facing motivation | GI first explains why OBC constraints require two regimes, then teaches the NK ZLB model; SW motivates each block by economic mechanism and estimation role. | Foundation chapters must start from baseline economy, agents, equilibrium, OBC logic, and code correspondence before BGS/QE/banking. | Score against whether a macro-finance reader can learn the baseline without knowing BGS pilot history. |

## Hard Vetoes

- Comparator is generic or invented without named external sources: PASS, named sources are GI and SW.
- Comparator omits citation, derivation, notation, source-equation, code, or motivation standards:
  PASS, all six dimensions are present.
- Foundation prose begins before `gold_standard_comparator_review.md` returns `ACCEPT`: PENDING.

## Review Verdict Placeholder

This file cannot authorize foundation prose until `gold_standard_comparator_review.md` returns
`ACCEPT`.
