# BGS Process-History Full-Corpus Phase 5 Lesson Matrix Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE4_COMPLETE_FOR_MACRO_EPISODE_DOSSIER_COVERAGE_READY_FOR_PHASE5
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Synthesize the accepted episode dossiers into a cross-episode lesson matrix
and a short synthesis that can guide the Phase 6 monograph outline and the
future audit-replicate controller design.

This phase does not write final monograph prose. It extracts recurring
lessons, names the failure mode each lesson prevents, and states how the
lesson should become an operational rule for future paper-audit work.

## Entry Conditions

- The Phase 0--1 inventory exists.
- The Phase 2 episode map exists.
- The Phase 3 canonical artifact selection exists.
- Phase 4 has accepted, merged, demoted, or dispositioned all 20 macro
  episodes.
- `episode_dossier_index.md` authorizes Phase 5 while preserving the nonclaim
  that final monograph prose is not yet authorized.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/cross_episode_lesson_matrix.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/cross_episode_lesson_synthesis.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase5_result.md
```

The matrix must include:

- a stable lesson ID;
- plain-language lesson title;
- supporting episodes;
- whether the lesson is recurring or unique;
- failure pattern prevented;
- positive rule for future work;
- controller implication;
- report-writing implication;
- nonclaim boundary.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which recurring lessons from the BGS process-history dossiers should control the future audit-replicate tool and the V3 process-history monograph? |
| Baseline | Phase 4 episode dossiers and dispositions, not raw artifact volume and not the V2 monograph. |
| Primary criterion | Every major recurring lesson cites at least two accepted or dispositioned macro episodes; any unique lesson is explicitly labeled unique and not treated as recurring. |
| Veto diagnostics | Lesson inferred only from index labels; single-episode lesson treated as recurring; matrix used as final monograph prose; support dispositions treated as standalone stories; nonclaims used as endpoints rather than scientific guardrails; controller rules detached from episode evidence. |
| Explanatory diagnostics | Number of lessons, supporting episode count per lesson, coverage of suggested Phase 4 themes, controller-rule coverage, report-writing implication coverage. |
| Not concluded | Final monograph readiness, final process-history prose, full corpus absorption, BGS scientific truth, product readiness, or universal audit-replicate capability. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use Phase 4 dossiers as the evidence base | Master program and Phase 4 result | Dossiers are the accepted historical evidence spine. | Lessons could inherit Phase 4 compression or miss raw-artifact nuance. | Matrix must cite supporting episodes and preserve nonclaims; raw artifacts are not used to introduce new claims in this phase. | reviewed default |
| Treat M07, M16, and M19 as support dispositions | Episode dossier index | These lanes were explicitly merged or demoted to prevent fake chapters. | They could be overused as independent lesson sources. | Matrix marks their support role and cites primary narrative lanes where possible. | reviewed default |
| Require at least two episodes for major lessons | Master program Phase 5 handoff | Prevents one-off observations from masquerading as general controller principles. | A genuinely important single-episode lesson could be hidden. | Single-episode lessons may appear only as explicitly unique or deferred notes. | reviewed default |
| Produce synthesis, not final prose | Master program Phase 5/6/7 order | Avoids another quick plausible story before outline/crosswalk. | The artifact may feel less like the requested book. | Phase 5 result must hand off to Phase 6 outline and block Phase 7 prose. | reviewed default |

## Skeptical Plan Audit

Verdict:

```text
PHASE5_PLAN_PASS_WITH_DOSSIER_ONLY_EVIDENCE_BOUNDARY
```

The main risk is to turn a set of episode slogans into a general theory of AI
postdoc behavior. The repair is to require each major lesson to cite at least
two episode dossiers and to preserve the exact nonclaim boundary attached to
the episodes.

The second risk is to write final monograph prose in miniature. The repair is
to keep the synthesis structured as a bridge between dossiers and the Phase 6
outline. Narrative chapters remain Phase 7 work.

The third risk is to let administrative lessons dominate scientific lessons.
The matrix therefore records both controller implications and report-writing
implications, and it must include the scientific reconstruction lessons:
foundation-first, source-led branches, same-object versus best reconstruction,
accepted approximation boundaries, and surface-specific posterior evidence.

## Required Checks And Reviews

- Confirm all 20 macro IDs appear in the Phase 4 dossier index.
- Confirm every matrix row cites at least two episodes unless marked unique.
- Confirm all suggested Phase 4 themes are represented or intentionally
  merged.
- Confirm Phase 5 artifacts do not claim final monograph readiness.
- Confirm Phase 5 artifacts do not claim BGS truth, exact replication, product
  readiness, or universal audit-replicate capability.
- Claude review is not requested for this phase because the earlier Phase 4
  route was blocked by private workspace disclosure policy. Use a local Codex
  fallback review and record the review route if material issues are found.

## Forbidden Claims And Actions

- Do not write final monograph chapters.
- Do not claim full historical absorption or inspection of every generated
  artifact.
- Do not treat merged support episodes as standalone chapters.
- Do not claim BGS scientific truth, exact replication, product readiness, or
  universal audit-replicate capability.
- Do not edit BGS source model, YAML, data, or final scientific report files.

## Handoff Conditions

Proceed to Phase 6 only after:

- `cross_episode_lesson_matrix.tsv` exists and passes the recurring-support
  check;
- `cross_episode_lesson_synthesis.md` explains the major lessons in
  reader-facing but non-final prose;
- `phase5_result.md` records checks, nonclaims, and the Phase 6 handoff;
- remaining unique or under-supported lessons are explicitly named.

## Stop Conditions

Valid stops:

- Phase 5 artifacts are complete and Phase 6 is the next safe frontier;
- a genuine PI decision is required;
- the declared execution budget is exhausted and the phase result records the
  exact unfinished matrix or synthesis rows.

Invalid stops:

- one lesson has been identified;
- the index already lists lesson slogans;
- a plausible monograph argument exists;
- a matrix file exists but support counts have not been checked;
- the next action is safe and obvious.
