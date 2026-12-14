# BGS D271 Appendix Mechanism Replication Preflight Phase Result

Date: 2026-07-01

Verdict:

```text
D271_APPENDIX_E_H_BOUNDED_MECHANISM_DIAGNOSTICS_PASS_WITH_F_G_BLOCKERS_OPEN
```

## What Closed

The appendix-mechanism preflight generated bounded sampler-backed candidate
diagnostics for five official appendix mechanism objects:

| object | shock/comparison | posterior draws | status |
| --- | --- | ---: | --- |
| Figure E.1 | central-bank liquidity shock `e_cbl` | 160 | generated candidate diagnostic |
| Figure E.2 | government-bond purchase shock `e_qe_b` | 160 | generated candidate diagnostic |
| Figure E.3 | accommodative monetary-policy shock `e_r` | 160 | generated candidate diagnostic |
| Figure H.7 | monetary-policy shock versus capital-security purchases | 160 | generated candidate comparison |
| Figure H.8 | monetary-policy shock versus government-bond purchases | 160 | generated candidate comparison |

The run used the D270 captured author sampler
`bgs_final0_sampler.h5` with SHA256
`a268773968d8d9c013d88853bcbf33e850ad9ac67b640c83560a474730352ee5`,
the historical Python 3.8 pydsge environment, and package-local compatibility
settings. The run completed in about `400.24` wall-clock seconds.

Appendix M's AR(2) peak-response formula is now implemented as a scaling
diagnostic for the QE-bond and QE-capital shock normalizations. This is useful
mechanism evidence because the appendix's extra IRF objects no longer remain
an undifferentiated open gap.

## What Remains Open

The generated E/H figures are bounded sampler-backed candidate diagnostics.
They are not exact published figure identities, not plotted-coordinate
comparisons against the RES appendix, and not independent Dynare validation.
The E.1 liquidity scaling, E.3 monetary-policy sign/scale, and H.7/H.8
output-matching scaling remain candidate mappings unless a later source or
coordinate comparison verifies them.

Figures F.4--F.5 remain blocked because the captured author witnesses include
`shock_decomposition.py`, but the saved `rdict` or smoothed-state object needed
by that script is not present in the D140/D270 output package.

Figure G.6 remains blocked because no dedicated expected-duration code or
stored duration object has been captured, and the object is tied to the open
lower-bound/OBC validation boundary.

The phase does not select final full-BGS, validate official QE/CBL effect
sizes, close exact OBC validation, or produce matched final pydsge/Dynare code.

## Main Artifacts

- `generated_tables/d271_appendix_mechanism_object_map.tsv`
- `run/d271_appendix_irf_generation_status.tsv`
- `run/d271_appendix_mechanism_irf_preflight_result.json`
- `run/d271_manifest.tsv`
- `generated_figures/d271_E1_bounded_sampler_irf.png`
- `generated_figures/d271_E2_bounded_sampler_irf.png`
- `generated_figures/d271_E3_bounded_sampler_irf.png`
- `generated_figures/d271_H7_bounded_sampler_comparison.png`
- `generated_figures/d271_H8_bounded_sampler_comparison.png`

## Next Frontier

The next scientific frontier should not redo the E/H bounded IRF generation.
The remaining published-object lanes are:

1. historical shock decompositions F.4--F.5, if a source-backed way to recreate
   the missing smoothed-state object can be built from captured posterior draws
   and author extraction code;
2. Figure G.6 expected ZLB durations, if a source-backed duration object or
   independent comparator can be identified;
3. robustness/model-extension appendices I--L; and
4. the harder final-scientific gates: exact OBC or accepted approximation,
   full active-CBL surface choice, and matched final pydsge/Dynare code.

