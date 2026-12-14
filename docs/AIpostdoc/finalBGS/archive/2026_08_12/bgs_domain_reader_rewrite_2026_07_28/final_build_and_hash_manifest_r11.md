# Final Build And Hash Manifest r11

Date: 2026-07-29

Status: `author_build_complete_independent_reader_pending`

## Bound Artifacts

| Artifact | SHA-256 / value |
| --- | --- |
| Active TeX | `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef` |
| Final PDF | `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375` |
| Build directory | `/tmp/bgs_gaps_2_10_final_build_r11` |
| Physical pages | 415 |
| Extracted PDF words (Python whitespace count) | 173,180 |
| Extracted PDF bytes | 1,348,298 |
| Extracted PDF lines | 19,539 |
| Source lines / rough words / bytes | 15,160 / 103,352 / 786,086 |
| Source labels / compiled labels | 270 / 871 |
| Figures / tabular environments / bibliography entries | 27 / 36 / 14 |

## Command And Environment

```bash
cd docs/AIpostdoc/finalBGS
latexmk -g -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=/tmp/bgs_gaps_2_10_final_build_r11 \
  bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex
```

- `latexmk` 4.88
- pdfTeX 1.40.29, TeX Live 2026
- Python 3.11.15
- CPU-only document build; GPU not applicable
- Random seeds: not applicable

## Build Diagnostics

- Fatal errors: 0
- Undefined references/citations: 0 in the final log
- Duplicate labels: 0
- Overfull boxes: 0
- Underfull boxes: 16, all in dense table or technical prose rows
- Figure paths: 27/27 resolved from the actual LaTeX build root

The underfull warnings are retained as typography diagnostics and did not
produce clipping or margin contact in the final rendered-page inspection.

## Content Delta

Against the frozen baseline master TeX, the active master contains 880 added
and 572 removed lines in the source diff. The change is distributed across the
reader route, derivation chapters, statistical exposition, Chapter 19, and
post-verdict technical classification. It is not a front-matter-only change
and was not optimized toward a page-count reduction.

## Claim Boundary

This manifest records reproducibility and structural evidence. It does not
certify readability, mathematical truth of every displayed equation, exact
full-BGS uniqueness, posterior convergence, exact official-mask OBC validity,
or human reader acceptance.
