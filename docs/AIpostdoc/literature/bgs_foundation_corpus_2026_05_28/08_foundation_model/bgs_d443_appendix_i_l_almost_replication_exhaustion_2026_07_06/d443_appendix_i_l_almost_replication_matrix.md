# D443 Appendix I--L Almost-Replication Exhaustion Matrix

Date: 2026-07-06 HKT

Verdict:

```text
D443_APPENDIX_I_L_ALMOST_REPLICATION_EXHAUSTED_UNDER_CURRENT_PUBLIC_AND_PACKAGE_LOCAL_EVIDENCE
```

D443 pushes D442's best-reconstruction statement one step further. The question
is not only whether the exact same appendix objects are public. The question is
whether the available paper, appendix, public code, public output route, YAML
files, package-local variants, candidate vectors, and bounded diagnostics allow
us to get closer to the published Appendix I--L tables and figures.

The answer is precise. For all four lanes, we can defend candidate table
proxies or mechanics certificates. For none of the four lanes do we have a
legitimate same-variant figure route. The common missing object is not a vague
"more debugging" problem. The missing object is an appendix-specific posterior,
draw, counterfactual, IRF, decomposition, or extraction route.

## Fresh Public-Route Check

D443 refreshed the bounded public author-route evidence on 2026-07-06:

| object | status |
| --- | --- |
| `qe_bgs/code` listing | present; nine baseline scripts/YAML files |
| `qe_bgs/output` listing | 404 / not public |
| `yamls` listing | present; only baseline `bgs_rnk_exo.yaml` is BGS-specific |

Fresh snapshot hashes:

| snapshot | sha256 |
| --- | --- |
| `github_qe_bgs_code_listing_2026_07_06_d443.json` | `f251343489195f64455ca26b5ab5249985ae143f3f114949cf6b490ca90c0e20` |
| `github_qe_bgs_output_listing_2026_07_06_d443.json` | `0f74c8b9c1f03a2b9d2da1ebe4f7c027ecb616202d539401c259562157c5a216` |
| `github_projectlib_yamls_listing_2026_07_06_d443.json` | `30141bb9aea8b171afc3848fd6ff6a23a05c1a8ec1539345cc155ad3636cff14` |

The fresh hashes match the previous route evidence in substance: the public
code route exposes baseline scripts, but no appendix-specific output directory
or posterior object.

Public-route negative checklist:

- `qe_bgs/code` contains the baseline BGS YAML and baseline analysis scripts;
  it does not expose Appendix I endogenous-QE, Appendix J pre-crisis, Appendix
  K extended-sample, or Appendix L borrowing-household posterior/output
  objects.
- `qe_bgs/output` is not a public repository-content object.
- `yamls` contains only one BGS-specific YAML, the baseline
  `bgs_rnk_exo.yaml`; it does not contain appendix-specific BGS YAML variants.

## Author-Script Object Identity

The captured author scripts are useful templates, but they are not Appendix
I--L same-object routes. The scripts inspected in D443 load
`bgs_final0_meta.npz` and then obtain baseline posterior parameters, residual
shocks, or simulations from that baseline object:

- `counterfactuals.py` loads `bgs_final0_meta.npz`, calls `DSGE.load`, calls
  `load_estim`, loads residual shocks, and writes baseline no-QE
  counterfactual plots.
- `irfs1.py` and `irfs2.py` load the same baseline object and sample prior or
  posterior parameters from it for baseline IRF plots.
- `shock_decomposition.py` loads the same baseline object and computes the
  baseline historical decomposition.
- `estimation_summary.py` loads the same baseline object for the baseline
  posterior table route.

Therefore these scripts can explain how the authors generated baseline figures
and tables. They do not by themselves generate Appendix I endogenous-QE,
Appendix J pre-crisis, Appendix K extended-sample, or Appendix L
borrowing-household results unless the corresponding appendix-specific
metadata/posterior/output objects are supplied.

## Lane Matrix

| lane | published target | best current candidate | almost-replication status | genuine missing ingredient |
| --- | --- | --- | --- | --- |
| Appendix I | Tables I.2--I.3; Figures I.9--I.10 | Source-root-projected endogenous-QE candidate with official shock-scale anchors and D433/D434 `sig_qe_k` profile | Candidate table proxy only. The table-anchor route is informative, but the figure route is missing. | Same-variant endogenous-QE posterior/output object; parameter-table extraction route; no-QE counterfactual route; endogenous asset-purchase decomposition route. |
| Appendix J | Tables J.4--J.5; Figures J.11--J.12 | Two strict pre-crisis endpoints. The 1983Q1--2008Q3 prose endpoint is the strongest covariance-frontier nominee after official table-mode and interval replay, while 1983Q1--2008Q2 remains legitimate because it follows the printed table label. | Candidate table proxy only. The endpoint ambiguity is narrowed but not closed. | Official endpoint authority; same-endpoint posterior/draw object; Table J extraction route; Figure J IRF route. |
| Appendix K | Tables K.6--K.7; Figures K.13--K.15 | Runnable extended-sample object with source-supported ridge/nonidentification certificate. | Candidate mechanics/table certificate only. D370 sampler draws are diagnostic sampler mechanics, not a Figure K.13--K.15 route. | Same-object extended-sample posterior/output object, or a reviewed ridge-aware posterior-functional protocol tied to the published tables and figures; counterfactual/IRF extraction route. |
| Appendix L | Table L.8; Figures L.16--L.17 | Finite borrowing-household/private-loan approximation with four source-contract omissions. | Candidate table proxy only. The public model contract remains underclosed before a posterior or counterfactual route is legitimate. | Borrower/private-loan model contracts; finite same-object posterior/output route; Table L extraction route; no-QE counterfactual routes. |

## Lane Details

### Appendix I

The official Appendix I target is an endogenous-QE model. Tables I.2--I.3
report posterior estimates, Figure I.9 reports no-QE counterfactuals, and
Figure I.10 reports a historical decomposition of endogenous asset purchases.

The best candidate object is the source-root-projected endogenous-QE pydsge
candidate with official shock-scale anchors. D432 shows that official
shock-scale anchors are not cosmetic: replacing only
`\sigma_{cbl}`, `\sigma_{qeb}`, and `\sigma_{qek}` raises the local posterior
kernel by about 452.66 log units relative to the earlier source-root candidate.
D433 then improves that candidate by about 24.92 more log units. D434 shows the
remaining tension clearly: the best tested inside value at the official
`\sigma_{qek}` 95 percent endpoint, 0.162, gives log probability about
-633.36, while the outside probe at 0.190 gives about -623.49.

This is a real scientific result: Appendix I can be almost reconstructed as a
near-frontier endogenous-QE candidate with a capital-purchase shock-scale
tension. It is not a table or figure replication, because there is no recovered
same-variant posterior/draw object and no Appendix I counterfactual or
decomposition extraction route.

### Appendix J

The official Appendix J target is the benchmark model estimated on the
pre-crisis sample. The text says 1983:I--2008:III, while Tables J.4--J.5 are
labeled 1983:I--2008:II. Figures J.11--J.12 report QE-shock IRFs.

The best candidate object is a two-node endpoint reconstruction. The table-label
endpoint, 1983Q1--2008Q2, remains legitimate because it follows the printed
table caption. The prose endpoint, 1983Q1--2008Q3, is currently the stronger
candidate because after official table-mode and official-interval replay it has
a clean local curvature/proposal preflight, with remaining proposal gain about
0.421. The table-label endpoint is still locally partial, with remaining
proposal gain about 1.192 even after the interval repair.

D438 is the closest public same-object replay available without the missing
Appendix J sampler. The printed-mode vector excluding the labor-mean row is
finite for both endpoints and improves the local posterior kernel by about
47.82 log units for 2008Q2 and about 58.31 log units for 2008Q3 relative to the
D351 candidates. D439 then shows the split: the 2008Q3 repair is stronger,
while the 2008Q2 repair keeps pushing the capital-adjustment-cost parameter
toward the lower tail of the printed interval.

This is an almost-replication of the parameter-table surface, not of the
published posterior table or figures. The missing ingredients are endpoint
authority, same-endpoint posterior/draws, and the IRF extraction route for
Figures J.11--J.12.

### Appendix K

The official Appendix K target is the benchmark model estimated on the extended
sample 1983:I--2019:IV. Tables K.6--K.7 report posterior estimates, Figure
K.13 reports no-QE counterfactuals, and Figures K.14--K.15 report QE-shock
IRFs.

The best candidate object is not a clean mode-centered posterior table. It is a
runnable extended-sample mechanics object with ridge-like or weakly identified
posterior geometry. D377 is the controlling certificate: no missing
source/YAML/prior/observable/data contract repair candidate was found, and the
best source-guarded transformed-coordinate move gains only about 0.070 log
posterior units, below the 0.5 promotion threshold.

D443 corrects an earlier possible overclassification. The D370 block-sampler
draw file exists and contains sampler mechanics evidence, but D370 itself says
R-hat proxy passes only 1/54 parameters and the run is not Appendix K
replication. Without an extraction script that maps those draws to Tables
K.6--K.7 or Figures K.13--K.15, the draw file is diagnostic output, not a
published-figure route.

Appendix K is therefore exhausted for same-variant table/figure routes under
current evidence as a runnable ridge-aware mechanics reconstruction. The next
scientifically valid way to move it would be either a same-object
extended-sample posterior/output object, or a reviewed ridge-aware
posterior-functional protocol explicitly tied to the published Appendix K
tables and figures.

### Appendix L

The official Appendix L target is the borrowing-household model. Table L.8
reports posterior estimates, and Figures L.16--L.17 repeat the no-QE
counterfactual analysis for the borrowing-household model.

The best candidate object is a finite borrowing-household/private-loan
approximation. D419 tests the source-backed private-loan scale and debt
stabilizer sensitivities. Seven of twelve variants are finite; the best center
variant is the 0.05 private-loan scale with log probability about -10934.15.
But the geometry is not repaired: the best profile gain remains about 26.33,
well above the 9.48 repair threshold, and no repair candidate is found.

The genuine missing ingredients are model-contract objects, not just runtime
time. The public appendix/code do not pin down the private-loan stock or bank
private-loan balance-sheet scale, patient/borrower aggregation for consumption
and labor observables, borrower-debt stabilizer calibration, or the
BAA/private-loan measurement and covariance route. Until those contracts are
supplied, a posterior or no-QE counterfactual route would be a conjectural
model, not same-object Appendix L replication.

## Exhaustion Claim And Nonclaims

D443 exhausts the current public/package-local means for Appendices I--L in the
following bounded sense:

1. The official Appendix I--L targets were rechecked against the RES appendix.
2. The public author code, output, and YAML listings were refreshed.
3. The author figure/table scripts were inspected for object identity.
4. The package-local candidate vectors, route matrices, table proxies,
   sampler diagnostics, and source-contract certificates were inventoried.
5. Each remaining blocker now has an overturning object.

D443 does not prove that no private author artifacts exist. It does not prove
that the published appendix is wrong. It does not certify posterior
convergence, figure identity, table identity, or final full-BGS replication.

The strongest scientific conclusion is:

```text
Appendices I--L are almost reconstructed as far as the current public and
package-local evidence allows. The remaining gaps are genuine under that
evidence because each requires an appendix-specific posterior/output/extraction
object or a missing source/model contract that is not present in the refreshed
public route or package-local corpus.
```
