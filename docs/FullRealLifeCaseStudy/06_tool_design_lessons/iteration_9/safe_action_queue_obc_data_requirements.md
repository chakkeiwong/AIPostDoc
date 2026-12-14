# Iteration 9 MCP Requirements: OBC And Data Gates

Date: 2026-05-16T01:51:04+08:00

## DynareMCP

- Add an `inspect_obc_constraints` tool that recognizes:
  - literal `max(x_bar, rn)`;
  - product-zero complementarity plus required inequalities;
  - pydsge-style `r = rn` placeholders with `x_bar`.
- Tag `r = rn` as `obc_source_placeholder` when constraint metadata says it is not an ordinary
  unconstrained equality.
- Add inequality/complementarity objects to model IR instead of reducing them to arithmetic
  residuals.
- Fix residual summary reporting so zero residual equations are not listed as high-residual
  equations.
- Add CLI output-file support for translation/residual diagnostics so overnight pilots can retain
  exact JSON evidence without shell redirection.

## ResearchAssistant

- Extract paper statements that point to public code/data repositories and convert them into
  permission-aware evidence queues.
- Recognize data appendix -> code/data README -> final dataset -> transform script chains.

## MathDevMCP

- Add complementarity-system templates with inequalities, product-zero/disjunction forms, and
  regime tests.

## Cross-MCP Orchestration

- Keep the safe-action queue as default behavior.
- Promote data-contract states through: formula-only, final-dataset observed, transform-script
  witnessed, transform parity checked, production-approved, likelihood-ready.
- Refresh final reports after later tree-search iterations so stale "blocked" statements do not
  survive once new evidence has been collected.
