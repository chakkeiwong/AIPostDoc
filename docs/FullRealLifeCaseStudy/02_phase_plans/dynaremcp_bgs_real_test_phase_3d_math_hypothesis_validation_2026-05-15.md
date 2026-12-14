# BGS Real Test Phase 3d Subplan: Mathematical Hypothesis Validation

Date: 2026-05-15
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: MathDevMCP and local symbolic algebra
Status: governed planning artifact; ready for safe execution

## Goal

Take the surviving Phase 3c hypotheses for the remaining blockers and test their mathematical
validity where possible. The phase should distinguish:

- algebraically equivalent under explicit symbol mappings,
- equivalent only after adding a convention or shock exclusion,
- not equivalent under the tested hypothesis,
- blocked because the source transcription/evidence is insufficient.
- paper world valid but code world suspect,
- code/YAML world valid but paper witness suspect,
- both paper and code worlds rejected by independent derivation.

The rule remains charitable and scientific: test explicit worlds and record candidate author errors
or code bugs only when the relevant reasonable worlds fail. Do not privilege paper or code.

This phase should behave like a forensic mathematical detective. When a test fails, derive or
identify the mathematical artifact that would make the issue decidable, then formulate the next
test. Do not stop at "mismatch found" unless the current scope forbids the next test.

## Scope

Allowed:

- write only under `/tmp/dynaremcp_bgs_real_test`;
- use existing Phase 1-4 pilot artifacts;
- run local symbolic checks over manually normalized equations;
- run MathDevMCP proof/check commands as diagnostics when available;
- record tool gaps, including unavailable symbolic backends.

Forbidden:

- downloading additional source or data;
- cloning repositories;
- installing packages;
- running pydsge, Dynare, replication code, MCMC, HMC, posterior jobs, or long numerical jobs;
- generating Dynare code from equations that are not mathematically validated;
- claiming an author error before all represented author-correct hypotheses fail.
- replacing mathematical validation with local implementation fixes.

## Instructions

1. Read Phase 3b transcription/comparison ledgers and Phase 3c hypothesis ledger.
2. Select the remaining blockers:
   - effective-capital/timing: C.62-C.63;
   - banking block: C.71, C.75-C.77;
   - OBC/ZLB: C.80;
   - data semantics: Appendix A formula mappings;
   - parser/normalization items: C.52, C.55-C.59, C.67-C.68 where algebraic tests are possible.
3. For each selected hypothesis, write an explicit mathematical mapping.
4. Where possible, derive the residual from primitives or local first-order conditions and compare
   paper and code residuals to that derived residual.
5. Use symbolic simplification for algebraic equivalence where possible.
6. For hypotheses that cannot be symbolically tested, create a problem-card entry recording:
   - the missing primitive,
   - the mathematical artifact to derive,
   - the evidence needed,
   - the next test that would distinguish surviving worlds.
7. For each failed mapping, state whether the failure rejects only that mapping, the literal paper
   world, the code/YAML world, or all currently reasonable worlds.
7. Write:
   - `04_model_note/phase3d_math/hypothesis_math_tests.json`;
   - `04_model_note/phase3d_math/mathematical_validation_report.md`;
   - `04_model_note/phase3d_math/candidate_author_errors_math.md`;
   - `04_model_note/phase3d_math/problem_cards_math.json`;
   - `07_process_logs/phase3d_math_hypothesis_validation.md`.
8. Update run manifest, tool trace, morning review report, and learning notes when a test exposes a
   repeatable MCP/tooling gap.

## Success Criteria

- Every tested item has a clear mathematical hypothesis, method, result, and limitations.
- Every failed or blocked test has a next mathematical artifact or evidence request.
- Algebraic equivalence claims include explicit mappings.
- Failed tests reject only the tested world/mapping, not the author or codebase, unless all
  plausible worlds fail.
- Phase 5 remains blocked unless a closed validated model exists.

## Veto Conditions

- Stop if a required equation cannot be traced to Phase 3b/3c evidence.
- Stop if symbolic testing would require adding undocumented model equations.
- Stop if a candidate error would be claimed from a parser artifact or single failed hypothesis.
