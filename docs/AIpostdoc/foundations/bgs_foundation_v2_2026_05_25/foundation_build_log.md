# BGS Foundation v2 Build Log

Date: 2026-05-25

Command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error foundation_chapters.tex
```

Working directory:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/
```

Result:

```text
build_status = success
output = foundation_chapters.pdf
pages = 4
```

Notes:

- First build attempt failed because underscores in metadata strings were interpreted by TeX.
- The metadata macro was patched to use `\detokenize`.
- Second build succeeded.
- After round-01 Claude review, the metadata macro was changed to render as smaller ragged-right
  text. The rebuilt PDF succeeded. One overfull hbox warning remains for an inline code expression
  `exp(uc)=BETA*exp(r-dp(+1)+uc(+1))`; this is a formatting warning, not a build blocker and not a
  missing metadata-linkage issue.

No pydsge, Dynare model run, MCMC/HMC, posterior, or likelihood job was executed.
