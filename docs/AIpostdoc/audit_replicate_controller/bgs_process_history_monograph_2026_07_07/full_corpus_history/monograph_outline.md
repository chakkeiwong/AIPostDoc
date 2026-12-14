# BGS Process-History Monograph V3 Outline

Date: 2026-07-07

Status:

```text
PHASE6_OUTLINE_NOT_FINAL_MONOGRAPH_PROSE
```

Evidence base:

```text
full_corpus_history/episode_dossier_index.md
full_corpus_history/episode_dossiers/
full_corpus_history/cross_episode_lesson_matrix.tsv
full_corpus_history/cross_episode_lesson_synthesis.md
```

## Design Principle

The V3 monograph should tell the BGS replication story as a human-readable
research history. It should not follow artifact directories. It should teach a
new reader what BGS was trying to do, why exact replication was hard, how the
project learned to separate evidence classes, what final restricted verdict
was defensible, and what this teaches the future audit-replicate controller.

Raw inventories, detailed ledgers, and large file lists remain sidecars. The
main text earns its length through explanation.

## Proposed Chapter Sequence

### Chapter 1: Why This Was Not A Normal Replication

Reader job: introduce BGS, the replication target, the difference between
paper claims, appendix claims, author code, pydsge objects, Dynare objects,
figures/tables, counterfactuals, and final committee-report claims.

Core episodes: M03, M05, M06, M11, M12.

Core lessons: L01, L08, L10.

This chapter should make clear that the project is not a victory lap. It is a
history of learning how to make the strongest defensible reconstruction while
refusing both lazy caution and reckless accusation.

### Chapter 2: The Early Control System Helped, But It Did Not Understand The Science

Reader job: explain the May governance and Trial 1 machinery in plain terms:
why plans, stop certificates, and review loops were useful; why they still
failed to produce a thesis-grade or committee-ready scientific document.

Core episodes: M05, M16, M17, M18.

Core lessons: L08, L12, L13.

This chapter should include the recurring failure: the agent could satisfy a
local rule, produce many artifacts, and still leave the senior PI asking what
had actually been learned.

### Chapter 3: From Artifact Pile To Foundation Spine

Reader job: show why BGS had to be reconstructed from baseline models, source
equations, official code/YAML witnesses, and candidate branches before
serious debugging could be trusted.

Core episodes: M13, M18, M19, M20.

Core lessons: L02, L03, L09, L11.

This chapter should introduce foundation-first reconstruction as the turning
point from broad candidate search to source-led scientific work.

### Chapter 4: Candidate Worlds, Not One Magic Model

Reader job: explain the hypothesis-node/candidate-family method: paper/code
ambiguity creates branches; branches are ranked by source support, code
support, math coherence, runtime behavior, and falsifiers.

Core episodes: M01, M13, M15.

Core lessons: L03, L04, L15.

This chapter should use active liquidity/CBL and L68-style branch logic as
examples of why a parameter or equation variant can define a different
scientific object.

### Chapter 5: pydsge And Dynare Became Witnesses, Not Judges

Reader job: explain how pydsge was recovered under a compatible runtime, how
Dynare was used as an independent same-surface comparison instrument, and why
neither tool alone proved the model.

Core episodes: M04, M14, M20.

Core lessons: L01, L04, L11, L14.

This chapter should distinguish parsing, data loading, observable alignment,
selected-point likelihood agreement, prefix-path comparison, and broader
scientific validation.

### Chapter 6: The Evidence Ladder

Reader job: teach the layered validation logic: runtime recovery, finite/PD
modes, same-surface likelihood parity, synthetic-data checks, posterior
diagnostics, author-output replay, independent regeneration, and structural
counterfactual validation.

Core episodes: M04, M09, M11, M14.

Core lessons: L01, L07, L11, L14.

This chapter should be explicit that passing one rung never automatically
promotes the next rung.

### Chapter 7: The Lower Bound Was An Approximation Boundary

Reader job: explain the OBC/lower-bound problem in a way a macro-finance
reader can follow: practical methods can be accepted and useful while failing
exact official-mask validation.

Core episodes: M08, M11, M15.

Core lessons: L06, L01, L04.

This chapter should replace "we failed to debug OBC" with a clearer
scientific account of accepted approximation, exactness, and nonclaims.

### Chapter 8: Appendix I-L And The Value Of Best Reconstruction

Reader job: explain how Appendix I-L moved from same-object replication
targets to best-available reconstructions with route blockers, candidate
evidence, discrepancies, and falsifiers.

Core episodes: M02, M09, M11.

Core lessons: L05, L07, L09, L10.

This chapter should embody the scientific-progress rule: exact replication is
strongest, but when it blocks, the reader still deserves the best defensible
reconstruction.

### Chapter 9: The Restricted Committee Report

Reader job: tell how D446-D447 became the current restricted committee-report
candidate: not final full-BGS replication, but a reader-facing package with
visible proof boundaries.

Core episodes: M03, M06, M08, M09, M11.

Core lessons: L05, L06, L07, L10.

This chapter should explain the final positive claims, accepted
approximations, true blockers, and nonclaims without hiding behind artifact
labels.

### Chapter 10: What The Future Audit-Replicate Tool Must Remember

Reader job: turn the BGS experience into design requirements for the future
one-command audit-replicate controller.

Core episodes: M03, M05, M10, M12, M17.

Core lessons: L01 through L15.

This chapter should be concrete: gates, run directories, object descriptors,
candidate trees, reconstruction lanes, close records, and human-readable
report requirements. It should not claim product readiness.

## Short Appendices

The V3 monograph may include short appendices only if they help a human
reader:

- Appendix A: Timeline of major BGS process phases, capped and narrative.
- Appendix B: Glossary of claim classes and evidence classes.
- Appendix C: Cross-reference table from episodes and lessons to chapters.

No raw file inventory, witness-plate dump, or giant governance appendix should
appear in the main PDF. The full inventory and matrix remain sidecars.

## Phase 7 Writing Order

Phase 7 should write chapters in this order:

1. Chapter 1 and Chapter 10 first, to lock the reader contract and tool-design
   endpoint.
2. Chapters 2 and 3, to explain the historical turn from governance to
   foundation.
3. Chapters 4 and 5, to explain candidate worlds and executable witnesses.
4. Chapters 6, 7, and 8, to explain validation layers, OBC, and Appendix I-L.
5. Chapter 9, to connect the technical lanes to the restricted committee
   verdict.
6. Short appendices only after the main chapters exist.

## Nonclaims

This outline does not claim:

- final monograph readiness;
- final prose completion;
- full historical absorption;
- exact BGS replication;
- BGS scientific truth;
- audit-replicate product readiness;
- universal paper-replication capability.
