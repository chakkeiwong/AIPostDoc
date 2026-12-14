# BGS D289 Author Sampler Posterior/Convergence Dossier Plan

Date: 2026-07-01

## Objective

Close or sharply narrow the remaining posterior/convergence evidence gap by
mining the captured author sampler:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d270_final_scientific_replication_8h_goal_2026_07_01/output/bgs_final0_sampler.h5
```

D289 must not rerun MCMC. It asks what the stored author sampler can and cannot
support about the published posterior and Appendix N convergence evidence.

Endpoint:

```text
D289_AUTHOR_SAMPLER_POSTERIOR_CONVERGENCE_CERTIFICATE_WITH_LIMITS
D289_AUTHOR_SAMPLER_POSTERIOR_CONVERGENCE_BLOCKED_BY_STRUCTURE_OR_DIAGNOSTICS
D289_AUTHOR_SAMPLER_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What posterior/convergence claims are supported by the captured author HDF sampler that already matches printed Tables 1--2 and Appendix Table D.1? |
| baseline/comparator | Official RES Appendix N text; D270 exact `mcmc_summary()` table route; D270 Appendix N trace dossier; D288 full-draw Figure 4--5 sampler route. |
| primary criterion | Produce a package-local dossier that records HDF structure, acceptance distribution, finite log-probability checks, retained-window summaries, IAT-style diagnostics with `c=50`, split-chain diagnostics, ESS-style diagnostics, and a clear pass/block verdict for publication-grade convergence. |
| veto diagnostics | Captured HDF unreadable; parameter names cannot be mapped to the exact sampler summary; nonfinite retained samples or log probabilities; HDF structure contradicts the published sampler description in a way that prevents exact Appendix N identity; IAT/ESS/R-hat style diagnostics fail a conservative convergence certificate; report claims convergence beyond the evidence. |
| explanatory diagnostics | Per-parameter posterior summaries for retained windows, log-probability trend summaries, acceptance count/fraction distribution, worst parameters by split R-hat and bulk ESS, window sensitivity, and source-text discrepancy table. |
| not concluded | No new posterior estimation, no independent MCMC replication, no exact Appendix N pixel identity, no OBC validation, no final full-BGS truth, no paper-error accusation from diagnostics alone. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the baseline is the official Appendix N description and the captured author sampler, not D246/D282 diagnostic chains on other model surfaces. |
| proxy promotion | PASS: matching printed posterior tables is table evidence; it does not by itself certify convergence. D289 separates table reproduction from convergence evidence. |
| stale context | PASS: D270 captured the sampler and matched Tables 1--2/D.1; D288 closed Figure 4--5 full draw counts. The remaining posterior gap is now convergence/status, not sampler access. |
| hidden assumption | PASS: the HDF has 199 walkers and 4,500 stored iterations, while Appendix N describes 200 chains and 5,000 total samples. This structure discrepancy is a diagnostic input and possible exact-identity blocker. |
| unfair comparison | PASS: D289 will not compare the author sampler to local short chains as if they were the same posterior. D282 remains active-lambda diagnostic evidence only. |
| artifact irrelevance | PASS: the planned artifacts directly answer whether the captured sampler supports a posterior/convergence certificate. |
| command would not answer question | PASS: no new MCMC is run; all diagnostics are computed from the sampler object that produced the exact printed-table route. |
| stop condition | PASS: stop after a result dossier and report patch, or earlier only if the HDF cannot be read or parameter mapping fails. |

Audit verdict:

```text
D289_PLAN_AUDIT_PASS_AUTHOR_SAMPLER_CONVERGENCE_DOSSIER
```

## Work Order

1. Create the D289 package-local evidence directory.
2. Build a script that reads the D270 exact summary and captured sampler HDF.
3. Compute HDF/source-description reconciliation:
   - stored iterations, walkers, dimensions;
   - Appendix N claimed total samples, chains, and retained window;
   - exact-identity status.
4. Compute quantitative diagnostics:
   - acceptance counts and acceptance fractions;
   - finite chain/log-probability fractions;
   - retained-window posterior summaries for last 500, 1,000, 2,000, and full
     4,500 stored iterations;
   - IAT-style diagnostics with window size `c=50`;
   - split-chain R-hat style diagnostics;
   - ESS-style diagnostics from autocorrelation estimates;
   - log-probability trend and best-state location.
5. Write TSV/JSON artifacts and a phase result.
6. Patch the committee report only with reader-facing scientific conclusions:
   what D289 supports, what it blocks, and which final replication blockers
   remain.
7. Rebuild the committee report PDF and refresh extracted text.

## Forbidden

- New MCMC/posterior sampling.
- Source YAML/data/model edits.
- Treating table reproduction as convergence certification.
- Treating the author sampler as independent replication.
- Calling D289 final scientific BGS replication while OBC, final surface, and
  same-object appendix robustness remain open.
