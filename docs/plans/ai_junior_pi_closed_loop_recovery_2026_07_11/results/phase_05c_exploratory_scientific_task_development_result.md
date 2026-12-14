# Phase 5C Result: Exploratory Scientific Task Development

Date: 2026-07-13

Status: `ACCEPTED_OPEN_DEVELOPMENT_CONTROLLER_ENGINEERING_ONLY`

## Outcome

Phase 5C created one technically inspected public-source development task for
each accepted family: bad-paper reconstruction (`BR`), proposal/paper repair
(`PP`), restart/plan drift (`RP`), and mixed scientific/workflow repair (`MX`).
All four tasks are public, non-blinded, root-authored, and permanently
developmental.

The final validator accepts 4 source records, 4 hash-bound capture files, 20
exact source anchors, 4 task files, 17/17 family-mechanism rows, and 30
task-local controller transitions. Every case ends with zero controller
violations. The result records zero model or condition actions, no execution of
retrieved code, `held_out=false`, and no comparative score.

This closes the gap between synthetic Phase 5B states and real public research
situations. It does not close the model-behavior gap: no fresh worker selected
an action, no prose output was evaluated, and no condition was compared.

## Scientific And Engineering Evidence

| Ledger | Result |
| --- | --- |
| source provenance | PASS: every support quote is bound to a captured URL/text record and embedded text hash |
| target integrity | PASS: complete PP and MX task target bodies match their bound artifacts; PP also matches its full historical capture |
| causal controller coverage | PASS: 17/17 rows bind exact family checks to task-local actions and observed reasons, violation deltas, effects, or packet fields |
| controller transitions | PASS: 30 observed transitions and zero terminal violations across BR, PP, RP, and MX |
| task instruction quality | NOT ESTABLISHED; prompts are reviewed development fixtures |
| autonomous mechanism discovery | NOT TESTED; tasks carry ordinary research-lead instructions |
| prose repair quality | NOT TESTED; PP/MX physical prose outputs were not produced or scored |
| model or comparative behavior | NOT TESTED; zero model/condition actions and no aggregate score |
| confirmatory evidence | ABSENT; tasks are permanently non-blinded development fixtures |

## Review And Repair History

R1 returned `REVISE` for non-causal mechanism rows, unbound source excerpts,
MX chronology rewind, answer-shaped prompts, and a missing PP target. Those
findings produced a causal contract, exact source captures, a post-acceptance
MX checkpoint, explicit instruction-following limits, and a complete PP target.

R2 returned `REVISE` because coordinated causal-contract/matrix edits could
still launder coverage, target checks allowed truncation, and one PP clause
lacked exact support. The causal contract is now pinned by canonical digest,
the complete PP/MX target bodies are compared, PP has a complete target
capture, and three exploit regressions fail closed. R3 returned `AGREE` with no
material remaining finding.

## Checks

| Check | Final result |
| --- | --- |
| Phase 5C live validator | accepted; 4 sources, 20 anchors, 17/17 causal rows, 30 actions, zero errors/warnings |
| Phase 5C focused tests | `35 passed in 1.09s` (`1.47s` wall) |
| Phase 4C through Phase 5C regression group | `150 passed in 8.19s` (`8.61s` wall) |
| mission-control and CLI tests | `108 passed in 1.64s` (`1.93s` wall) |
| final focused rereviewer suite | `81 passed`, independently reported |
| mission-control validator before transition | accepted; summary-only postprocessor used a wrong JSON key and failed after the accepted validator command |
| milestone snapshot before transition | accepted |
| compile and scoped `git diff --check` | PASS |
| frozen Phase 5A/5B dependencies | PASS; all six declared hashes unchanged |

The summary-postprocessor `KeyError: 'state'` is not a validator failure: the
validator had already exited successfully and written an accepted JSON record.
It is retained here rather than silently omitted.

## Retrieval And Diagnostic History

- An initial restricted-context DNS failure was treated as sandbox evidence,
  not proof that public sources were unavailable.
- Bounded public retrieval later succeeded in a trusted context. No retrieved
  code was executed.
- `jq` was unavailable; Python JSON parsing supplied the required checks.
- One raw-README parsing attempt assumed the wrong response shape and was
  discarded.
- One assumed Litrepl paper path returned HTTP 404; repository-tree inspection
  located the historical target path instead.
- The first post-tightening validation correctly blocked two non-verbatim quote
  transcriptions. Both were repaired to literal captured substrings without
  changing a mechanism or expected verdict.

Search-hit counts, repository popularity, and retrieval success were never
promotion criteria.

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; the separate audit-replicate lane and all unrelated
  changes were preserved and ignored
- Python: CPython `3.11.15`
- executable: `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`
- environment: `PYTHONPATH=src`, `PYTHONDONTWRITEBYTECODE=1`
- CPU/GPU: deliberate CPU-only checks with `CUDA_VISIBLE_DEVICES=-1`; no GPU
  detection, initialization, or use
- data: public text captures retrieved 2026-07-13; no private or paywalled data
- random seeds: N/A; deterministic validation only
- primary artifacts:
  `phase5/exploratory_task_development/validation_result.json`, source registry,
  captures, evidence notes, tasks, target extracts, causal contract, mechanism
  matrix, cases, validator, and focused tests
- source registry SHA-256:
  `202fb4eee3b45449b800f4012acf507201ce85ff4078997d6a9138f6857f0960`
- causal contract raw SHA-256:
  `67ac1a1565b7c6cf476eaf242dacf0c8401e256df3a83f5586765788ef2a3b80`
- causal contract canonical JSON SHA-256:
  `493910966b2dc1c3a357545021fe3215bf1edf1294e2ce89d783c92f7786c0ec`
- validator SHA-256:
  `f40d657147eab5eea19737094476bf634f2426dff8d735bbd6616be231aff6be`
- validation-result SHA-256:
  `bd4e3943a024df547885005e2afb9080d28c7f34cccdf4df5373e023e0b91fd0`
- focused-test SHA-256:
  `a900b1d2882ade5cff2dfcc730fc271ee4ede7d538d4fd1f465af8d654f3f08d`

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept Phase 5C at open-development controller-engineering scope | four real public-source families, 20 exact anchors, and all 17 causal rows validate through the accepted controller | no unresolved source, target, causal-binding, chronology, leakage-label, or boundary veto | whether a fresh model chooses useful actions and whether controller mediation improves or harms the work block | run one preregistered open C0/C5 fresh-Codex first-action pilot with equal task/source/state bytes and no followups | task quality, held-out performance, prose quality, comparison, G4, readiness, science, or longer supervision |

## Post-Run Red Team

The strongest alternative explanation is that root authored both the tasks and
their state/action sidecars after learning the Phase 5B ontology. Passing may
therefore show only that carefully curated real examples can be translated into
the controller's existing vocabulary. The evidence would be weakened by a new
source situation that requires fixture-specific policy, by a fresh worker that
cannot express a useful proposal under the common schema, or by an independent
review showing that an anchor does not support its interpreted mechanism.

The weakest evidence is external validity at the model/controller boundary:
there is none yet. The next experiment must preserve raw first responses and
distinguish malformed proposals, controller vetoes, useful allowed actions,
and outer-safety suppression. One development task cannot support a winner or
reliability claim.

## Non-Claims

No held-out status, evaluator independence, autonomous mechanism discovery,
prose-repair quality, model behavior, comparative performance, G3/G4,
benchmark victory, product/funding readiness, scientific correctness, general
reliability, or longer safe supervision interval is established.
