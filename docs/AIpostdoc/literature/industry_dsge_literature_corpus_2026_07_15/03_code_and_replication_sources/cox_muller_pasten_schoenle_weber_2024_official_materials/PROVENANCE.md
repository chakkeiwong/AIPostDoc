# Big G: Durable Source And Replication Witness

Captured: 2026-07-18

## Identity And Source Layers

The final publication is Lydia Cox, Gernot J. Mueller, Ernesto Pasten,
Raphael Schoenle, and Michael Weber, "Big G," *Journal of Political Economy*
132(10), 3260--3297 (2024), DOI `10.1086/730426`.

This directory preserves a deliberately bounded witness set under a three-layer
source rule:

1. The 2024 JPE/Crossref records establish final identity and final
   abstract-level claims. The final article itself was closed on the checked
   route.
2. The official Harvard Dataverse package, DOI `10.7910/DVN/8RCMZP`, witnesses
   final code, calibration, empirical implementation, and stored outputs.
3. The open 2020 NBER and Cleveland Fed manuscripts supply the analytical
   derivations and propositions. They are not silently treated as the final
   article.

## Captured Files

- `big_g_crossref_jpe.json`: exact final bibliographic record.
- `big_g_jpe_page.html`: access record for the closed final article.
- `big_g_dataverse_metadata.json`: complete official dataset metadata and file
  metadata; SHA-256 `7157fe7a9e9bf9e760efcdec75b19b55bf04883007d8a992e592d782fef06b39`.
- `big_g_file_inventory.tsv`: 154-file inventory for the approximately
  1.276 GB official package; SHA-256
  `639c08f1e2ed7367fc7280cd574cb262ee6d2e01cc403b41031536ddc9a17638`.
- `README.txt`: official package instructions.
- `selected_code/`: only the small model, driver, VAR, selected data, and
  printed-table files needed for static discrimination.
- `inspected_outputs/`: the official duration ECDF and BLS price-frequency
  figures that were visually inspected.

The technically inspected 2020 manuscripts are stored separately under
`02_citation_closure/source_papers/`:

- `cox_muller_pasten_schoenle_weber_2020_big_g_nber_w27034.pdf`, SHA-256
  `6f014f7cb480f9d2653be24b056a0d95f02c696899e1fa76b0b3666ebb81993f`;
- `cox_muller_pasten_schoenle_weber_2020_big_g_cleveland_wp2015_with_appendix.pdf`,
  SHA-256
  `92dbbde58954193563643765e2bb33d2a0d4f1d2728b0fff7124bef0dea80b5d`.

## Static Inspection Boundary

No R, Stata, MATLAB, Dynare, database, or model command was executed. The full
archive was not downloaded because the metadata and small discriminating files
were enough to answer the L4 question. The package README says that the raw
2001--2019 procurement transactions are about 30 GB, require a user-built
PostgreSQL database, and are not a runnable included-data starting point; its
raw-file link remains the unresolved placeholder `[INSERT URL FOR SITE HERE]`.
The final workflows also require Stata, R, MATLAB, Dynare 5.4, a FRED key, and
external Ramey--Zubairy materials.

The selected `.mod` files are official source witnesses, not locally authored
models and not selected foundations. Static inspection cannot establish
runtime correctness, numerical reproduction, final-publication equivalence of
every output, or scientific validity.

## Material File Hashes

| File | SHA-256 |
| --- | --- |
| `selected_code/modelG.mod` | `7bc9f63312a61fd0491c63fc0b78073906da1a58f85922dcfa88bd6327a3d204` |
| `selected_code/MAIN_generateIRFs.m` | `1db1d4e33e77d950a68b200cdf6a99ce06a41f143738e3fd1ff8e773ef4c7b90` |
| `selected_code/model_htm.mod` | `541a10c563145036daacca898b263f4ce1a2fb2a9ef8e87448d6e2b183bae2dc` |
| `selected_code/MAIN_generateIRFs_htm.m` | `bdfcda1cadb6a5d5ddfae48c1f8e1ae682d7a5d3e6841118d5b3e5919500ff75` |
| `selected_code/VAR.do` | `9ed207bb1d70bea24a65eb1fe6770e534f238b970acb29341065fa2371d2b3d5` |
| `selected_code/contract_data_var.tsv` | `f057a8e6054406803c8d55939e8cf3398ac97249af0cf86494dc3ffab57cc7bd` |
| `inspected_outputs/pooled_duration_ecdfs.pdf` | `32d1416d46cfa2a56c56cae4ff83283e7e7e6b48155c69237567417624cc06ee` |
| `inspected_outputs/calvo_graph_bls_ALL.pdf` | `9ce4afadc200cc4363e2746dec3dffecfa7961d84182ccc779e425e4f8268b58` |

