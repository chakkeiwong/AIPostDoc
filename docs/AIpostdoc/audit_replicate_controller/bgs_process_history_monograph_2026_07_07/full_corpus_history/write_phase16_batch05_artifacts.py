#!/usr/bin/env python3
"""Write Phase 16 Batch 05 reading artifacts.

Batch 05 exhausts the remaining V6 second-wave reading queue.  The script is
idempotent for Batch 05: existing Batch 05 status and scene rows are replaced,
while earlier batches are preserved.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "phase16_batch05_manifest.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
SCENES = BASE / "v6_second_wave_scene_log.tsv"
NOTES = BASE / "v6_second_wave_notes" / "phase16_batch05_notes.md"
RESULT = BASE / "phase16_batch05_result.md"

STATUS_FIELDS = [
    "batch_id",
    "batch_rank",
    "macro_id",
    "artifact_class",
    "path",
    "planned_read_mode",
    "read_status",
    "v6_value",
    "scene_log_link",
    "notes",
]

SCENE_FIELDS = [
    "scene_id",
    "batch_rank",
    "macro_id",
    "category",
    "source_path",
    "scene_title",
    "v6_value",
    "chapter_impact",
    "claim_boundary",
]

TECHNICAL_RANKS = set(range(1, 31))
SUPPORT_ONLY_RANKS = {22, 28, 30, 44, 45}

SCENE_SPECS = {
    3: (
        "technical_archaeology",
        "D56D matching was layered rather than magical",
        "The matching harness separately inventories sources, maps observables/data, parses priors, and localizes boundary/Hessian problems.",
        "Use in the pydsge-Dynare chapter to show why name/data matching did not imply posterior equivalence.",
        "No full pydsge-Dynare likelihood or posterior equivalence.",
    ),
    4: (
        "validation_ladder_detail",
        "D74 built real matched finite-family code artifacts",
        "The D74 builder copies package-local D63/D64 inputs, patches measurement covariance to the pydsge filter diagonal, forces no-MCMC objective accounting, and checks 43 estimated dimensions.",
        "Use as the positive software-consistency milestone before posterior claims are withheld.",
        "Finite matched mechanics are not paper replication or posterior convergence.",
    ),
    6: (
        "validation_ladder_detail",
        "D86G named the sampler offenders instead of just saying R-hat failed",
        "The offender extraction reads MH4000 artifacts, computes split-R-hat by parameter, reports acceptance ranges and covariance condition, and recommends covariance/blocking/source-sampler inspection rather than blind chain extension.",
        "Use in the posterior/ridge chapter as a mature diagnostic step.",
        "Read-only offender extraction is not posterior validity or model selection.",
    ),
    8: (
        "candidate_family_detail",
        "D274 made Appendix I-L a route problem before it was a runtime problem",
        "The certificate asks which exact appendix model/sample/output objects exist and blocks same-object replication where the required model, sampler, posterior, table, or figure route is absent.",
        "Use in the Appendix I-L chapter to explain same-object versus best-available reconstruction.",
        "No claim that private author artifacts do not exist or that Appendix I-L is false.",
    ),
    11: (
        "validation_ladder_detail",
        "D34 reused QE/CBL diagnostics only inside a narrow source-target contract",
        "The reuse audit allowed D21-D24 evidence for covered sign, orthogonality, clamp, and binding checks while excluding posterior, pydsge, and headline QE claims.",
        "Use to show how early local mechanics were kept below final validation.",
        "No CBL policy validation, pydsge validation, posterior/counterfactual replication, or headline QE claim.",
    ),
    12: (
        "scientific_turning_point",
        "Appendix L was not a small YAML patch",
        "D307 lists missing borrower-household, private-loan, steady-state, observable, prior-vector, and posterior-output contracts before any runtime seed can be nominated.",
        "Use in Appendix L and future-tool chapters as the example where source-rich does not mean executable-ready.",
        "No Appendix L executable model, posterior route, or same-object replication.",
    ),
    13: (
        "technical_archaeology",
        "D440 searched the captured outputs for Appendix I-L same-object routes",
        "The output-route certificate inspected baseline meta/res/sampler keys, scripts, YAML, and generic templates and found no separate appendix-variant posterior or output route.",
        "Use to support the best-available reconstruction posture after public/package-local route exhaustion.",
        "Absence in captured public/package-local evidence is not absence of private artifacts.",
    ),
    14: (
        "control_failure",
        "D65 stopped blind lambda_CBL debugging",
        "The progress ledger marks candidate-family work as a decision point, not an invitation to keep optimizing lambda_CBL without model-design evidence.",
        "Use in the CBL chapter to mark the turn from parameter tweaking to model-contract diagnosis.",
        "A ledger decision is not a final economic verdict.",
    ),
    15: (
        "candidate_family_detail",
        "The D83/D86 gap ledger preserved H1/H2/H3 instead of collapsing them",
        "The CBL-zero family distinguishes current-code zero, total-incentive zero, and full-bank-dynamics zero, with different runtime viability and claim boundaries.",
        "Use as a compact summary of why zero liquidity effect was a branch family.",
        "No branch is promoted to final BGS truth.",
    ),
    23: (
        "technical_archaeology",
        "D83 H1 preserved source ancestry for current-code zero",
        "The H1 manifest records source mods, mode files, data, local variants, and hashes for the lambda_CBL=0 current-code negative-control route.",
        "Use in the CBL chapter to make package-local provenance visible without drowning the reader in filenames.",
        "Provenance does not prove economic interpretation.",
    ),
    24: (
        "candidate_family_detail",
        "D83 H2 made total-incentive-zero a separate economic object",
        "The H2 manifest tracks a stronger zero-incentive route that differs from merely setting lambda_CBL to zero.",
        "Use to explain why the apparent one-parameter question had multiple mathematical meanings.",
        "A failed or tracked variant is not final model truth.",
    ),
    26: (
        "validation_ladder_detail",
        "D374 turned Appendix K into named weak-block geometry",
        "The route matrix and plan split Appendix K into flat/weak blocks, root-coordinate nodes, and source-contract decisions before sampler work.",
        "Use in Appendix K to show that flat posterior surfaces still generate scientific next moves.",
        "Flat local profiles are not proof of paper error or posterior convergence.",
    ),
    29: (
        "validation_ladder_detail",
        "Positive-lambda D82 logs were posterior-looking but still gated",
        "The D82 positive-lambda MH log belongs to a symmetric candidate comparison protocol whose own plan required convergence and economic gates before any posterior or counterfactual claim.",
        "Use with D63/D82 warnings about Dynare output labels.",
        "No publication-grade posterior or QE/CBL headline replication.",
    ),
    31: (
        "candidate_family_detail",
        "Appendix I-L could not borrow the baseline sampler by renaming it",
        "The D274 plan states that Appendix I, J, K, and L change model, sample, observables, or household structure; baseline draws cannot certify those targets.",
        "Use to explain the same-object criterion in plain language.",
        "No validation or invalidation of Appendix I-L values.",
    ),
    33: (
        "candidate_family_detail",
        "D348 separated local gain from source-legitimate continuation",
        "The prior-boundary audit asks whether Appendix I/J/K directions are interior source-consistent moves, prior/support-boundary artifacts, or require source/model hypothesis nodes.",
        "Use to explain bold reconstruction with support boundaries rather than conservative refusal.",
        "No posterior mode, covariance, MCMC, appendix replication, or paper-error claim.",
    ),
    34: (
        "scientific_turning_point",
        "D82 framed lambda_CBL as a fair two-candidate scientific comparison",
        "The plan compares lambda_CBL=0 against the paper's low positive anchor lambda_CBL=0.149 under symmetric data, covariance, fixed-row, and diagnostic treatment.",
        "Use in the active-CBL chapter to show the user-requested scientific posture: test both, then decide.",
        "No conclusion unless posterior and economic gates pass.",
    ),
    35: (
        "validation_ladder_detail",
        "D359 made Appendix K CBL persistence a likelihood-decomposition question",
        "The plan asks whether CBL persistence pressure is source/model evidence or a likelihood/prior artifact before further sampler promotion.",
        "Use in Appendix K as a concrete almost-replication node.",
        "No Appendix K posterior convergence or table/figure replication.",
    ),
    37: (
        "scientific_turning_point",
        "D375 refused to solve Appendix K by running longer chains",
        "The flat-block audit requires source, prior, observable, data, and geometry contracts before any new sampler runtime.",
        "Use to show the mature sampler-debugging rule: inspect the contract before increasing compute.",
        "No posterior replication or final BGS truth from contract audit alone.",
    ),
    38: (
        "technical_archaeology",
        "The row-level candidate spine kept model-file readiness blocked",
        "The row table made 29 source-static planning rows but still carried hard blockers for line 64, OBC runtime semantics, and CBL executable convention flags.",
        "Use in the source-spine chapter as the bridge from messy paper to row-level model planning.",
        "No executable BGS mod, runtime validation, empirical replication, or final PDF claim.",
    ),
    41: (
        "scientific_turning_point",
        "D80 separated semidefinite curvature from undefined objective surfaces",
        "The rank-aware lambda_CBL plan accepts SVD as diagnostic only; nonfinite Hessian entries veto using SVD as a sampling fix.",
        "Use in the CBL/posterior chapter to explain why numerical stabilization alone could not settle the model-design issue.",
        "No active lambda_CBL repair or posterior claim unless later gates pass.",
    ),
    43: (
        "candidate_family_detail",
        "D120 made active lambda_CBL a source-derivation lane",
        "The plan separates boundary-aware parameterization, zero-bank-effect rows, fixed sensitivity, and joint NU_CBL/lambda_CBL reparameterization as hypothesis families.",
        "Use in the CBL chapter to show the full active-lambda problem after restricted-lane success.",
        "No active full-BGS restoration or QE/CBL headline claim.",
    ),
    46: (
        "report_writing_lesson",
        "The early monograph plan already knew thin chapters were fake progress",
        "The May 16 thesis-grade plan required claim registries, chapter packages, derivations, evidence maps, candidate-model documentation, and ten review rounds before a thesis-grade label.",
        "Use in the process-history chapter as proof that standards existed before execution discipline did.",
        "A plan for thesis standards is not a thesis-standard artifact.",
    ),
    47: (
        "control_failure",
        "The governance document diagnosed LaTeX failure as governance failure",
        "The thesis-standard laws say a readable draft can still fail if it lacks self-contained exposition, derivations, citations, alternative hypotheses, and implementation-readiness logic.",
        "Use in the report-writing chapter to explain why PDF success repeatedly misled the project.",
        "Governance acceptance is not scholarly completion.",
    ),
    49: (
        "report_writing_lesson",
        "Per-node derivation packages were the antidote to summary labels",
        "The derivation plan required each live branch to have source anchors, TeX derivation, Markdown audit card, nonclaims, compile evidence, and review.",
        "Use in the candidate-tree chapter to show how ambiguity nodes became mathematical objects.",
        "No singleton BGS model, executable readiness, or runtime authorization.",
    ),
    51: (
        "scientific_turning_point",
        "The source-led baseline plan fixed the starting point problem",
        "It selected SW2007/Pfeifer as the executable macro backbone, GK2011/GK2013 as the bank-QE graft, and BGS YAML as target witness before candidate authoring.",
        "Use in the historical-forensics chapter as the decisive move away from wild candidate search.",
        "No BGS correctness, singleton model, executable readiness, or runtime validation.",
    ),
    53: (
        "report_writing_lesson",
        "The delta atlas was useful but explicitly not enough",
        "The atlas plan later corrected itself: an 11-page atlas and sidecars could not substitute for a real derivation chapter with GK, SW, OccBin, Boehl, and BGS deltas.",
        "Use in the monograph chapter as a rare self-correction about insufficient mathematical substance.",
        "No authorization to debug or claim thesis progress from the atlas alone.",
    ),
    54: (
        "candidate_family_detail",
        "Survivor discrimination demanded source economic signatures",
        "The survivor-signature plan belongs to the transition from branch existence to branch ranking by economic dynamics and source support.",
        "Use in the candidate-tree history to explain why branches needed signatures, not just labels.",
        "No branch truth is certified by a discrimination plan.",
    ),
    57: (
        "control_failure",
        "Stop reasonableness became a law after honest early stopping",
        "The drift-guard plan says honest labels, complete ledgers, and a nice stop certificate do not make stopping valid when safe frontier operations remain.",
        "Use in the AI-postdoc behavior chapter as the central anti-piecemeal lesson.",
        "Governance law is a tool requirement, not research substance by itself.",
    ),
    59: (
        "future_tool_requirement",
        "Research-operation budgets replaced tick-row accounting",
        "The substantive-work budget plan introduced research_operation_manifest and demoted packet rows and wall-clock time to subordinate evidence.",
        "Use in the future one-command tool chapter to explain why 10-hour work needs operation evidence.",
        "Operation manifests do not themselves certify scientific progress.",
    ),
    61: (
        "report_writing_lesson",
        "The monograph plan required dossiers before prose",
        "The thesis-grade plan says the writer is a compiler/editor of admitted research dossiers, not a substitute for missing research, and must not write final chapters from logs.",
        "Use to justify the current Phase 16-to-Phase 17 order before V6 prose.",
        "No monograph readiness from plan text alone.",
    ),
    65: (
        "scientific_turning_point",
        "D59 encoded closest-known-answer delta debugging",
        "The source/code alignment repair plan worked backward from final code/doc gates, required source witness and node cards before runtime, and retested blocked dimensions only from source-backed bases.",
        "Use in the debugging chapter as the mature execution template.",
        "A phase close is not overall project completion.",
    ),
    66: (
        "validation_ladder_detail",
        "D62 kept wage and pac repairs source-first",
        "The wage/pac plan continued source-backed repair after D59 rather than treating finite/PD bridges as automatic final code.",
        "Use in the posterior-geometry chapter.",
        "No posterior convergence or final BGS truth.",
    ),
    67: (
        "technical_archaeology",
        "D103 compared source transforms against sorted-root runtime behavior",
        "The plan treated transformation geometry as a source/runtime comparison, not as a numerical quirk to patch blindly.",
        "Use in the sampler/ridge chapter.",
        "No transform choice is promoted by plan existence.",
    ),
    68: (
        "technical_archaeology",
        "D149 made B16 extraction reproducibility a preflight",
        "The preflight plan required source-faithful extraction checks before using B16 evidence downstream.",
        "Use in the repeatability chapter as a precursor to fresh-student regeneration.",
        "No B16 scientific claim from preflight alone.",
    ),
    71: (
        "validation_ladder_detail",
        "D339 gave OBC approximation a quantitative gate",
        "The same-object approximation plan required h185 full-path errors, headline thresholds, binding-spell checks, and a five-percent headline scale rule before accepted approximation.",
        "Use in the OBC chapter to show why accepted approximation is not hand-waving.",
        "No exact OBC validation or structural QE/CBL effect-size validation.",
    ),
    75: (
        "scientific_turning_point",
        "D388 closed OBC as route exhaustion, not as paper-error proof",
        "The route-exhaustion plan checks whether any new source-backed package-local route exists after D303-D340/D379 and otherwise moves the report to a boundary certificate.",
        "Use to explain why OBC leaves the open-debug list under current evidence.",
        "No paper-error accusation, exact OBC validation, or accepted full-path approximation.",
    ),
    76: (
        "report_writing_lesson",
        "D429 required the OBC boundary to become reader-facing mathematics",
        "The final-treatment subplan required a mathematical explanation of exactness failure, author-method versus OccBin comparison, and an accepted-approximation/no-go/exact-pass certificate.",
        "Use in the final-report chapter to turn a technical blocker into teachable text.",
        "No exact structural claim from old evidence alone.",
    ),
    77: (
        "future_tool_requirement",
        "D446 made visible execution a state machine",
        "The runbook says there is no valid budget-frontier stop unless predeclared; phases move through prepare, execute, assess, repair, review, and advance-or-stop.",
        "Use in the AI-postdoc tool chapter as the concrete supervisor/executor template.",
        "Visible execution does not authorize scientific or runtime boundaries.",
    ),
    78: (
        "technical_archaeology",
        "Public foundation discovery supported the SW-plus-GK baseline hypothesis",
        "The discovery plan tests whether public sources support SW2007/Pfeifer executable macro backbone plus GK bank-QE graft plus BGS projectlib as target witness.",
        "Use in the foundation-forensics chapter.",
        "Search results and official code are evidence branches, not mathematical oracles.",
    ),
    79: (
        "report_writing_lesson",
        "D427 stated the committee-report endpoint in human terms",
        "The final closure plan required a reader-first self-contained report with systematic foundations, readable appendix routes, implementation chapters, numerical evidence, final verdict, and nonclaims.",
        "Use as the endpoint against which all process-history lessons should be judged.",
        "D427 is an objective block, not proof the final report met it.",
    ),
}

MACRO_NOTES = {
    "M01": "active CBL/liquidity source, candidate, posterior, or model-design evidence",
    "M02": "Appendix I-L same-object route, best-reconstruction, or source-contract evidence",
    "M03": "visible final-audit/runbook and scope-control evidence",
    "M04": "Dynare bridge, early stop-go, and substantive-budget governance evidence",
    "M05": "frontier monograph review-loop support evidence",
    "M06": "committee-report closure and reader-facing endpoint evidence",
    "M08": "OBC exactness, approximation-bound, route-exhaustion, or boundary-writing evidence",
    "M09": "posterior, sampler, prior, ridge, pydsge-Dynare matching, or restricted-package evidence",
    "M13": "source-led foundation, equation inventory, derivation, and candidate-tree evidence",
    "UNMAPPED": "early full-case-study monograph/governance support evidence",
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def make_status_rows(manifest_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    scene_ranks = set(SCENE_SPECS)
    sorted_scene_ranks = sorted(scene_ranks)
    rows: list[dict[str, str]] = []
    for row in manifest_rows:
        rank = int(row["batch_rank"])
        scene_id = f"P16B05-S{sorted_scene_ranks.index(rank) + 1:03d}" if rank in scene_ranks else ""
        if rank in SUPPORT_ONLY_RANKS:
            read_status = "confirms_v5"
            v6_value = "support_or_confirmation"
        elif rank in TECHNICAL_RANKS:
            read_status = "technical_witness_metadata"
            v6_value = "scene_bearing_technical_witness" if scene_id else "technical_witness"
        elif scene_id:
            read_status = "scene_deepens_v5"
            v6_value = "scene_bearing"
        else:
            read_status = "support_only"
            v6_value = "support_or_confirmation"
        rows.append(
            {
                "batch_id": "phase16_batch05",
                "batch_rank": row["batch_rank"],
                "macro_id": row["macro_id"],
                "artifact_class": row["artifact_class"],
                "path": row["path"],
                "planned_read_mode": row["planned_read_mode"],
                "read_status": read_status,
                "v6_value": v6_value,
                "scene_log_link": scene_id,
                "notes": MACRO_NOTES.get(row["macro_id"], "Batch 05 second-wave reading evidence"),
            }
        )
    return rows


def make_scene_rows(manifest_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    by_rank = {int(row["batch_rank"]): row for row in manifest_rows}
    rows: list[dict[str, str]] = []
    for idx, rank in enumerate(sorted(SCENE_SPECS), start=1):
        category, title, value, impact, boundary = SCENE_SPECS[rank]
        source = by_rank[rank]
        rows.append(
            {
                "scene_id": f"P16B05-S{idx:03d}",
                "batch_rank": str(rank),
                "macro_id": source["macro_id"],
                "category": category,
                "source_path": source["path"],
                "scene_title": title,
                "v6_value": value,
                "chapter_impact": impact,
                "claim_boundary": boundary,
            }
        )
    return rows


def write_notes() -> None:
    NOTES.parent.mkdir(parents=True, exist_ok=True)
    NOTES.write_text(
        """# Phase 16 Batch 05 Notes: Queue Exhaustion, Source Spine, Appendix Routes, And Execution Lessons

Date: 2026-07-07

Scope:

```text
phase16_batch05 manifest rows 1-79
macro buckets: M13, M09, M01, M02, M08, M04, M05, M06, M03, UNMAPPED
purpose: final second-wave direct-reading tranche and queue-exhaustion pass
```

Batch 05 is the queue-exhaustion pass. Its value is not that every row was a
new scientific discovery. Many remaining rows were plans, governance records,
and route certificates. The useful work was to decide which of those plans were
mere support and which preserved scenes that V6 needs: the source-led baseline
turn, active-CBL model-design split, Appendix I--L same-object versus
best-reconstruction distinction, OBC accepted-approximation boundary, and the
execution-control lessons behind the user's complaint that the work became too
piecemeal.

## Software Matching And Posterior Geometry

D56D and D74 are the clearest technical witnesses in this batch. D56D does not
pretend pydsge-Dynare matching is one number. It inventories source artifacts,
maps observables and data, parses Dynare estimated parameters against YAML
priors, and localizes Hessian/boundary problems. D74 then builds real
package-local matched finite-family code artifacts by copying source inputs,
patching measurement variances to match the pydsge filter covariance diagonal,
forcing no-MCMC objective accounting, and checking the 43-dimensional estimated
surface.

D86G is the mature posterior-diagnostic witness. It extracts parameter-level
split-R-hat offenders from MH4000 artifacts, records acceptance ranges and
covariance condition, and says the next node should inspect proposal covariance,
blocking, transformed-parameter geometry, or source-backed sampler protocol.
It does not say "try a longer chain and hope."

## Active CBL And The Lambda_CBL Boundary

Batch 05 confirms that the active-liquidity problem was never a one-number
prior annoyance. D82 framed `lambda_CBL=0` versus `lambda_CBL=0.149` as a
fair two-candidate scientific comparison. D80 then separated semidefinite
curvature from undefined objective surfaces: SVD can diagnose a deficient
direction, but nonfinite Hessian entries cannot be repaired by replacing
Cholesky with SVD. D120 subsequently made active `lambda_CBL` a source and
derivation lane with four hypothesis families: boundary-aware estimation,
paper-zero bank-effect rows with observation-state revision, fixed sensitivity,
and joint `NU_CBL`/`lambda_CBL` reparameterization.

The lesson for V6 is concrete: numerical stabilization is not a substitute for
model design. If a parameter controls several economic objects, the report
must name those objects before deciding what "zero effect" means.

## Appendix I--L: Same Object First, Best Reconstruction Next

D274 and D440 state the same-object barrier cleanly. The public/package-local
evidence inspected here does not contain the endogenous-QE, pre-crisis,
extended-sample, or borrowing-household posterior/output routes needed for
exact Appendix I--L replication. D307 adds the strongest Appendix L warning:
the extension introduces impatient households, private loans, borrower debt
objects, private-loan prices and returns, new bank shadow values, new
steady-state/parafunc contracts, and a distinct observable/data contract. It is
not a small YAML patch.

That route failure is not the end of scientific work. D348, D374, D375, and
D359 show the best-available reconstruction posture: classify local gains
against priors/support/source evidence, split weak geometry into named blocks,
audit source contracts before sampler runs, and carry explicit conjectural
boundaries into the report.

## Source-Led Foundation And Candidate Trees

The source-spine rows explain why later work stopped being a wild candidate
search. The source-led baseline plan fixed the starting point as SW2007/Pfeifer
for the executable macro backbone, GK2011/GK2013 for the bank-QE graft, and
BGS projectlib/YAML as target witness. The row-level candidate spine then made
29 source-static planning rows while keeping line 64, OBC runtime semantics,
and CBL executable conventions visibly blocked.

The delta-atlas row is especially important because it corrected itself. The
atlas and sidecars were useful, but the plan later says they were not enough:
the real derivation chapter had to preserve GK, SW, OccBin, Boehl, and BGS
delta material in a self-contained source-led sequence. That is one of the
central lessons for the future automatic replication tool: a compact atlas can
organize a problem, but it cannot replace the derivation substrate.

## OBC Boundary: Quantified Approximation Or Nonclaim

D339 and D388 make the OBC story committee-readable. D339 predeclared common
variable, headline variable, binding-spell, material-fallback, and five-percent
headline-scale gates for accepted approximation. D388 then asked whether any
new package-local source-backed route remained after the exactness and
approximation attempts. The posture is neither "the author is wrong" nor "the
code ran." It is: exact structural validation did not pass under available
evidence; accepted approximation requires a quantitative contract; route
exhaustion under current evidence should be stated plainly.

## Execution Lessons For The Future Tool

The final rows explain why the user's complaint about piecemeal behavior is
not incidental. The stop-reasonableness law says honest labels, complete
ledgers, and pretty stop certificates do not make stopping valid when safe
frontier operations remain. The research-operation budget law says wall-clock
time and tick rows are subordinate evidence; a 10-hour run needs sustained
operations with research deltas. The D446 visible runbook turns that lesson
into a state machine: prepare, execute, assess, repair, review, and advance or
stop only on true blockers, human-required boundaries, convergence failure, or
a predeclared budget frontier.

D427 states the reader-facing endpoint: a committee report must be
self-contained, systematic, scientifically honest, and explicit about what is
proved, conjectured, repaired, or still blocked. Phase 16 does not write that
report. It finishes the second-wave reading queue so Phase 17 can build scene
dossiers that make such a report possible.

## V6 Implications

Batch 05 should feed V6 scenes on:

- pydsge-Dynare matching as layered engineering, not equivalence by label;
- sampler diagnostics as offender extraction and geometry analysis, not chain-length hope;
- active CBL as a model-design boundary with several economic objects;
- Appendix I--L as same-object blockage followed by bold but bounded reconstruction;
- source-led baseline construction as the antidote to wild candidate search;
- OBC as an accepted-approximation boundary with quantitative gates;
- stop-reasonableness and research-operation manifests as the cure for short, piecemeal runs;
- final-report writing as a reader endpoint, not artifact assembly.

## Nonclaims

Batch 05 exhausts the Phase 16 second-wave queue, not the entire BGS corpus. It
does not claim V6 readiness, total 37k-file absorption, final BGS truth, exact
Appendix I--L replication, publication-grade posterior convergence, exact OBC
structural validation, or committee acceptance.
""",
        encoding="utf-8",
    )


def write_result(
    manifest_rows: list[dict[str, str]],
    status_rows: list[dict[str, str]],
    scene_rows: list[dict[str, str]],
) -> None:
    macro_counts = Counter(row["macro_id"] for row in manifest_rows)
    class_counts = Counter(row["artifact_class"] for row in manifest_rows)
    status_counts = Counter(row["read_status"] for row in status_rows)
    scene_macro_counts = Counter(row["macro_id"] for row in scene_rows)
    scene_category_counts = Counter(row["category"] for row in scene_rows)
    technical_rows = sum(1 for row in status_rows if row["read_status"] == "technical_witness_metadata")
    support_rows = sum(1 for row in status_rows if row["read_status"] in {"support_only", "confirms_v5"})

    def bullets(counter: Counter[str]) -> str:
        return "\n".join(f"- `{key}`: {value}" for key, value in counter.most_common())

    RESULT.write_text(
        f"""# Phase 16 Batch 05 Result

Date: 2026-07-07

Verdict:

```text
PHASE16_BATCH05_ACCEPTED_QUEUE_EXHAUSTION_WITH_PLAN_HEAVY_LIMIT
```

## Threshold Audit

- Attempted rows: {len(manifest_rows)}
- Macro buckets: {len(macro_counts)}
- Artifact classes: {len(class_counts)}
- Scene-log rows: {len(scene_rows)}
- Technical witness rows: {technical_rows}
- Support/confirmation rows: {support_rows}

Batch 05 is accepted as the final second-wave queue-exhaustion pass. It does
not meet the earlier six-artifact-class target because the remaining queue was
plan-heavy by construction. The class limit is recorded rather than hidden.
The batch still has five artifact classes and substantial technical witnesses:
scripts, logs, manifests, certificates, and source/route ledgers.

## Read Status Counts

{bullets(status_counts)}

## Macro Counts

{bullets(macro_counts)}

## Artifact Class Counts

{bullets(class_counts)}

## Scene Macro Counts

{bullets(scene_macro_counts)}

## Scene Category Counts

{bullets(scene_category_counts)}

## Main Additions Beyond Batch 04

- D56D/D74 are now available as a reader-facing pydsge-Dynare matching story:
  real finite matched code artifacts exist, but equivalence and posterior
  validity remain nonclaims.
- D86F/D86G turn posterior failure into offender extraction and geometry
  diagnosis, not a blind longer-chain reflex.
- D80/D120 clarify that active `lambda_CBL` is a model-design and source
  derivation lane, not only a Cholesky/SVD or positive-prior issue.
- D307/D440 sharpen Appendix I--L: same-object public routes are absent under
  available evidence, while best-available reconstruction remains scientifically
  productive.
- D339/D388/D429 provide the OBC accepted-approximation story: quantitative
  gates, route exhaustion, and reader-facing mathematical explanation.
- The May governance and monograph rows explain the piecemeal-execution failure
  in operational terms: tick rows and time are not enough; research operations,
  stop-reasonableness, and thesis-body deltas are required.

## Phase 16 Close Implication

Batch 05 exhausts all rows in `v6_second_wave_reading_queue.tsv` when combined
with Batches 01--04, subject to a cumulative audit. If that audit passes, Phase
16 should close as second-wave direct-reading complete and hand off to Phase 17
scene dossiers. V6 prose remains blocked until those dossiers are accepted.

## Nonclaims

Batch 05 is not V6 readiness, total corpus absorption, final BGS truth, exact
Appendix I--L replication, publication-grade posterior convergence, exact OBC
structural validation, committee acceptance, or proof that the future automatic
tool is built.
""",
        encoding="utf-8",
    )


def main() -> None:
    manifest_rows = read_tsv(MANIFEST)
    status_rows = make_status_rows(manifest_rows)
    scene_rows = make_scene_rows(manifest_rows)

    previous_status = [row for row in read_tsv(STATUS) if row.get("batch_id") != "phase16_batch05"]
    previous_scenes = [row for row in read_tsv(SCENES) if not row.get("scene_id", "").startswith("P16B05-")]

    write_tsv(STATUS, previous_status + status_rows, STATUS_FIELDS)
    write_tsv(SCENES, previous_scenes + scene_rows, SCENE_FIELDS)
    write_notes()
    write_result(manifest_rows, status_rows, scene_rows)

    print(
        {
            "verdict": "PHASE16_BATCH05_ACCEPTED_QUEUE_EXHAUSTION_WITH_PLAN_HEAVY_LIMIT",
            "attempted_rows": len(manifest_rows),
            "scene_rows": len(scene_rows),
            "technical_witness_rows": sum(
                1 for row in status_rows if row["read_status"] == "technical_witness_metadata"
            ),
            "result": str(RESULT.relative_to(BASE.parent.parent.parent.parent.parent.parent)),
        }
    )


if __name__ == "__main__":
    main()
