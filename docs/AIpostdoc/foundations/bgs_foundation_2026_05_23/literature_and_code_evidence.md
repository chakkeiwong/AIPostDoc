# Literature And Code Evidence

Date: 2026-05-23

## Local Evidence

| Evidence | Path | Use | Limitation |
| --- | --- | --- | --- |
| BGS paper PDF | `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf` | Project paper witness; Appendix C equations; QE/ZLB motivation | Not a canonical baseline by itself |
| Source manifest | `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md` | Hashes and witness reliability | Records local fixtures only |
| BGS YAML | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | Project implementation-spec witness | Not ground truth; not Dynare `.mod` |
| Project README | `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_readme.md` | Confirms YAML is pydsge-like model spec and package dependencies | We did not run or install packages |
| Diagnostic `.mod` portfolio | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*/diagnostic_candidate_mod.mod` | Local diagnostic branch witnesses | Not implementation-ready |
| Snapshot 06 | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_06_2026_05_21/thesis_snapshot_06.tex` | Bad prior to rewrite | Logbook/disposition-first structure |

## Public/Canonical Evidence Used As Foundation

| Canonical source family | Role in foundation | Inspection status |
| --- | --- | --- |
| Smets-Wouters-style New Keynesian model | Real/nominal core: household Euler, investment q, Phillips curves, wage equation, resource constraint | Inspected through BGS Appendix C.5, which explicitly links most non-financial equations to Smets-Wouters |
| Guerrieri-Iacoviello OccBin/ZLB approach | Teaches occasionally binding policy constraint semantics | Used conceptually for max/regime logic; no external code copied |
| Gertler-Karadi financial intermediary channel | Teaches bank incentive constraint, net worth, excess returns, balance-sheet channel | Inspected through BGS Appendix C.3/C.5 references and equations |
| BGS paper/YAML | Project-specific QE/banking variation | Local fixture inspected |

## Code Evidence And No-Run Boundary

The package contains `baseline_model.mod` as a didactic baseline. It was written for equation/code
alignment and was not run. This is not a pydsge execution, not a package install, and not an
implementation-ready claim.

No clone/install/run was performed.

