# BGS Code Handoff For TensorFlow / `dsge_hmc`

Date: 2026-07-09 HKT

Purpose: give the next `dsge_hmc` agent a clean starting map for the BGS
TensorFlow port. This note records where the final report is, where the
runnable pydsge/Dynare evidence lives, what matched, and what should not be
overclaimed.

Target TensorFlow repository for the next lane:

```text
/home/chakwong/python/dsge_hmc
```

## Bottom Line

There does not appear to be a separate modified `pydsge` git checkout under
`/home/chakwong/python`. A shallow search for `*pydsge*` repositories found no
standalone repo. The runnable historical pydsge package is installed in the
conda environment:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/
```

The BGS-specific repaired objects are package-local copies, wrappers, YAML
files, Dynare `.mod` files, generated Dynare MATLAB/Octave packages, scripts,
and evidence tables under the BGS foundation corpus. Do not start by looking
for a clean fork named `pydsge`. Start from the package-local surfaces below.

## Final Report

Current final committee-report package:

```text
docs/AIpostdoc/finalBGS/
```

Primary files:

```text
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447_pdf_text.txt
docs/AIpostdoc/finalBGS/bgs_final_senior_pi_readout_d447.md
docs/AIpostdoc/finalBGS/bgs_final_mathdevmcp_audit_close_record_d447.md
```

D447 is a 311-page committee-report candidate. It is the best current
reader-facing report, but it explicitly does not claim final BGS truth, exact
same-object Appendix I--L replication, exact OBC validation, upstream pydsge
correctness, or full pydsge-Dynare likelihood identity over all parameter
vectors.

## Original / Author-Code Witnesses

Author/project source witnesses captured locally:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_estimation_current_pydsge_raw.py
docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml
docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_readme.md
```

Treat these as source witnesses, not as final truth. The working BGS objects
used for later validation are package-local derivatives of these witnesses.

## Data Source And Data Lineage

The upstream estimation data is not hidden inside pydsge. The original captured
author/replication CSV is:

```text
docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/BGS_est_data.csv
```

Both paths are retained copies of the same author estimation data witness. The
source manifest records the CSV hash:

```text
bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
```

The construction witness is:

```text
docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m
```

That MATLAB script downloads and combines FRED series, New York Fed/SOMA
spread/term-premium files, and then writes `BGS_est_data.csv`. The author
README says the included `BGS_est_data.csv` was downloaded on January 18, 2022,
and warns that rerunning `load_data.m` may replace the file and change the data
because source series can be revised. For porting, treat the retained CSV as
the fixed data witness unless a new phase explicitly asks to rebuild the raw
data.

The original author pydsge estimation script reads that data as a semicolon
CSV, sets a zero-lower-bound floor on `FFR`, and loads the sample starting at
`1998Q1`:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_estimation_current_pydsge_raw.py
```

The relevant logic is:

```text
pd.read_csv(data_path, sep=';', index_col='date', parse_dates=True).dropna()
mod.load_data(d0, start='1998Q1')
```

The original CSV has 188 lines including the header, with these columns:

```text
date;GDP;Cons;Inv;Lab;Hours;Infl;Wage;FFR;CB_Bonds;CB_Loans;CBL;CB_Bonds_10Y;BAASpread;GZSpread;ACMTP10;R10obs
```

The restricted BGS pydsge/Dynare surfaces use the YAML observable block rather
than every source CSV column. The active observed variables are:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The observable equations are in:

```text
docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

For the current TensorFlow port, do not feed the raw semicolon CSV directly
unless the port is deliberately reproducing the author script. Start from the
package-local data files paired with the surfaces being tested:

```text
D285 actual-data bridge:
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/local_inputs/BGS_est_data_d279_b16.csv

D296 actual-data copy used to build/replay synthetic parity:
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/local_inputs/BGS_est_data_d296_active_lambda.csv

D139A older B16 bridge:
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/BGS_est_data_d139a_b16.csv
```

Those package-local files also have 188 lines, but their dates are normalized
to quarterly labels such as `1973Q1`, and their delimiter is comma rather than
semicolon. They are the data files referenced by the D285/D296/D139A scripts
and Dynare `.mod` files.

The D296 synthetic parity target uses generated data, not the historical author
series, after the model has been built from the D296 surface:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/local_inputs/d296z0_synthetic.csv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/local_inputs/d296s1_synthetic.csv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/local_inputs/d296s2_synthetic.csv
```

Porting rule of thumb: use D296 synthetic CSVs first to prove TensorFlow
likelihood mechanics; use D285 package-local actual data next for the
multipoint pydsge-Dynare bridge; keep the original author `BGS_est_data.csv`
as the provenance anchor and as the input for any later raw-author-script
replication.

## Current Surface Of Record

The retained live surface is the restricted active-lambda paper-shadow surface,
not the full active-CBL/full-54 model. The authority decision is:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase02_result.md
```

Verdict:

```text
D429_PHASE02_FINAL_SURFACE_AUTHORITY_PASS_WITH_RESTRICTED_SURFACE_OF_RECORD
```

Meaning: the restricted active-lambda surface is the current defensible object
to port first. The full active-CBL/full-54 surface remains blocked by remaining
source/model-design evidence requirements.

## Main pydsge-Dynare Matching Package

Best current code-consistency bridge:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/
```

Key files:

```text
local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml
local_inputs/BGS_est_data_d279_b16.csv
local_inputs/d279_paper_shadow_active_lambda_mode.mat
local_inputs/d279_paper_shadow_active_lambda_runtime.mod
local_inputs/+d279_paper_shadow_active_lambda_runtime/
run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py
run/d285_active_lambda_multipoint_bridge_result.json
run/d285_multipoint_likelihood_bridge.tsv
run/d285_dynare_parameter_order.tsv
d285_phase_result.md
senior_pi_readout_d285.md
```

These key-file paths are relative to the D285 package directory shown above.

Verdict:

```text
D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_PASS
```

What passed: four active-lambda comparison points passed the inherited
likelihood-residual tolerance. The worst absolute pydsge-Dynare likelihood
residual was `0.3258014818303536` log units. The active-lambda mode row has
`lambda_cbl = 0.149`.

Claim boundary: this is restricted-surface multipoint likelihood consistency.
It is not global implementation identity, exact OBC validation, publication
grade convergence, final full-BGS truth, or a paper-error claim.

## Synthetic Same-Surface Validation Package

Best generated-data parity check:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02/
```

Key files:

```text
local_inputs/bgs_rnk_exo_l68a_d296_active_lambda_copy.yaml
local_inputs/BGS_est_data_d296_active_lambda.csv
local_inputs/d296_active_lambda_true_mode.mat
local_inputs/d296_active_lambda_runtime_source.mod
local_inputs/d296s1.mod
local_inputs/d296s2.mod
local_inputs/d296z0.mod
local_inputs/d296s1_synthetic.csv
local_inputs/d296s2_synthetic.csv
local_inputs/d296z0_synthetic.csv
run/d296_active_lambda_same_surface_synthetic_validation.py
run/d296_active_lambda_same_surface_synthetic_validation_result.json
run/d296_parameter_order.tsv
run/d296_measurement_covariance_contract.tsv
run/d296_pydsge_synthetic_accounting.tsv
run/d296_dynare_synthetic_replay.tsv
run/d296_synthetic_parity_summary.tsv
d296_phase_result.md
senior_pi_readout_d296.md
```

These key-file paths are relative to the D296 package directory shown above.

Verdict:

```text
D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN
```

What passed: active-lambda zero-shock and nonzero synthetic paths replayed in
Dynare with same-object likelihood parity. Worst absolute pydsge-Dynare
likelihood residual was `3.8259173607002595e-11`.

This is probably the best first TensorFlow target: reproduce the D296 synthetic
likelihood table in TensorFlow, then compare TensorFlow against both pydsge and
Dynare on the same generated data.

## Earlier B16 Raw/Mode Bridge

Earlier 45-parameter B16 bridge:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/
```

Key files:

```text
local_inputs/d139a_m.mod
local_inputs/d139a_b.mod
local_inputs/d139a_b16_backend_best_raw_mode.mat
run/d139a_same_surface_replication_gate_result.json
run/same_surface_mapping_table.tsv
run/mode_compatibility_table.tsv
run/pydsge_component_accounting.tsv
run/dynare_replay_summary.tsv
run/objective_accounting.tsv
d139a_phase_result.md
senior_pi_readout_d139a.md
```

These key-file paths are relative to the D139A package directory shown above.

Verdict:

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
```

This is useful for historical comparison, but the `dsge_hmc` port should start
from D285/D296 unless it intentionally wants the older B16 restricted raw/mode
object.

## Sampler / Published-Result Evidence

Sampler-backed table and figure route:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/
```

Key files:

```text
output/bgs_final0_sampler.h5
output/bgs_final0_res.npz
output/bgs_final0_meta.npz
run/d270_sampler_table_route.py
run/d270_exact_sampler_table_comparison.py
run/d270_sampler_backed_irf_trace_diagnostic.py
generated_tables/table1_table2_exact_mcmc_summary_comparison.tsv
generated_figures/
d270_phase_result.md
```

These key-file paths are relative to the D270 package directory shown above.

Use this only after the TensorFlow likelihood/state-space implementation
matches D285/D296. The D270 route is valuable for posterior-output comparison,
but it is not the cleanest first object for a new TensorFlow implementation.

## Runtime Notes

The historical pydsge environment is:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

Some old pydsge/grgrlib paths require compatibility handling and writable
cache directories. A bare pydsge import in a restricted context can fail with a
numba cache locator error. The safer pattern for reruns is to use the recorded
phase scripts and set writable caches, for example:

```bash
cd /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02
MPLCONFIGDIR=run/mplconfig NUMBA_CACHE_DIR=run/numba_cache XDG_CACHE_HOME=run/xdg_cache \
  /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python \
  run/d296_active_lambda_same_surface_synthetic_validation.py
```

D285 also calls local Octave/Dynare machinery from its script. Its rerun route
is recorded in:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase01_rerun_command_ledger.md
```

## Suggested `dsge_hmc` TensorFlow Port Ladder

1. Port the D296 restricted active-lambda state-space and measurement object.
   Use the D296 YAML, `.mod`, parameter order, measurement covariance contract,
   and synthetic CSVs.

2. Reproduce D296 synthetic likelihood parity in TensorFlow. The first pass
   should match the D296 pydsge/Dynare synthetic likelihood rows before any
   posterior or HMC work.

3. Reproduce the D285 multipoint likelihood table in TensorFlow. Use the four
   D285 comparison points and the D285 parameter-order table.

4. Only after D285/D296 pass, compare TensorFlow sampler behavior against D270
   sampler artifacts. Keep sampler comparison separate from likelihood
   correctness.

5. Do not promote the TensorFlow implementation to final full-BGS status unless
   a later phase explicitly closes the full active-CBL/full-54 surface gap.

## Nonclaims To Preserve

This handoff does not claim:

- a standalone modified pydsge repository exists;
- upstream pydsge is correct;
- Dynare and pydsge are globally equivalent;
- the full active-CBL/full-54 BGS model is recovered;
- the published paper is wrong;
- posterior convergence or HMC correctness follows from the D285/D296 checks;
- exact OBC/QE/CBL effect-size validation.

The clean scientific target for `dsge_hmc` is narrower and stronger: reproduce
the retained restricted active-lambda surface first, with TensorFlow likelihood
checks pinned to D296 synthetic parity and D285 multipoint pydsge-Dynare
comparisons.
