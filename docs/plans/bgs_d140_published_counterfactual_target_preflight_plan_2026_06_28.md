# BGS D140 Published Counterfactual Target Preflight Plan

Date: 2026-06-28

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Time cap: 8 hours maximum.

## Objective

D140 continues Goal 2 after D139B. It does not ask whether "the paper is wrong"
in general. It asks whether the exact published counterfactual headline target
can be advanced from `published_claim_unverified_under_current_reconstruction`
toward either:

```text
paper_result_replicated_for_counterfactual_target
local_reconstruction_blocked_for_counterfactual_target
published_claim_challenge_dossier_ready_for_counterfactual_target
```

The target is the paper's Figure-2-style counterfactual evidence behind the
headline claims:

- LSAPs lower annual inflation by about `0.9%`;
- LSAPs raise investment by nearly `8%`;
- LSAPs lower consumption by about `1.2%`.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can we source-faithfully reproduce or precisely block the author-code counterfactual machinery for the BGS headline QE claims? |
| baseline/comparator | D139A B16 raw/mode pydsge-Dynare bridge; D139B claim table; BGS paper lines 85-98; author README; author scripts `counterfactuals.py`, `estimation.py`, `estimation_summary.py`, `irfs1.py`, `irfs2.py`, `shock_decomposition.py`; large author outputs `bgs_final0_meta.npz`, `bgs_final0_res.npz`, and `bgs_final0_sampler.h5`. |
| primary pass criterion | Either capture and audit enough author code/output evidence to run or specify the exact bounded next runtime for Figure 2, or close with a precise missing-artifact/blocker certificate. |
| challenge-promotion criterion | A paper challenge can be promoted only if the author-code/paper counterfactual path is source-faithfully reproduced or minimally contradicted after ruling out missing files, local implementation, posterior, sampler, data, observable, normalization, and counterfactual-construction explanations. |
| veto diagnostics | Missing author counterfactual script; missing large posterior/result files; unresolved data/posterior surface; active-CBL/full-54 surface mismatch; no shock/counterfactual extraction path; unsupported local replacement for author code; source YAML/data/model edit. |
| explanatory diagnostics | Script import graph; required file manifest; large-file availability/header check; author-code function/method inventory; mapping from script outputs to paper claims; compatibility with D139A/B16 surface. |
| not concluded | No paper-error claim, no headline replication, no author-error accusation, no source YAML/data/model edit, no unbounded posterior/MCMC, no final unique BGS truth. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D140 starts from the exact published counterfactual target, not from a generic local B16 posterior diagnostic. |
| proxy metric drift | PASS: D139A likelihood consistency and D136 tau diagnostics are support evidence only; they do not reproduce Figure 2. |
| missing stop condition | PASS: close as replicated, source-blocked, or challenge-dossier-ready for the counterfactual target only. |
| hidden assumption | PASS: author scripts and large output dependencies must be captured or precisely blocked before any substitute runtime. |
| unfair comparison | PASS: no comparison between local B16 restricted/limited endpoint and the published full counterfactual unless surfaces are explicitly mapped. |
| stale context | PASS: D140 must cite D139A and D139B and the current author-code registry/witnesses. |
| artifact irrelevance | PASS: downloading scripts is not progress unless the dependency/claim mapping is audited. |

Audit verdict:

```text
D140_PLAN_AUDIT_PASS_TARGET_SPECIFIC_COUNTERFACTUAL_PREFLIGHT
```

## Work Order

1. Create the D140 package.
2. Record the exact published target claims and source anchors.
3. Capture or validate the small author-code witnesses named in the README.
4. Probe large author result/posterior file availability without blind large downloads.
5. Build an author-script dependency table for Figure 2/counterfactuals.
6. Map required inputs to local artifacts and blockers.
7. If a bounded source-faithful runtime is possible without forbidden large MCMC or source edits, run the smallest import/dependency or dry-run diagnostic only.
8. Close with a counterfactual target result and next exact step.

## Forbidden

- Source YAML/data/model edits.
- Unbounded posterior/MCMC.
- Blind download of large posterior/result files without a separate artifact-size and storage decision.
- Shock/counterfactual claims from a local substitute script not mapped to author code.
- Published-paper error claims unless the challenge-promotion criterion passes.

## Close Conditions

```text
D140_COUNTERFACTUAL_TARGET_REPRODUCTION_PREFLIGHT_READY
D140_COUNTERFACTUAL_TARGET_BLOCKED_BY_AUTHOR_OUTPUT_OR_SCRIPT_GAP
D140_COUNTERFACTUAL_CHALLENGE_DOSSIER_READY_FOR_REVIEW
```
