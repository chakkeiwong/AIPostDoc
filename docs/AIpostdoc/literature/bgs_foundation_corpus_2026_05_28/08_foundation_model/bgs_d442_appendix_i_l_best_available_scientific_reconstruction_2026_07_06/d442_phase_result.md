# D442 Phase Result: Appendix I--L Best Available Scientific Reconstruction

Date: 2026-07-06 HKT

Verdict:

```text
D442_APPENDIX_I_L_BEST_AVAILABLE_RECONSTRUCTIONS_DEFINED_EXACT_REPLICATION_STILL_NOT_CLAIMED
```

D442 implements the Best Available Scientific Reconstruction Rule for
Appendix I--L. D441 remains correct as an exact same-object route audit: no
public/package-local same-object route was found for Appendices I, J, K, or L.
D442 changes the scientific endpoint. The lanes no longer close merely as
route certificates; each now has a best-defensible reconstruction, a remaining
published-target discrepancy, a scientific explanation, a falsifier, and a
nonclaim boundary.

## Lane Results

| Lane | Best available reconstruction | Scientific status |
| --- | --- | --- |
| Appendix I | Source-root-projected endogenous-QE pydsge candidate with official Appendix-I shock-scale anchors and bounded QE/shock-scale refinement. | Near-frontier endogenous-QE reconstruction with a capital-purchase shock-scale tension around `sig_qe_k`; exact posterior/table/figure route still absent. |
| Appendix J | Two-node pre-crisis reconstruction: prose endpoint 1983Q1--2008Q3 as strongest covariance-frontier candidate; table-label endpoint 1983Q1--2008Q2 retained as legitimate alternative. | Endpoint/table-caption ambiguity remains; prose endpoint currently best supported; exact posterior/output route still absent. |
| Appendix K | Runnable extended-sample mechanics object interpreted through ridge-like weak identification rather than a clean mode-centered posterior. | Best defended as a ridge-aware reconstruction; exact Tables K.6--K.7 and Figures K.13--K.15 route still absent. |
| Appendix L | Finite borrowing-household/private-loan approximation with explicit source-contract omissions. | Best defended as a source-led approximation with four underclosed public contracts; exact Table L.8/Figures L.16--L.17 route still absent. |

## Report Patch

The active committee report TeX was patched in the Appendix I--L discussion and
final-gate list. The new report language states that exact Appendix I--L
replication remains blocked, but the scientific reconstructions are now
explicit and falsifiable. It avoids treating nonclaims as the endpoint.

Patched report source:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex
```

## AGENTS.md Policy Patch

`AGENTS.md` now contains a `Best Available Scientific Reconstruction Rule`.
The rule says exact same-object replication is the first and strongest target,
but failure to certify exact replication is not a sufficient stopping
condition. A lane labeled blocked, partial, or no-route must ask what the best
scientifically defensible reconstruction still is and what a reader learns
from it.

## Local Checks

- D442 plan exists with skeptical audit, default audit, and evidence contract.
- Reconstruction matrix exists and contains Appendix I, J, K, and L.
- Report text contains best-reconstruction language for all four lanes.
- Targeted scan found no claim that Appendix I--L are same-object replicated.
- PDF build passed:
  `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex`.
- Rebuilt report PDF:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- PDF pages: `298`.
- PDF sha256:
  `4db0d0e5ed45cd6a59ddf2526223214a50734fe3ce4ca7683451aa8b5bbbe72f`.
- Refreshed PDF text contains the D442 reconstruction verdict, including the
  near-frontier Appendix I reconstruction, two-endpoint Appendix J
  reconstruction, ridge-aware Appendix K reconstruction, and four-contract
  Appendix L reconstruction.

## Nonclaims

D442 does not claim exact Appendix I--L same-object replication, paper error,
posterior convergence, absence of private author artifacts, or whole-BGS
completion. It claims that the report now states the best available
scientific reconstructions for Appendix I--L under current evidence.
