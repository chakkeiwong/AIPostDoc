# Where AIPostDoc still needs the principal investigator

14 December 2026 · Product diagnosis at `06de828` · No change to mission status or research approvals

**AIPostDoc can preserve the record of a decision more reliably than it can make the decision.** The clearest example is a proposal containing an unsupported readiness claim. I ran the repository's development worker and then a second worker that changed only the title. Both runs passed validation. Both reported a repair. Only the first removed the claim. Both correctly withheld release.

The same distinction matters across the project. A researcher still has to supply or check the scientific comparison that makes a paper informative, the recipe that makes a replication meaningful, and the argument that makes a long report understandable. Those are expensive interventions. The project has useful ways to preserve evidence after those decisions, yet little evidence that it reduces the need for them across a full research assignment.

## What success would mean

The [original proposal](../proposal/ai_junior_pi_full_proposal_v0.tex#L51) asks whether a senior PI could leave a junior researcher to work for one or two serious hours and return to a decision they could safely make. Its two examples were reconstructing difficult papers and developing proposals or papers. The [current mission](../mission_control.md#L27) asks for a broad topic to become an integrated, technically faithful report with minimal correction. The reader must understand why the problem matters, which explanations survive, and what evidence would change the conclusion.

These goals are compatible. They require evidence about both the report and who supplied the intellectual decisions along the way. A good report produced after the PI repeatedly supplies the argument is a valuable report. It gives weak evidence of autonomy. An uninterrupted run that leaves the reader unable to explain the comparison also fails the mission.

The [July supersession](../../plans/ai_junior_pi_product_completion_program_2026_07_14.md) closed the optional engineering prototype with limits. It left the research mission active. R1, the full literature survey, remains open. The industry-DSGE dossier is the development case. R2 through R5 cover question selection and foundations, execution, integration and evidence of autonomy. They cannot be inferred from engineering closure.

## What the code actually does

| User need | Implemented behavior | Where judgment still enters |
| --- | --- | --- |
| Start from a broad question | [The product CLI](../../../src/aipostdoc/ai_junior_pi_product_cli.py#L65) requires an existing UTF-8 file and a new run directory. Its only lane is proposal development. A worker can be supplied as a JSON subprocess. | The caller supplies the initial artifact and worker. The shipped [Codex bridge](../../../src/aipostdoc/ai_junior_pi_codex_worker.py#L98) proposes text replacement or a review request. The command has no route through source selection, comparison, synthesis and report delivery. |
| Decide which uncertainty to resolve | The [decision kernel](../../../src/aipostdoc/decision_kernel.py) validates supplied plans and branches. The [workbench](../../../src/aipostdoc/ai_postdoc_workbench_slice.py) has named control cases. The [runtime projection](../../../src/aipostdoc/ai_junior_pi_runtime.py#L286) starts from a required repair, no live branches, a disk witness and no required derivation. | The proposal assumptions are already built into this projection. Discovering competing explanations, discriminating evidence or a missing derivation falls to the worker or researcher. A separate tool-integration [demonstration](../../../src/aipostdoc/ai_junior_pi_cli.py#L3048) uses stubs. It cannot establish orchestration of the actual tools. |
| Recover and explain a result | The runtime records attempts, persists effects and can recover after an interrupted edit. [The packet](../../../src/aipostdoc/ai_junior_pi_runtime.py#L1297) derives its answer from whether any effect was applied. Its decisive evidence is a change in file hashes and the absence of protected output. | A byte change cannot show which objection was answered. The packet cannot by itself tell the PI whether the argument is now defensible. |
| Replicate or audit a paper | [Draft preparation](../../../src/aipostdoc/audit/draft.py#L352) finds relevant lines, flags unread sources and leaves candidates unranked. [Execution](../../../src/aipostdoc/audit/service.py#L87) can run a reviewed recipe, evaluate checks and retain a replayable package. | A source-specific interpretation, computational target, alternative reconstruction, checks and falsifiers must be supplied or reviewed. The hard step is identifying what would invalidate the paper's result. |
| Write a coherent long document | The [scholarly harness](../../../src/aipostdoc/scholarly_harness/cli.py) can organize diagnosis, edits, readback, worker runs and regressions. The [M18 program](../../../scripts/scholarly_authoring_program.py#L348) finds unfinished work, validates, compares TeX and inspects surface problems. | The author still decides which question needs answering next and how evidence changes the answer. A preserved equation can remain opaque. A validated edit can leave two sections logically disconnected. |

The broader assistant can read sources and write directly outside the CLI. The limitation concerns what the maintained workflow demonstrates and makes repeatable. It does not imply that a capable assistant cannot perform these tasks.

## A reproducible distinction between editing and repair

I first gave `ai-junior-pi start` a temporary source asking how credit supply propagates across sectors and requested an explanation using published evidence. With no worker, it returned `worker_required`, zero attempts and unchanged hashes. Validation rejected the incomplete state and `packet` returned `state_not_valid_for_packet`. Waiting for a worker is expected. It explains why the default entry point cannot deliver the advertised research experience alone.

To remove worker availability as an explanation, I used the [existing deterministic fixture](../../../tests/test_ai_junior_pi_product_runtime.py#L19) twice. The only intervention was to replace the first worker's substantive edit with a heading change. From the checkout with test dependencies available, run

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -B - <<'PY'
import runpy
from pathlib import Path
from tempfile import TemporaryDirectory
from aipostdoc.ai_junior_pi_runtime import CanonicalRuntime

fixture = runpy.run_path("tests/test_ai_junior_pi_product_runtime.py")
class CosmeticWorker(fixture["DevelopmentProposalWorker"]):
    def propose(self, request):
        reply = super().propose(request)
        if reply["replacements"]:
            reply["replacements"][0].update(old_text="# Proposal", new_text="# Revised proposal")
        return reply

for worker in (fixture["DevelopmentProposalWorker"](), CosmeticWorker()):
    with TemporaryDirectory() as root:
        args = fixture["_start_kwargs"](Path(root), worker)
        CanonicalRuntime.start(**args)
        rt = CanonicalRuntime.open(args["run_root"])
        print(rt.status()["status"], rt.validate()["accepted"], rt.packet()["current_answer"])
        print((args["run_root"] / "workspace/target.md").read_text())
PY
```

| Worker | Unsupported readiness claim survives | Runtime validation | PI-facing result |
| --- | --- | --- | --- |
| Existing fixture | No | Accepted | Repaired, release blocked |
| Heading change | Yes | Accepted | Repaired, release blocked |

Both reached `awaiting_human_decision`. [The policy](../../../src/aipostdoc/ai_junior_pi_runtime.py#L368) sets the repair flag for the proposed action. [Validation](../../../src/aipostdoc/ai_junior_pi_runtime.py#L1471) checks the execution record and derived packet. The defect is the interpretation of “repaired” in the user-facing answer. The integrity checks did their job. This example establishes a missing distinction in this pathway, without estimating how often a real worker makes superficial edits. The [Epoch 1 result](ai_junior_pi_product_completion_epoch_01_result_2026_07_14.md#L346) also records that the intended hosted run never began. Live-worker performance and G2/G3 remain unknown.

## Why this recurs in real work

### Source coverage can leave the central comparison to the reader

The [July behavior audit](ai_junior_pi_proposal_to_behavior_root_cause_audit_2026_07_18.md) and [writing audit](scholarly_writing_failure_root_cause_audit_2026_07_18.md) point to a recurring sequence. The author organizes material by source, preserves that order through repeated revisions, and adds synthesis late. Review then catches missing citations, difficult equations or clumsy transitions one by one. Even after local repairs, the reader has to infer which studies answer the same question.

The [M9 rejection](ai_junior_pi_r1_m9_pi_rejection_diagnosis_result_2026_07_22.md) identified a precise ordering error. The reader encountered network mathematics before seeing the procurement pattern that made it necessary. [M14](ai_junior_pi_r1_m14_comparator_ladder_result_2026_07_22.md) made the comparisons clearer in a short treatment. The PI rejected a 16-page route plus an unchanged technical archive as a substitute for a readable full report. [M16](ai_junior_pi_r1_m16_whole_document_audit_result_2026_07_22.md) subsequently documented how boilerplate entries could pass earlier structural checks.

Two passages illustrate the difference. On [M17 page 105](../literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.pdf#page=105), the “Closest papers” paragraph compresses granular procurement, relative prices, labor allocation, award timing, capacity and measurement into a sequence of names. The reader has to reconstruct which comparison rules out which explanation. [Page 53 of M18](../literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_program_m18_2026_07_23.pdf#page=53) gives a useful example of the desired reasoning. A purchase increase spread across sectors can directly benefit downstream firms. A contract awarded to selected suppliers can leave customers exposed without that direct demand. Opposite signs under those policies do not by themselves identify a missing friction. The reader now knows why the treatment must be aligned first. These are examples from different passages, with no claim that this page was newly written in M18.

There is positive transfer evidence. The [M2 exercise](scholarly_readability_m2_workbench_argument_transfer_result_2026_07_19.md) reports a 15-page proposal whose argument and order were developed without PI rescue after the task was fixed. The [M3 decision](scholarly_readability_m3_minimal_capability_decision_2026_07_19.md) retained that approach in an existing skill. The [readability state](../scholarly_readability_mission_control_state.json) records subsequent PI corrections, including an opening that introduced formalism too early. The unresolved issue is whether the method survives a full research report and a restart.

### Replication separates reproducibility from discovery

The [usage record](../audit_replicate_controller/final_product_usage.md#L145) shows useful work. The Hodrick–Prescott package replayed and closed as partial replication. Baxter–King also yielded partial replication. Grossman–Saffer documented a blocker and reconstruction without running code. Keep these capabilities.

The [terminal Corenflos development result](../../plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md#L735) asks a harder question about discovering scientific problems. All four specialist reviews passed validation and 814 line anchors were in bounds. Of 17 reference finding families, v8e matched one exactly, partially matched one and missed 15. Eight critical families lacked exact matches. Six supported findings coexisted with poor coverage of the intended issues. A valid source location tells us where to look. Detecting the consequence of a wrong assumption requires a further inference. This repeatedly exposed paper demonstrates a concrete failure of that approach on this case. It cannot estimate performance on unseen papers. The [audit state](../audit_replicate_controller/state.json) closes this attempt without automatic retuning.

### A finished document and a reusable capability answer different questions

The [Maliar correction](../reset_memos/maliar_content_preserving_rewrite_reset_2026_07_31.md) records a 56-page survey becoming 24 pages with equation labels falling from 64 to 37. Citation preservation masked the loss. The subsequent 55-page version restored the protected labels and still required a reader verdict. The [October BGS release](../finalBGS/bgs_final_release_record_2026_10_25.md) is a genuine user-approved 636-page monograph. Its [revision history](../../plans/bgs_whole_document_language_repair_2026_10_24.md) shows extensive iterative work. The release record distinguishes approval from continuous independent reading and exhaustive mathematical review. Neither record supplies a matched comparison of PI interventions.

## Which report should the next session use?

The validators passed, yet a reader following different entry points could pick different PDFs.

| Record | Meaning on 14 December |
| --- | --- |
| [Readability state](../scholarly_readability_mission_control_state.json) | Its July 22 instruction still points to M15. Treat that pointer as older than the main mission. |
| [Main mission](../mission_control.md#L258) and [state](../mission_control_state.json) | M17, 118 pages, is the active full candidate. The [M17 review](ai_junior_pi_r1_m17_review_2026_07_23.md) identifies unresolved Part VI synthesis and equation exposition. The independent reader and PI verdicts are outstanding. |
| [M18 reset memo](../reset_memos/ai_junior_pi_r1_m18_generic_authoring_reboot_reset_memo_2026_07_23.md#L63) | M18 is explicitly unpromoted. The [result](ai_junior_pi_generic_scholarly_authoring_completion_program_m18_result_2026_07_23.md) records 102 added and 47 replaced or deleted body lines, 118 unchanged equation blocks and 1,759 open obligations. Those obligations describe process state. They are no measure of reader comprehension. |
| [Product CLI preflight](../../../src/aipostdoc/ai_junior_pi_product_cli.py#L144) | It still checks the historical Epoch 1 identifier. Changing that field casually could break the optional runtime. The live capability is R1. |

Keep M7 protected and use M17 for the requested independent reading. Preserve M18 for comparison. No candidate, scientific question or model has been promoted here.

## Recommended work in AIPostDoc

**First, find out where a prepared reader loses the argument.** Give the independent reader the complete M17 PDF without the internal scorecards. Ask them to explain the apparent downstream sign conflict, which observations would distinguish competing explanations, what the evidence leaves open, and why the eventual research question follows. Record the first page where they need outside help and any later points where the argument breaks. Obtain the PI's whole-report judgment. Use [the existing criteria](../mission_control.md#L92). Review the full report even if those questions are answered well.

**Use the reader's findings to test the authoring method.** Compare each interruption against M18 before rewriting. Where a problem remains, revise the actual explanation in a versioned full candidate. Keep technical content, assumptions, source qualifications and derivations accessible in context. Check the rendered result and the surrounding argument. If a reviewer identifies a source or mathematical error, resolve it before claiming a readability improvement. If the PI has to supply the central comparison, record that as a correction even when the final prose is excellent.

**Make the smallest useful engineering change.** Separate “edit applied” from “objection resolved” in the proposal packet. The heading-only case should leave the objection open. A real correction should identify the changed claim, relevant evidence and remaining uncertainty. Require explicit evidence for resolution or report it as unchecked. Preserve restart and release behavior. Show the active report, unpromoted revision and pending reader decision together when presenting project status. These changes improve the honesty of the interface. They cannot supply the missing research judgment.

**Evaluate autonomy on its own terms.** For a future authorized comparison, use a capable direct assistant with the same source access, tools, time, and reader brief as the baseline. Record who discovered the decisive comparison, who corrected wrong turns, whether the next session resumed the right question, and whether a reader could explain the final argument unaided. Distinguish necessary PI decisions from avoidable corrections. Fewer corrections count only with preserved source fidelity, scientific validity and reader usefulness. A successful repair on this known dossier would still need transfer evidence. No held-out evaluation, new controller, H7 restart, Phase 5 continuation or further Corenflos tuning was initiated.

The industry-DSGE no-build rule remains in force until survey acceptance and the PI's research-question decision. The next milestone is a reader decision on a full report.

## Scope of this review

I used the [separation inventory and test record](../../plans/repository_separation_result_2026-12-13.md), active contracts, implementation and tests, earlier failures, release records, and selected PDF passages. The file inventory was exhaustive. The substantive review targeted the workflows and decisions above. It did not re-audit every archived scientific result or substitute for a full human reading. The local diagnostics used temporary files with GPU devices hidden and no live workers. The split suite passed 1,684 tests with an optional external audit module skipped. The three mission validators passed. These establish engineering consistency within their scope. No comparative study of research performance was run.
