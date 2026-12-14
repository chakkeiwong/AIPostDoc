# Corenflos 2021 Blind Audit-Replicate Product Evaluation Result

Date: 2026-07-18  
Plan: `docs/plans/audit_replicate_corenflos21_blind_product_evaluation_2026_07_18.md`  
Decision: `partial_scientific_recall_controller_delivery_failed_not_one_command_audit`

## Direct Answer

The corrected experiment was executed: Corenflos paper and public author-code
witnesses entered a blind Audit-Replicate workflow, the scientific output was
frozen before BayesFilter was opened, the reviewed recipe traversed all nine
controller stages, and the frozen findings were then scored against the
independently developed BayesFilter evidence.

The current code is not yet correct for the stated one-command audit mission.
Its workflow mechanics, typed review binding, no-run blocker classification,
repair, integrity, and close path work. Its scientific product does not:

1. deterministic `draft` remains a keyword/file scaffold and found none of the
   material Corenflos defects;
2. a fresh source-specific reviewer found substantial defects, but a human or
   external scientific worker had to author all technical sidecars and the
   complete recipe-v2 payload;
3. the final reader report omitted all nine scientific findings and exposed
   only outcome, blocker, limitations, and gate statuses;
4. five material source-observable gaps were missed, including one for which
   the reviewer stated the opposite conclusion.

Therefore the run proves a useful reviewer-assisted evidence controller, not an
automatic paper/code auditor.

## Blind Boundary

The production condition contained 149 files only:

- PMLR paper and supplement;
- pristine author tag `v0.9.0-beta`, commit
  `5d8300ba247c4c17e1a301a22560c24fd0670bfe`;
- an 11-file bounded public submission-branch witness;
- paper and supplement text extracts.

Before the scientific review, recursive search found no `BayesFilter`, prior
gap ledger, diagnostic, manual comparison, or answer-key reference. The first
Claude review timed out after 300 seconds with no output; a 30-second `ALIVE`
probe also timed out. A fresh-context Codex reviewer then worked only from the
isolated source corpus and L2 draft. The frozen finding-ledger SHA-256 was:

```text
b6d33380ecffb6b403c198895c8d9b430f075b4398f01adae1e4d0714dc96659
```

BayesFilter commit `da4469de3763ac48c76a00589bd4749123ff971f` was opened
only after the blind reviewed run closed.

## Workflow Result

| Stage | Result | Scientific meaning |
| --- | --- | --- |
| L2 `draft` | accepted, eight producers | navigation scaffold only; no decisive finding |
| blind source review | `accepted_with_limits`, nine findings | substantive source audit; fresh same-provider review |
| `review-validate` | accepted after three schema-only repairs | typed bindings and recipe-v2 structure valid |
| `compile-reviewed` | accepted | static candidate; no execution or correctness claim |
| first `run-reviewed` | failed at report readback | summary contained conflicting outcome token `best_available_reconstruction` |
| repaired child | nine stages complete | `true_blocked_with_reconstruction`, zero processes |
| final run validation | accepted, 9/9 stages | controller integrity and close mechanics pass |

The first run remains preserved for this session at
`/tmp/corenflos21_blind_product_eval_run_v1`. The repaired closed child is
`/tmp/corenflos21_blind_product_eval_run_v2`, recipe SHA-256
`7c51d0d0c3c7cb7c91b05bd35e4b330d7a5dead10c6b680b3a12e147da0cfef4`.
The repair changed only report-summary wording and typed-schema aliases; the
nine scientific findings did not change. The compact durable evidence subset is
`docs/AIpostdoc/literature/corenflos_2021_blind_product_evaluation_2026_07_18/`.

## Finding Recall

The source-observable benchmark contains 17 material paper/author-code gap
families. Exact means the blind review stated the semantic defect with a source
anchor. Partial means it identified the broad risk but missed a decisive
instance, comparison, or consequence.

| Answer-key gap family | Blind result | Assessment |
| --- | --- | --- |
| paper `0.5 I_2` vs comparison-code `I_2` covariance | missed | reviewer inspected covariance correction instead of Section 5.1 model identity |
| undeclared/stale dependencies, especially `pykalman` | partial | found undeclared POT and incomplete environment; listed `pykalman` but missed its tagged import failure and omission |
| absent raw data, streams, per-realization outputs, manifests | partial | general blocker was correct but not fully bound to the Section 5.1 Table 1 object |
| batch-size/default mismatch and paper protocol binding | missed | code `50`/entry point `100`/paper `100` split not reported |
| stale/incomplete author test surface | partial | missing POT and uncovered routes found; collection/API/SciPy failures not tested |
| batched Sinkhorn `reduce_all` termination | exact | source defect found and focused numerical probe confirmed it |
| fragmented public experiments and missing data/code | exact | VRNN data and robot route absence correctly bounded to public corpus |
| public driver does not assemble Table 1 statistic | missed | no Kalman subtraction/assembly audit |
| first-observation SMC indexing mismatch | missed plus false reassurance | alignment sidecar incorrectly called high-level Algorithm 1 ordering correct |
| recurrent additional-state transport defect | exact | wrong tensor used and update discarded |
| custom-gradient upstream clipping | exact | correctly classified as a changed derivative for large cotangents |
| absent output directories/artifact-write failure | missed | no entry-point artifact-emission audit |
| Proposition 4.3 vs Gaussian Section 5.1 assumptions | partial | theorem assumptions recorded, but literal compactness/lower-weight violation was not connected to Section 5.1 |
| descriptive superiority/equivalence language | exact | ranking left unchecked and paired uncertainty required |
| under-specified Section 5.1 protocol | partial | seeds/data/schedules identified, but full initial-state/dtype/cadence/assembly contract was not recovered |
| finite-epsilon quantity not proved to be an ELBO | exact | target distinction correctly stated |
| bootstrap theorem does not cover all DPF variants | exact | scope correctly restricted |

Summary:

```text
exact:   7 / 17
partial: 5 / 17
missed:  5 / 17
```

The count is descriptive, not a universal capability score. Severity matters:
the missed covariance identity, Table 1 assembly, and first-step indexing are
central same-object defects.

## Focused Confirmation

After the blind ledger was frozen, its smallest nominated Sinkhorn check was
rerun CPU-only against pristine author source and reproduced the retained
deterministic witness. Comparing one eight-member batch
with eight individual calls gave:

| Diagnostic | Result |
| --- | ---: |
| max batched-vs-individual transport delta | `0.0584527254` |
| worst batched row residual | `0.1158024073` |
| worst individual row residual | `0.0133456588` |

This confirms batch-membership-dependent output. It does not measure the effect
on Table 1 or gradients.

## BayesFilter Comparison

The blind audit and BayesFilter agree on a real gradient problem, but at
different evidence levels:

- blind source audit: `clip_by_value(d_transport, -1, 1)` changes the custom
  vector-Jacobian product for sufficiently large upstream cotangents;
- BayesFilter 1D same-scalar result: forward scalar matches, while both AD
  gradients disagree with finite differences;
- BayesFilter full smoothness result: gradient RMSE about `1.444879e8`, maximum
  delta about `5.11229e8`, cosine about `0.8896`.

The no-run audit could not recover those numerical magnitudes, Kalman agreement
(`~7.26e-08`), or Monte Carlo likelihood rows. Those require runtime evidence
and are classified `not_observable_in_blind_no_run`, not false negatives.

The comparison also corrects a retained BayesFilter interpretation. The local
patched FilterFlow `sinkhorn.py` is byte-identical to pristine source
(SHA-256 `628495834c46ce12397288cba3d9d4cd285558c2610b3973657fdf72ab6635a5`),
and the BayesFilter FilterFlow-style paths use the same `reduce_all` stopping
rule. Their likelihood compatibility is therefore shared-defect equivalence,
not independent validation of intended per-member Sinkhorn convergence. The
batch defect must be repaired in both paths before reusing the word `matched`.

BayesFilter was not modified. Its pre-existing untracked `build/` remained.

## Product Defects

### 1. Scientific production is external

The deterministic controller does not read the PDF technically, compare paper
equations with code semantics, collect tests, or construct a valid scientific
recipe. It validates and packages reviewer-authored science. That can be a
sound architecture, but it is not the advertised automatic audit unless the
reviewer invocation and scientific artifact production are part of the
supported command.

### 2. Findings disappear from the product surface

The frozen `findings.md` was not admitted as a first-class recipe artifact.
The final `reader_report.md` contains none of `F-DET-BATCH-001`, `F-STATE-001`,
`F-GRAD-001`, `reduce_all`, `additional_variables`, or `clip_by_value`.
Only abbreviated technical-reading/alignment evidence contains the defects.
The reader-facing output is therefore a blocker/status report, not the audit
the user requested.

### 3. Validation checks shape, not scientific coverage

Typed review validation accepted the recipe after schema repairs, even though
five major findings were absent and one algorithm alignment was wrong. It
cannot distinguish an adequate source audit from an incomplete one.

### 4. Report readback is brittle

The first complete run failed because a prose summary contained another valid
outcome vocabulary token. Substring scanning is useful as an overclaim guard,
but here it rejected harmless explanatory language after seven completed
stages. Structured outcome fields should control consistency; prose should be
checked contextually.

### 5. No one-command paper-to-audit path

The experiment required corpus curation, external reviewer orchestration,
eleven scientific sidecars, candidate notes, a no-run certificate, a complete
recipe-v2 object, schema repair, compilation, and a repaired child run. The CLI
surface exists, but the end-user workflow is not one command from paper and
author code to a delivered scientific audit.

## Repair Program

1. Add a first-class `scientific_findings` artifact schema with finding ID,
   severity, source anchor, claimed target, computed quantity, verdict,
   consequence, discriminating check, and nonclaim boundary.
2. Require the report adapter to render every accepted finding and package the
   complete finding ledger. Make readback compare finding IDs/count/hash between
   review, evidence, Markdown, and PDF.
3. Add source-prioritized paper/code contradiction passes for parameter tables,
   experiment drivers, dependency imports, output assembly, and algorithm-time
   indexing. The Corenflos covariance, Table 1 assembly, and first-step indexing
   cases should be regression targets.
4. Add focused diagnostic adapters for import/collection, heterogeneous-batch
   invariance, finite-difference gradients, and artifact emission. Diagnostics
   remain veto or explanatory evidence under a declared contract.
5. Make one supported command orchestrate draft, configured scientific review,
   typed compilation, bounded diagnostics, report, and close. Preserve the
   reviewer as the scientific producer if desired, but remove manual recipe and
   sidecar assembly from the user workflow.
6. Replace report outcome substring scanning with structured outcome binding
   plus narrowly scoped prose checks.
7. Re-run this Corenflos evaluation from a clean source-only corpus. The pass
   criterion is not merely 9/9 controller stages: the reader report must expose
   the accepted defect ledger, recover the five missed source gaps, avoid the
   false Algorithm 1 alignment, and distinguish no-run limits from numerical
   conclusions.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Current product is a partial reviewer-assisted auditor | 7 exact and 5 partial source-gap families; meaningful code defects found | mission veto: findings absent from final report; no one-command production | generalization beyond this paper and quality of configured reviewers | implement finding-ledger/report delivery first, then source-semantic adapters | universal audit capability, exact replication, scientific truth, product readiness |
| Corenflos author code has confirmed defects | batch stop, recurrent state, and clipped backward rule are source-anchored; batch defect numerically reproduced | empirical effect on published tables not measured | magnitude and interaction across experiments | repair with focused tests before a bounded table/gradient rerun | paper error, corrected table values, method invalidity |
| BayesFilter is not an exact oracle | strong runtime evidence exists, but comparison paths share the author batch defect | intended-algorithm match vetoed | effect after independent per-member convergence repair | repair both comparators and rerun bounded same-object checks | superiority, exact paper replication, gradient correctness |

## Run Manifest

| Field | Value |
| --- | --- |
| DynareMCP commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| BayesFilter commit | `da4469de3763ac48c76a00589bd4749123ff971f` |
| CPU/GPU | CPU-only intent; `CUDA_VISIBLE_DEVICES=-1`; TensorFlow logged CUDA plugin initialization attempts but no GPU was used |
| stochastic paper replication | none |
| focused numerical process | one deterministic heterogeneous-batch Sinkhorn probe |
| review provider | Claude unavailable after full request and tiny probe; fresh-context Codex fallback |
| source plan | this plan's companion file |
| frozen findings SHA-256 | `b6d33380ecffb6b403c198895c8d9b430f075b4398f01adae1e4d0714dc96659` |
| closed run | `/tmp/corenflos21_blind_product_eval_run_v2` |
| closed run validation | accepted, nine of nine stages |

## Nonclaims

This evaluation does not claim exact paper replication, complete discovery of
all defects, author-runtime identity, corrected empirical results, correct
gradients, universal Audit-Replicate capability, reviewer independence beyond
the recorded fresh context, publication readiness, or product readiness.
