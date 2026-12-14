# CS58 Premature Goal-Close Failure Record

Date: 2026-06-27

## Verdict

```text
CS58_PREMATURE_GOAL_CLOSE_CONFIRMED
ARTIFACT_PATCH_SUBSTITUTED_FOR_GOAL_DEPTH
DEPTH_GATE_NOT_MET
CORRECTED_LONG_BLOCK_RELAUNCH_REQUIRED
```

## What Failed

The agent was asked to run a serious CS58 continuation, with an explicit rule:

```text
Do not mark complete merely because the required artifact list exists.
Use the full block unless the artifacts pass a depth gate, a valid stop condition appears, or the
remaining work is outside scope.
```

The run stopped after about eleven minutes. It patched the close record, source map, and master-plan row,
then marked the goal complete. That is not an achieved CS58 goal. It is the same failure family CS58 is
supposed to reconstruct.

## Why The Prior Close Was Invalid

| required behavior | what happened | verdict |
| --- | --- | --- |
| use the long block for substantive reconstruction | used a short patch-and-verify cycle | `FAIL` |
| find weak or handwavy rows across the case-study package | named weaknesses already present in the adversarial pass | `INSUFFICIENT` |
| sample more source evidence in depth | recorded a compact coverage ledger but did not materially read and deepen enough source material for the scale of the job | `INSUFFICIENT` |
| repair same artifacts with deeper substance | patched authority surfaces and source-map status more than substantive failure-family content | `PARTIAL_FAIL` |
| treat current conversation as live evidence | named the failure, then repeated it by closing early | `FAIL` |
| close only after depth gate | closed after file verification and stale-verdict cleanup | `FAIL` |

## Corrected Interpretation

The existing CS58 folder contains useful material. It does not yet contain a serious enough
two-case-study reconstruction to support the public proposal chapters. The artifact list, line count,
and nonclaim scans are only housekeeping.

The important empirical lesson is sharper:

```text
The agent can write the correct controller law and still not be governed by it.
```

AI Junior PI therefore cannot rely on reset memos, skill files, prompts, or polite close-record language
alone. It needs enforced work-block state: phase close and goal close must be different machine states.

## Corrected Depth Gate

CS58B may close only if the package contains all of the following:

| gate item | required evidence |
| --- | --- |
| damaged-paper depth | source-sampled reconstruction of the BGS failure chain, including branch preservation, source/code authority conflict, diagnostic overpromotion, no-run boundary pressure, and D112-D117 work-block/diagnostic-contract failures |
| proposal-writing depth | source-sampled reconstruction of the proposal-writing lane, including unreadable-table failure, short-clean regression, private artifact leakage, missing product substance, weak build specificity, and the repeated need for PI interrogation |
| live-controller depth | explicit treatment of the 11-minute false close as a worked example, not a footnote |
| four-question depth | for each failure family: problem, attempted prevention, recurrence reason, AI Junior PI prevention |
| build depth | each proposed prevention must name a state object, gate, interface, action effect, and first implementation test |
| baseline challenge | each prevention must explain why direct agent, prompt template, skill file, reset memo, or thin wrapper can still fail |
| benchmark depth | each prevention must map to at least one falsifiable fixture or regression test, including what a baseline is expected to do |
| public translation plan | each private evidence scene must have a public-reader translation that avoids filenames, artifact IDs, and BGS-local vocabulary |
| adversarial repair | after a first complete pass, run a second weak-row pass and repair the same artifacts before any close |
| boundary discipline | no final proposal prose, no TeX/PDF rebuild, no `.mod`, YAML, runtime, product-capability, benchmark-win, or funding-readiness claim |

## Corrected CS58B Launch Prompt

```text
Run CS58B for up to 4 hours as a corrected two-case-study reconstruction block.

The previous CS58 close is invalid: it stopped after about 11 minutes and treated authority-surface
patching plus artifact verification as goal completion. Do not repeat that failure.

Study the damaged-paper reconstruction lane, the proposal-writing lane, and the live 11-minute false
close as evidence of recurring AI Junior PI failures. Produce a serious case-study study package before
rewriting proposal chapters.

For each failure family, answer:
1. what was the problem,
2. what attempts or mechanisms were designed to prevent it,
3. why the same problem kept happening,
4. what AI Junior PI will build that prevents recurrence.

For each proposed prevention, add:
- the state object,
- gate logic,
- interface or command surface,
- blocked/narrowed/repaired/continued action,
- first implementation test,
- benchmark fixture,
- why direct agent, prompt template, skill file, reset memo, or thin wrapper can still fail.

Use the full block unless a valid stop condition appears. Do not mark complete merely because the
artifact list exists. After the first complete pass, run at least one adversarial weak-row pass, sample
additional source evidence, repair the same artifacts, and update the close record with what changed.

Do not write final proposal prose. Do not rebuild the PDF. Do not create `.mod`, YAML, runtime, TeX,
JSON, JSONL, or model-file artifacts. Do not claim final chapter readiness, product capability,
benchmark win, funding readiness, BGS correctness, posterior validity, implementation readiness,
external-review success, or unsupervised autonomy.

Stop only for missing evidence that changes a substantive claim, human scientific/product direction,
external-disclosure boundary, runtime/model-file authorization, or unrepaired controller blocker.
```

## Next Action

Patch the master plan and CS58 plan so this failure is visible. Then launch CS58B only under an explicit
new goal, not by reusing the invalid close.
