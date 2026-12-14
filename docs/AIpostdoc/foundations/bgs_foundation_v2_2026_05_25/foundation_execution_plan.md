# BGS Foundation v2 Execution Plan

Date: 2026-05-25

Objective-output contract: build a canonical foundation package for BGS rescue from the accepted
Stage 2 substrate, without writing Snapshot 07 and without running pydsge, Dynare, MCMC/HMC,
posterior, or likelihood jobs.

## Accepted Substrate

Claude accepted the Stage 2 substrate in `claude_substrate_review.md`. The accepted primary
foundation is:

```text
PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB model,
        Section 5 plus model_dnk code pair.
```

## Execution Boundary

Allowed:

- write baseline foundation chapters for FEQ-NK-002 through FEQ-NK-009;
- use source IDs, notation IDs, derivation IDs, and code block IDs from the accepted substrate;
- map BGS/QE/banking material as extensions, deviations, or open gaps.

Forbidden:

- claim BGS model correctness;
- claim local executable baseline run;
- write Snapshot 07 before the foundation package passes review;
- display BGS/SW/QE/banking equations whose derivation rows remain pending or blocked.

## Plan

1. Create alias/summary files required by the generic foundation package.
2. Write `foundation_chapters.tex` with metadata on every displayed equation.
3. Use `no_mod_foundation_certificate.md` rather than creating or running external code.
4. Create source-LaTeX-code alignment and project-extension maps.
5. Fill a live foundation coverage gate, readiness audit, and final report.
6. Build the PDF if local LaTeX tooling works.
7. Run Claude foundation reviews.

## Stop Conditions

Stop before Snapshot 07 if:

- Claude rejects the foundation package after allowed repair rounds;
- the foundation package honestly fails the gate;
- build tooling is missing and no source-level review can proceed;
- a human explicitly pauses or redirects.
