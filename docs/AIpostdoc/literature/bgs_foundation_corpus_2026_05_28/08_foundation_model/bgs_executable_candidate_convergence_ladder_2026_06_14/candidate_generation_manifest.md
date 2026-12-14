# Candidate Generation Manifest

Date: 2026-06-14

Source baseline:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.mod
```

Source SHA256:

```text
553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4
```

Generator:

```text
run/generate_convergence_candidates.py
```

The generator creates exactly eight candidate `.mod` files by applying documented L64, L68, and
EQ8 branch edits to the same source baseline. It also appends only the allowed ladder commands:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Candidate Hashes

| candidate | L64 | L68 | EQ8 | file | file SHA256 |
| --- | --- | --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | A | A | A | `run/cand_l64a_l68a_eq8a.mod` | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| `cand_l64a_l68a_eq8b` | A | A | B | `run/cand_l64a_l68a_eq8b.mod` | `ed4556c52e83710999b6dc948e29ede9951c5d455835abd3f1b78919b24ecb4f` |
| `cand_l64a_l68b_eq8a` | A | B | A | `run/cand_l64a_l68b_eq8a.mod` | `87295e6cde2313ddf554002def90052864bdefa4c97cf0b494bf2aa588e50dcd` |
| `cand_l64a_l68b_eq8b` | A | B | B | `run/cand_l64a_l68b_eq8b.mod` | `a78754f06fbacad456e342d4efaef1d4464de5851fa157652e199035b5d5f287` |
| `cand_l64b_l68a_eq8a` | B | A | A | `run/cand_l64b_l68a_eq8a.mod` | `1d3014c535248b39841fe0e81c4532ae58ef3707bbc7849a5fa95b78fb6149ef` |
| `cand_l64b_l68a_eq8b` | B | A | B | `run/cand_l64b_l68a_eq8b.mod` | `f794c14282234a4e51fea71f3aaa713fb83ba0abe8ddcea1e865a651894ea183` |
| `cand_l64b_l68b_eq8a` | B | B | A | `run/cand_l64b_l68b_eq8a.mod` | `e57c6fbd1b3983641de537d3148ff55923277da26da4b779219273df1cbed175` |
| `cand_l64b_l68b_eq8b` | B | B | B | `run/cand_l64b_l68b_eq8b.mod` | `34e67f38e690f69a4103e132f942949086d3ec396d5fad0e29ce629b0b271bb4` |

## Branch Edit Policy

| branch | A treatment | B treatment |
| --- | --- | --- |
| L64 | code/YAML negative `rd(-1)` banker SDF row | printed C75 positive `rd(-1)` row |
| L68 | bank-held `kb`, `bb` new-bankers net-worth row | total `k`, `b` YAML-style row |
| EQ8 | BGS/YAML `(1+betabar*gamma)` investment-shock factor | Smets-Wouters/Pfeifer no-factor capital-law row |

No `L64-C` file is generated because `L64-C` is not a precise source equation.

