# D159 Phase Result: Human Monograph Refresh After Exact-OBC Block

Date: 2026-06-29

## Verdict

```text
D159_MONOGRAPH_REFRESH_COMPILED_WITH_D157_EXACT_OBC_NONCLAIM
```

This is a phase close only. It is not overall BGS project completion and not a
committee-ready final report.

## Work Completed

The D142 human derivation monograph was refreshed as D159 so the reader-facing
PDF now incorporates the D153-D158 counterfactual validation evidence.

The manuscript now distinguishes three separate claims:

1. same-surface pydsge-Dynare likelihood agreement;
2. public author-output counterfactual replay;
3. exact structural OBC validation of the official cumulative policy masks.

The new D159 wording states that the public author-output path reproduces the
headline counterfactual numbers as a stored author-output/runtime object, but
the official cumulative masks are not yet validated as exact structural OBC
counterfactuals.

## Build Evidence

Command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d159.tex
```

Working directory:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d159_human_derivation_monograph_after_exact_obc_block_2026_06_29/
```

Output:

```text
bgs_human_derivation_monograph_d159.pdf
```

PDF properties:

```text
Pages: 201
File size: 1078999 bytes
CreationDate: Mon Jun 29 07:27:38 2026 CST
```

Final build status: successful. The log contains overfull-box warnings, mostly
in long chapter headings and dense paragraphs, but no build-stopping error.

## Rendered Text Check

The PDF was extracted to:

```text
bgs_human_derivation_monograph_d159_pdf_text.txt
```

The extracted text contains the required claim-boundary phrases, including:

```text
author-output runtime reproduction: yes
exact structural OBC validation: not yet
```

The extracted text also contains the D153, D155, and D157 evidence discussion,
including the pydsge OBC flag-1 interpretation, the D155 forced-regime
material-difference result, and the D157 wider-horizon failed exact-OBC
validation result.

## Scientific Interpretation

D159 supports the following narrow statement:

```text
The public author-output path reproduces the reported headline counterfactual
numbers, but the current evidence does not upgrade those effect sizes to
independently validated exact structural OBC counterfactuals.
```

D159 does not support:

```text
final unique BGS model
publication-grade posterior convergence
fully restored active-liquidity/full-54 surface
independent Dynare/OccBin reproduction of the author counterfactual
paper-error accusation
committee-ready final report
overall project completion
```

## Remaining Gap From This Phase

The next scientific frontier is not another short dossier. It is either:

1. an exact-regime or independent OccBin/Dynare counterfactual comparator for
   the official masks; or
2. a final-report integration pass that turns the remaining code, posterior,
   active-liquidity, and exact-OBC gaps into a committee-readable evidence
   package.

The overall goal remains active unless a later phase passes the final code and
final document gates.
