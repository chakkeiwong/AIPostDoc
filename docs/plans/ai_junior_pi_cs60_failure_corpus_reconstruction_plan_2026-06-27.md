# CS60 Failure-Corpus Reconstruction Plan

Date: 2026-06-27
Status: active goal execution plan

## Objective

Run CS60 as a serious failure-corpus reconstruction block. The prior CS59 case-study rewrite is accepted
only as a readability repair and rejected as satisfying the full standard. Treat the current score as
roughly `10-20/100` against the real requirement.

The goal is to study the BGS lane, proposal-writing lane, and controller/goal-execution failures deeply
enough to support later proposal chapters that can convince a skeptical reviewer we understand the
repeated failures and have concrete product mechanisms to prevent recurrence.

Do not write final proposal prose in CS60.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we reconstruct the recurring failure mechanisms across the large BGS/proposal/controller corpus well enough to support rigorous, concrete, persuasive later proposal chapters? |
| baseline | CS59 two case-study chapters, scored at roughly `10-20/100` for the full standard; prior CS54/CS58 mechanism packets; scattered proof-slice records; raw file counts and keyword hits. |
| primary criterion | Produce a study package that maps major recurring failure families to: problem, attempted controls, recurrence mechanism, bad next action, AI Junior PI prevention, state object, gate, interface/action, restart behavior, first implementation test, benchmark fixture, and baseline challenge. |
| veto diagnostics | The package remains a two-page story; rows are generic slogans; source sampling is not stated; BGS/proposal/controller evidence is not all represented; prompt/skill/reset-memo/thin-wrapper baselines are not treated as serious challengers; product remedies do not change allowed actions; benchmarks cannot make AI Junior PI lose; closure occurs because files exist. |
| explanatory diagnostics | file counts, keyword hits, previous artifact existence, prior local/Claude reviews. |
| not concluded | final proposal readiness, product capability, benchmark win, funding readiness, BGS correctness, implementation readiness, external-review success, unsupervised autonomy, runtime/model-file authorization. |
| preserving artifacts | CS60 plan, inventory, failure-family atlas, prevention mechanism map, benchmark/regression suite, proposal translation map, adversarial depth review, Claude read-only review, close record. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| file census substitutes for understanding | File counts are allowed only to explain scale; each accepted family needs sampled source evidence and a plain recurrence mechanism. |
| another small prose repair masquerades as closure | CS60 explicitly forbids final proposal prose and closes only if the study package can support later chapter rewriting. |
| atlas rows become labels without mechanisms | Each row must answer the four questions plus build/test/baseline fields. Empty labels fail. |
| private artifact residue returns | CS60 may cite source paths in study artifacts, but the proposal translation map must specify public-language scenes and what to exclude. |
| remedies become slogans | Each prevention must name a changed action: blocked, narrowed, rerouted, continued, escalated, or packed for PI decision. |
| baselines are straw-manned | Direct-agent, strong-prompt, skill-file, reset-memo, and thin-wrapper baselines must be allowed to win or tie. |
| benchmark is decorative | Each benchmark fixture must include direct-agent expected failure, AI Junior PI pass condition, veto failure, and lose/tie condition. |
| premature completion repeats CS59 failure | After first package completion, run an adversarial weak-row pass, sample more evidence, repair the same artifacts, and run Claude read-only review before closure. |

Audit verdict:

```text
PASS_TO_EXECUTE_CS60_WITH_DEPTH_GATE
```

## Output Directory

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/
```

## Required Artifacts

| artifact | purpose |
| --- | --- |
| `cs60_failure_corpus_inventory.md` | counts, source classes, sampled evidence, coverage limits |
| `cs60_failure_family_atlas.md` | one major failure family per section with four-question analysis |
| `cs60_prevention_mechanism_map.md` | product object/gate/interface/restart/action translation |
| `cs60_benchmark_regression_suite.md` | fixture-level benchmark and baseline challenge design |
| `cs60_proposal_translation_map.md` | what future chapters must say, where, and what to exclude |
| `cs60_adversarial_depth_review.md` | weak-row pass, additional sampling, repairs, and depth verdict |
| `cs60_claude_review_prompt.md` and `cs60_claude_review_result.md` | read-only second opinion |
| `cs60_close_record.md` | exact close verdict, limits, and next frontier |

## Required Failure Families To Consider

At minimum, sample and classify:

- advisory caution not controlling action;
- phase close confused with goal close;
- branch collapse after restart;
- witness overpromotion, especially implementation/code-like evidence becoming author intent;
- diagnostic overreach and wrong diagnostic authority;
- no-run/model-file/runtime boundary leakage;
- file/artifact existence substituted for progress;
- review memo substituted for same-artifact repair;
- human readability failure after local review pass;
- build/prototype names substituted for implementation behavior;
- benchmark/proof-slice overclaim;
- short-clean regression deleting due-diligence substance;
- prior-art/tool comparison treated as decoration;
- baseline challenge weakened or ignored.

## Depth Gate

Do not mark complete merely because the required artifact list exists.

CS60 may close only if:

1. BGS, proposal-writing, and live controller/goal-execution evidence are all sampled;
2. each accepted failure family has concrete source support and a recurrence explanation;
3. each prevention changes action authority, not just wording;
4. each benchmark fixture can make AI Junior PI lose or tie;
5. an adversarial weak-row pass has repaired weak rows in the same artifacts;
6. Claude read-only review has been run or an exact infrastructure blocker is recorded;
7. the close record states remaining gaps and does not claim final proposal/product readiness.

## Stop Conditions

Stop only for:

```text
missing_source_evidence_that_changes_substantive_claim
human_scientific_or_product_direction
external_disclosure_boundary
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
plan_written
inventory_written
first_atlas_written
all_required_files_exist
claude_accepts_without_depth_gate
```

## Boundaries

Do not create `.mod`, YAML, runtime, new model-file, JSON, or JSONL artifacts in this execution.
Do not claim final proposal readiness, product capability, benchmark win, funding readiness,
BGS correctness, implementation readiness, external-review success, or unsupervised autonomy.
