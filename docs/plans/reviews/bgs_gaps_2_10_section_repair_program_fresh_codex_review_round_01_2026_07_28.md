# Fresh Codex Review: BGS Gaps 2--10 Repair Program

Date: 2026-07-28

Reviewer: fresh ephemeral Codex, read-only workspace

## Findings

1. **Critical: required statistical derivations may remain after the verdict.**
   R9 assigns parameter, prior, Jacobian, covariance, observable, and software
   translations, but Stage 4 permits them in Chapters 17--18 and the technical
   appendices and checks only that each appendix conclusion appeared before the
   verdict. That permits a prose summary before Part VI while a filter,
   transform, prior-Jacobian, Hessian/covariance, or derived-parameter
   derivation remains post-verdict. The audit treats those derivations
   themselves as unresolved G2/G5 obligations. Require every reader-needed
   derivation supporting the verdict in Chapters 17--19; appendices may retain
   only exhaustive implementation and numerical detail.

2. **Critical: the preservation check is section-complete, not
   equation-complete.** The final audit reconciles 507 reader-facing entries
   and checks equation preservation only “where applicable.” Counts and
   section-level presence cannot show that every displayed relation retained
   its role, assumptions, equality status, source, algebra, and downstream
   use. Add a stable-ID disposition for every active display, figure, table,
   citation, and mechanism-bearing derivation step, including baseline and
   final locations and an explicit removal/relocation justification.

3. **High: the point-by-point map omits diagnosed obligations and defers real
   coverage until execution.** The reviewed plan did not explicitly assign the
   complete SW household Lagrangian and coefficient normalization; OccBin
   dimensions and NK-to-matrix mapping; C.22--C.51 choice, policy, and clearing
   explanations; C.86--C.96 stationarity, initialization, and receiver
   equations; the substitutions required by 15.12; or correction of the
   overstrong 16.12 premise. The complete audit-to-owner-to-repair map must
   exist before execution.

4. **High: deletion/recomposition precedes bidirectional Chapter 19
   reconciliation.** The plan removes or restructures late summaries before
   R11 compares their unique issues to Chapter 19. Complete the
   source-block/destination/Chapter-19 map first, instantiate and verify
   destinations, and only then remove material from the rendered path.

5. **High: the recovery boundary is volatile and does not bind every
   dependency.** The plan makes `/tmp` authoritative for an entirely untracked
   target. The active graph also uses conditional self-inclusion and figures
   outside the target directory. Create a durable baseline plus a manifest
   hashing every active TeX input, conditional slice, figure, and other
   compiled dependency; define target hashes explicitly and recheck all of
   them before each stage.

6. **High: material-classification defaults and scientific stop conditions are
   not audited.** Classification as move-before-verdict, retain-technical,
   retain-provenance, or remove-exact-duplication lacks provenance,
   justification, failure mode, and an early diagnostic. The plan also lacks
   explicit stops when a derivation would select a live specification, invent
   source-omitted mathematics, change the scientific verdict, or assign a
   posterior result to an unresolved current-versus-superseded model. Add a
   default/assumption audit and stop rather than editorially repair across
   those scientific boundaries.

7. **Medium: story, human tone, recurrence, and humor are protected only
   nominally.** No-regression checks do not record the running QE case, belief
   changes, purposeful callbacks, human tone, or existing explanatory humor.
   Add explicit narrative no-regression judgments at each chapter and Part
   boundary. Humor need not increase, but useful recognition, examples, and
   callbacks need mapped dispositions.

The exact master/PDF baseline is not stale. Proxy metrics are correctly
classified as explanatory only, domain-language and useful-limitation repairs
are substantial, the page-inspection protocol correctly requires every final
page at normal resolution in order, and independent human acceptance remains
properly pending. Those strengths do not close the defects above.

VERDICT: REVISE
