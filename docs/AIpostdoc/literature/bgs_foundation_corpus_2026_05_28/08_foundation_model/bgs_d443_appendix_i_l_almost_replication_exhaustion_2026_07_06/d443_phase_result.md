# D443 Phase Result: Appendix I--L Almost-Replication Exhaustion

Date: 2026-07-06 HKT

Verdict:

```text
D443_APPENDIX_I_L_ALMOST_REPLICATION_EXHAUSTED_UNDER_CURRENT_PUBLIC_AND_PACKAGE_LOCAL_EVIDENCE
```

D443 completed the Appendix I--L exhaustion pass requested by the PI. The phase
does not claim exact same-object replication. It asks whether the available
public and package-local evidence can get us closer than D442. It can: all
four lanes have best available candidate table proxies or mechanics
certificates. But no lane has a legitimate same-variant figure/output route.

## What Was Checked

- Official RES appendix targets for I--L.
- Fresh public author-code, output, and YAML listings on 2026-07-06.
- Captured author scripts for counterfactuals, IRFs, shock decomposition, and
  table summaries.
- Package-local D304--D443 candidate vectors, route matrices, table proxies,
  sampler diagnostics, and source-contract certificates.

## Key Findings

1. The fresh public route still exposes baseline code only. The public output
   route is not available, and the public YAML listing has no appendix-specific
   BGS model variants.
2. The captured author scripts load the baseline `bgs_final0_meta.npz` object.
   They are methodological templates, not Appendix I--L same-object routes.
3. Appendix I has a near-frontier endogenous-QE candidate, but no posterior,
   counterfactual, or decomposition output route.
4. Appendix J has a strong 1983Q1--2008Q3 covariance-frontier candidate and a
   weaker 1983Q1--2008Q2 alternative, but no endpoint authority or IRF/table
   extraction route.
5. Appendix K is runnable, but D370 sampler draws are diagnostic mechanics,
   not Figures K.13--K.15. D377 remains the governing ridge/nonidentification
   certificate.
6. Appendix L is finite in a source-led approximation, but four public-source
   model contracts remain underclosed before posterior or counterfactual
   output can be defended.

## Artifacts

- Plan:
  `docs/plans/bgs_d443_appendix_i_l_almost_replication_exhaustion_plan_2026_07_06.md`
- Route inventory:
  `run/d443_route_exhaustion_inventory.tsv`
- Route inventory JSON:
  `run/d443_route_exhaustion_inventory.json`
- Fresh public snapshots:
  `public_source_snapshots/github_qe_bgs_code_listing_2026_07_06_d443.json`,
  `public_source_snapshots/github_qe_bgs_output_listing_2026_07_06_d443.json`,
  `public_source_snapshots/github_projectlib_yamls_listing_2026_07_06_d443.json`
- Almost-replication matrix:
  `d443_appendix_i_l_almost_replication_matrix.md`
- Node cards:
  `node_cards/d443_node_appendix_i_almost_replication.md`,
  `node_cards/d443_node_appendix_j_almost_replication.md`,
  `node_cards/d443_node_appendix_k_almost_replication.md`,
  `node_cards/d443_node_appendix_l_almost_replication.md`

## Nonclaims

D443 does not prove that the published appendix is wrong. It does not prove
that no private author artifacts exist. It does not certify exact table
identity, figure identity, posterior convergence, or final full-BGS
replication.

## Next Action

Completed. The committee report was patched with the D443 exhaustion language,
the PDF was rebuilt, and the text extract was refreshed.

## Report Integration Addendum

The D443 report patch adds a reader-facing paragraph explaining that the
captured author scripts load the baseline `bgs_final0_meta.npz`-style object
and therefore are methodological templates rather than Appendix I--L
same-object routes. It also adds the Appendix K correction: D370
block-sampler draws are sampler-mechanics evidence, not a Figure K.13--K.15
route without a reviewed extraction protocol.

PDF build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex
```

Build result:

```text
pages = 298
file_size = 6480960 bytes
pdf_sha256 = 81ef4000b92526299be592a05b70570d1ac2414e1097d7f6981df58928c82745
tex_sha256 = 399faecd686dfaf40c5858dbabd764519d64435bd23975a42e4dc355d309a944
```

Rendered-text checks found the D443 language for:

- the baseline-object limitation;
- Appendix K block-sampler evidence being sampler mechanics only;
- Appendices I--L being almost reconstructed only in the bounded sense;
- the named missing ingredients for Appendix I, J, K, and L.
