# M20 pydsge/YAML Runtime Compatibility And Setup Lane

Dossier status: `batch1_dossier`

Macro episode: `M20`

## Objective

Record how the project turned pydsge from a confusing runtime obstacle into a
bounded evidence source with clear limits.

## Starting Belief

The natural early instinct was to debug pydsge until the BGS YAML ran in the
current environment. The better belief that emerged was that executable
semantics had to be recovered under a historically compatible stack, then
matched against Dynare only under declared candidate surfaces and observables.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/d264_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d37_isolated_pydsge_import_parse_data_preflight_2026_06_18/senior_pi_readout.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22/senior_pi_readout_d68.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d67_pydsge_dynare_matching_update_2026_06_22/senior_pi_readout_d67.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/senior_pi_readout_d125.md`

## What Happened

D37 found that modern Python 3.10 pydsge work failed on the BGS YAML even after
shims, but the historical Python 3.8 environment with older NumPy, SciPy,
Pandas, and SymPy parsed the local BGS YAML, read the data, applied the lower
bound, and loaded 11 observables over the intended 1973Q1-2019Q4 window.

D67 and D68 then turned that runtime fact into a sharper implementation
question. The D63/D64 restricted Dynare candidates used the same 11
observables and 187-row data copies as pydsge, and package-local restricted
YAMLs ran with finite setup/log-likelihood diagnostics. But pydsge-Dynare
likelihood equivalence was not yet certified. The candidates were restricted
43-row surfaces, while pydsge carried a 54-row prior contract.

D125 later solved a separate runtime problem: restricted fixed-low-`lamb_cbl`
posterior diagnostics completed only after thread limits were made explicit.
Two independent 64-by-8192 replicates were finite, moved, and agreed enough
for a current-best restricted report. This did not solve active `lamb_cbl`,
the full 54-row surface, counterfactuals, or final BGS truth.

D264 added an important correction to the report: pydsge was documented as a
Python numerical stack using NumPy/SciPy/Numba/emcee/pathos/grgrlib, not
PyTorch or TensorFlow. It also put official RES source-integrity checks beside
runtime evidence.

## Result

The lane produced a usable pydsge runtime route and restricted candidate
diagnostics. It did not produce upstream pydsge correctness, full BGS parity,
or final posterior validity.

## Failure Or Success Mechanism

The success mechanism was environment realism: use the stack in which the
historical code actually runs, then make every later comparison surface
specific.

The failure mechanism was treating "pydsge runs" as one gate. In fact it split
into parsing, data loading, lower-bound handling, observable alignment,
restricted setup/loglike checks, posterior mechanics, and cross-implementation
matching.

## Lesson Recorded

Runtime recovery is not replication. A repaired or compatible executable lane
becomes scientific evidence only after it is tied to a named candidate surface,
declared observables, data rows, parameter contract, and nonclaim boundary.

## Later Obedience Or Violation

Later work obeyed this lesson by stating that pydsge-Dynare bridges were
declared-surface diagnostics rather than global equality proofs. Earlier
debugging violated it whenever pydsge runtime failures were allowed to distract
from source-model reconstruction.

## Claims Not Made

- This dossier does not claim pydsge is upstream-correct.
- It does not claim pydsge-Dynare likelihood equality for all parameters.
- It does not claim the full 54-row BGS surface is repaired.
- It does not claim posterior convergence beyond the restricted diagnostics.
