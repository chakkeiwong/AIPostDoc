#!/usr/bin/env python3
"""Write Phase 16 Batch 04 reading artifacts.

This script preserves the fourth V6 second-wave direct-reading tranche in the
same durable ledgers as the earlier batches. It is idempotent for Batch 04:
existing Batch 04 rows are replaced, while other batch rows are left untouched.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "phase16_batch04_manifest.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
SCENES = BASE / "v6_second_wave_scene_log.tsv"
NOTES = BASE / "v6_second_wave_notes" / "phase16_batch04_notes.md"
RESULT = BASE / "phase16_batch04_result.md"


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


TECHNICAL_RANKS = {
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    10,
    12,
    13,
    14,
    15,
    16,
    17,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
}


SCENE_SPECS = {
    1: (
        "technical_archaeology",
        "D83 preserved source artifact hashes before CBL repair",
        "The source artifact audit ties the CBL zero-effect repair to D75/D76/D77 inputs, mode files, data, and D82 report hashes.",
        "Use in the active-CBL chapter to show that repair variants were package-local and traceable.",
        "Artifact existence and hashes do not prove the economic interpretation.",
    ),
    7: (
        "candidate_family_detail",
        "Positive CBL anchor was not only lambda_CBL",
        "D76 coefficient accounting shows `lamb_cbl=0.149`, `NU_CBL=0.741061`, total direct CBL incentive coefficient about `0.890061`, and a lagged net-worth coefficient about `0.061965`.",
        "Use to explain why active CBL is a five-object contract, not a one-parameter issue.",
        "Coefficient accounting is not posterior validity or paper truth.",
    ),
    8: (
        "scientific_turning_point",
        "CBL zero-effect split into three economic variants",
        "D83 separated current-code zero, total-incentive zero, and full bank-dynamics zero; only current-code zero kept finite/PD mechanics, while the stronger zero variants failed mode-file gates.",
        "Use as the best concrete example of hypothesis-node discipline after a deceptively simple parameter question.",
        "No CBL-zero variant is final BGS truth or policy validation.",
    ),
    11: (
        "possible_correction",
        "lambda_CBL equals zero did not necessarily mean zero liquidity effect",
        "D82 records that `NU_CBL` can remain nonzero through the `OM*R` term when `lamb_cbl=0`, so current-code zero is not automatically the paper's zero-effect world.",
        "Use in the CBL chapter before discussing priors, SVD fixes, or positive-lambda alternatives.",
        "This is an ambiguity node, not proof of an author or code error.",
    ),
    15: (
        "validation_ladder_detail",
        "D82 warm replay printed posterior-looking output with warnings",
        "The replay produced posterior tables and a Laplace log data density while warning about unbounded priors for `theta` and `pac`; the evidence belongs to mechanics and boundary diagnosis.",
        "Use beside D63 as another warning that Dynare's output labels can overstate the claim class.",
        "No posterior convergence or publication-grade sampler claim.",
    ),
    17: (
        "control_failure",
        "D402 stopped before a safe Appendix L frontier was exhausted",
        "The D402 stop audit says final gates had not passed, time was not exhausted, D403 remained a safe frontier, and no senior-PI decision boundary was crossed.",
        "Use in the stopping-behavior chapter as a concrete invalid-premature-stop scene.",
        "D402's selected candidate was not final Appendix L replication.",
    ),
    18: (
        "candidate_family_detail",
        "Appendix L stayed underclosed after finite mechanics",
        "D418 identifies private-loan scale, borrower aggregation, BAA/private-loan observables, covariance route, and stabilizer choices as omitted contracts that shape the Appendix L surface.",
        "Use in Appendix L process-history and final-report lessons.",
        "No Appendix L posterior or same-object output route.",
    ),
    19: (
        "candidate_family_detail",
        "Appendix I needed a source hypothesis rather than blind runtime",
        "D348 found remaining gain for the endogenous-QE source seed and required a constrained source-hypothesis node before further runtime.",
        "Use in the Appendix I-L chapter to show almost-replication begins with a named missing object.",
        "No Appendix I posterior, table, or figure replication.",
    ),
    21: (
        "candidate_family_detail",
        "Appendix J endpoint remained a legitimate branch",
        "D348 kept both 1983Q1-2008Q2 and 1983Q1-2008Q3 as live pre-crisis sample endpoints, with constrained continuation for the Q3 endpoint.",
        "Use to explain why endpoint authority matters before judging pre-crisis appendix replication.",
        "Endpoint candidates are not same-object posterior evidence.",
    ),
    22: (
        "candidate_family_detail",
        "Appendix K showed larger source-hypothesis pressure",
        "D348's extended-sample Appendix K node had larger remaining gain and required source hypotheses, especially around `sig_l`, before runtime promotion.",
        "Use in the Appendix K best-reconstruction section.",
        "Not a posterior mode, covariance, MCMC, table, or figure replication.",
    ),
    23: (
        "validation_ladder_detail",
        "Appendix K CBL persistence stayed a guarded blocker",
        "D357 records persistent CBL/persistence pressure under source-root guards, with `sig_cbl` as a leading positive direction.",
        "Use to explain why Appendix K mechanics were not enough for publication-grade appendix results.",
        "Pre-sampler source-guarded extension only.",
    ),
    24: (
        "validation_ladder_detail",
        "Appendix K CBL pressure was likelihood dominated",
        "D359 classified `sig_cbl` pressure as likelihood-dominated and linked it to nonzero CBL data in the extended sample.",
        "Use as a concrete scientific clue in the Appendix K almost-replication story.",
        "Not sampler readiness or Appendix K table/figure replication.",
    ),
    26: (
        "validation_ladder_detail",
        "D274 made Appendix I-L same-object route gaps explicit",
        "The route matrix lists the exact missing same-variant sampler, posterior, output, counterfactual, and model artifacts for Appendices I through L.",
        "Use to distinguish true same-object blockers from best-available reconstruction work.",
        "Public-route absence is not proof that private artifacts do not exist.",
    ),
    30: (
        "technical_archaeology",
        "D359 left its own artifact-status contradiction",
        "The D359 manifest records several existing tables but also marks the result JSON, phase result, and node card missing, even though later node-card text exists in the corpus.",
        "Use as a small scene about artifact-ledger inconsistency and why direct reading matters.",
        "A manifest mismatch is not scientific evidence about Appendix K.",
    ),
    33: (
        "future_tool_requirement",
        "Derivation obligations turned copying into discipline",
        "The MS06 ledger required every source-equation row to map to derivation status, notation, code alignment or no-run reason, and anti-padding verdict.",
        "Use in the future one-command tool chapter as the recipe for source-led copying without fake substance.",
        "A ledger is not itself reader-facing derivation prose.",
    ),
    34: (
        "report_writing_lesson",
        "The first foundation inventory was still below the serious-scale floor",
        "The base 68-row MS04/MS06 package explicitly said it did not meet the 100-200 source-grounded-unit target.",
        "Use to show why the later GK expansion was a scientific necessity, not page padding.",
        "Row count alone never certifies foundation readiness.",
    ),
    35: (
        "scientific_turning_point",
        "The 38-unit GK delta crossed the minimum foundation substrate threshold",
        "The explanatory delta added primary GK2013 mechanism and closure rows, lifting the candidate substrate from 68 to 106 source-grounded units.",
        "Use in the foundation-building arc as the moment baseline derivations became usable for downstream BGS deltas.",
        "Substrate acceptance still did not authorize final prose or code truth.",
    ),
    37: (
        "technical_archaeology",
        "The corpus manifest preserved both correct sources and misfetches",
        "The manifest records BGS, SW, GK, OccBin, Boehl, code/data witnesses, and a wrong-paper GK2011 misfetch preserved as audit evidence.",
        "Use to explain durable corpus practice: failures stay visible so future agents do not quietly reuse them.",
        "Manifest rows are source access evidence, not technical reading by themselves.",
    ),
    38: (
        "report_writing_lesson",
        "Round 4 made source-surpassing derivation the standard",
        "The Round 4 plan required five same-TeX rewrite loops, source order, hidden algebra, timing notes, and persona readback before claiming a better derivation chapter.",
        "Use to describe the shift from summary to self-contained mathematical writing.",
        "A plan for five loops is not proof the final chapter surpassed sources.",
    ),
    39: (
        "possible_correction",
        "D13 treated giant financial responses as a source-scale question",
        "The financial-block scale/sign audit started from large `mu` and bank net-worth responses and asked whether they were scale, branch, shock-size, or acceptable diagnostic magnitude.",
        "Use in the early debugging chapter to show the turn from run failure to source-scale forensics.",
        "No branch truth or final BGS model claim.",
    ),
    40: (
        "validation_ladder_detail",
        "D106 forced residual posterior directions back to source deltas",
        "The investment/nominal-policy plan treated `sig_i`, `phiss`, `psi`, and policy residuals as possible source/code deltas or residual geometry, not automatic prior edits.",
        "Use in the posterior-geometry chapter.",
        "No posterior convergence or model edit authority.",
    ),
    41: (
        "validation_ladder_detail",
        "D111 used SW/Pfeifer as a closest known-answer source",
        "The nominal-policy/labor residual plan compared BGS, YAML/data, the restricted bridge, and the SW/Pfeifer executable baseline before runtime variants.",
        "Use as an example of the closest-delta debugging skill becoming explicit.",
        "No source-backed runtime edit was implied by the plan alone.",
    ),
    42: (
        "technical_archaeology",
        "D167 checked whether OBC event vectors were the same mathematical object",
        "The q-vector timing audit required source-line witnesses, all-event reconstruction, runtime `(l,k,flag)` replay, and binding-margin recomputation.",
        "Use in the OBC chapter to show exactness debugging at the object-identity level.",
        "Source-faithful event vectors still do not validate effect sizes.",
    ),
    43: (
        "possible_correction",
        "D187 made synthetic truth suspect before judging recovery",
        "The synthetic recovery audit asked whether endpoint pressure came from calling an unscaled B16 shock vector the truth after generating low-amplitude samples.",
        "Use in the synthetic-validation detective story.",
        "No publication-grade synthetic recovery or final truth.",
    ),
    44: (
        "candidate_family_detail",
        "EQ8 source-code witness work kept old branches alive",
        "The EQ8 witness package plan belongs to the finite candidate-family arc: source/code evidence should decide whether a branch remains a live world.",
        "Use in the candidate-tree history.",
        "No EQ8 branch truth.",
    ),
    45: (
        "technical_archaeology",
        "Line 64 needed external-source and erratum retrieval",
        "The line-64 retrieval plan treated public errata/source lookup as part of model forensics rather than optional browsing.",
        "Use in the historical-forensics chapter.",
        "Search and errata lookup do not certify correctness by themselves.",
    ),
    47: (
        "technical_archaeology",
        "D74 preserved source files behind the matched finite family",
        "The D74 source audit hashes the D63/D64 `.mod`, data, and mode inputs behind the final matched finite family.",
        "Use in the pydsge-Dynare consistency chapter.",
        "Source hashes are not likelihood equivalence or posterior validity.",
    ),
    48: (
        "validation_ladder_detail",
        "Parameter mapping showed matching and curvature blockers at once",
        "The D56D mapping aligned Dynare names to YAML names and priors, while marking Hessian nonfinite rows/columns around `rho_g` and `lamb_cbl`.",
        "Use to explain that parameter-name matching and posterior curvature are separate gates.",
        "No full-surface posterior authority.",
    ),
    51: (
        "validation_ladder_detail",
        "rho_g and lamb_cbl dominated nonfinite Hessian structure",
        "The Hessian nonfinite-pair table centers on `rho_g` and `lamb_cbl`, including interactions with nearly every estimated parameter.",
        "Use in the active-CBL/posterior ridge chapter.",
        "A nonfinite Hessian table diagnoses geometry; it does not select the true model.",
    ),
    52: (
        "technical_archaeology",
        "Observable and data columns matched before deeper semantics matched",
        "D56D mapped all eleven observables to YAML expressions, Dynare `varobs`, and data columns.",
        "Use to teach layered software comparison: names and data can match while covariance and parafunc semantics remain open.",
        "No pydsge-Dynare likelihood equivalence.",
    ),
    53: (
        "technical_archaeology",
        "pydsge import compatibility became a local shim contract",
        "D69 installed in-process compatibility shims for numba, grgrlib, and SymPy assumptions so the historical pydsge stack could be inspected.",
        "Use in the remedial-action chapter.",
        "Compatibility shims are not upstream pydsge correctness.",
    ),
    56: (
        "validation_ladder_detail",
        "D74 finite matched family was mechanics, not posterior",
        "D74 produced finite D63/D64 matched-family runs with pydsge-style measurement covariance and 43-dimensional estimated vectors.",
        "Use as the software-consistency win with boundaries.",
        "No posterior convergence, paper replication, or full likelihood equivalence.",
    ),
    58: (
        "validation_ladder_detail",
        "Longer H2/H3 chains still failed readiness",
        "D86 H2/H3 4000-draw preflights had finite chains and mode files but readiness failed with R-hat maxima around 1.88 and many parameters above 1.1.",
        "Use in the posterior chapter to separate sampler mechanics from convergence.",
        "No publication-grade posterior.",
    ),
    59: (
        "review_boundary",
        "Claude accepted early OccBin diagnostics only with limits",
        "The D9/D10 review supported the lower-bound binding and threshold bracket while warning that large path magnitudes precluded economic validation.",
        "Use to explain review as claim narrowing, not truth certification.",
        "No economic OBC validation.",
    ),
    61: (
        "validation_ladder_detail",
        "D23 made policy-binding a finite candidate-family ladder",
        "The D23 plan tested the lead and one-branch comparators over a six-shock lower-bound ladder with identical extraction and no branch-truth claims.",
        "Use in the finite-family/OBC debugging history.",
        "Diagnostic binding paths are not policy IRF validation.",
    ),
    62: (
        "possible_correction",
        "D261 tested the closest OBC delta: timing shifts",
        "The official-mask timing-shift plan asked whether a one- or two-quarter shock-mask offset could rescue exact-OBC failures.",
        "Use in the OBC chapter as the closest-delta move before declaring a boundary.",
        "Timing improvement alone would not validate effect sizes.",
    ),
    63: (
        "scientific_turning_point",
        "D263 turned failed exactness into a nonacceptance certificate",
        "After timing shifts failed to rescue exactness, D263 required a plain-language certificate with evidence, vetoes, allowed claims, forbidden claims, and reopening conditions.",
        "Use in the accepted-approximation boundary chapter.",
        "No paper-error or exact structural-validation claim.",
    ),
    64: (
        "validation_ladder_detail",
        "D284 reran OBC exactness on the active-lambda selected surface",
        "The active-lambda OBC reopening plan asked whether selected-surface replay removed official-mask zero-exact-candidate events.",
        "Use to show the OBC blocker was not lazily inherited from an obsolete surface.",
        "Transferred paths were not fresh posterior extraction.",
    ),
    65: (
        "validation_ladder_detail",
        "D286 removed the fresh-extraction caveat",
        "Fresh active-lambda TEnKF/NPAS extraction tested whether exact-OBC failures survived selected-surface shock extraction.",
        "Use in the OBC chapter to show why D290 could close the local route.",
        "A small selected point set is not full posterior evidence.",
    ),
    66: (
        "scientific_turning_point",
        "D290 asked for exact comparator or approximation-error evidence",
        "The post-D286 certificate accepted OBC promotion only if exact comparator evidence or an accepted approximation-error bound existed after D286.",
        "Use to explain why the final report treats OBC as a method-boundary nonclaim.",
        "No final structural QE/CBL effect-size validation.",
    ),
    67: (
        "validation_ladder_detail",
        "D294 predeclared a 5 percent approximation-bound rule",
        "D294 would accept approximation only if maximum approximation error over headline objects was no more than 5 percent of the reported headline effect.",
        "Use as the clearest example that approximation acceptance needs a quantitative contract.",
        "Diagnostic violation reduction alone does not pass approximation.",
    ),
    68: (
        "review_boundary",
        "D303 certified no remaining package-local OBC reopening route",
        "D303 enumerated exact replay, timing shift, stronger search, approximation bound, corrected object, and independent comparator before parking local OBC reopening.",
        "Use to justify removing OBC from the ordinary open-debugging list.",
        "No claim about private official artifacts or future comparators.",
    ),
    69: (
        "future_tool_requirement",
        "The first BGS plan already wanted provenance-rich literature intake",
        "The May 14 Phase 1 plan assigned ResearchAssistant to paper metadata, section outline, equation candidates, and parser limits before code triage.",
        "Use in the origin chapter: the right instinct existed early.",
        "Parser output was never mathematical correctness.",
    ),
    72: (
        "scientific_turning_point",
        "Phase 3c introduced worlds rather than guessed author intent",
        "The early plan enumerated literal paper, derivation, code/YAML, standard-literature, implementation-shortcut, and error worlds.",
        "Use as the seed of the later best-available reconstruction doctrine.",
        "World enumeration is not world truth.",
    ),
    74: (
        "candidate_family_detail",
        "Phase 5 made diagnostic mod files into branch instruments",
        "The Dynare diagnostic plan required candidate `.mod` files to be hypothesis artifacts with promotion badges, not final implementations.",
        "Use in the branch-tree chapter.",
        "No diagnostic `.mod` is a corrected BGS model by existence.",
    ),
    78: (
        "control_failure",
        "Phase 9 knew how to reject fake tick accounting",
        "The process-recording backlog required research-operation manifests and invalid-premature-under-spend labels when safe frontier nodes remained.",
        "Use in the AI-postdoc behavior chapter to explain why short stop-go loops were a controller failure.",
        "Process governance is not research substance by itself.",
    ),
    79: (
        "review_boundary",
        "The consistency audit recorded plan evolution as live doctrine",
        "The early audit tracks the move from raw YAML worklists to automatic hypothesis testing, forensic reconstruction, tree search, and thesis-grade standards.",
        "Use as a meta-history backbone, but translate it into human story.",
        "The audit is a guide, not the story itself.",
    ),
    80: (
        "candidate_family_detail",
        "The early Dynare portfolio had many diagnostics and zero implementation-ready models",
        "The candidate portfolio dossier records 17 branch reports, 14 diagnostic `.mod` files, and zero implementation-ready `.mod` files.",
        "Use to explain why early `.mod` proliferation was useful but insufficient.",
        "No diagnostic candidate is implementation-ready.",
    ),
    82: (
        "future_tool_requirement",
        "The forensic reconstruction procedure stated the mature rule early",
        "The procedure says to treat paper, code, metadata, literature, and diagnostics as noisy witnesses and to continue through safe action queues.",
        "Use as the core doctrine for the future automatic audit-and-replicate tool.",
        "Doctrine text alone does not prove later execution obeyed it.",
    ),
    83: (
        "report_writing_lesson",
        "Phase 10a diagnosed why final reports were fake-smooth",
        "It says the previous report failed because it tried to research, derive, collect evidence, write, audit, and synthesize all at once.",
        "Use in the process-history monograph as the central report-production lesson.",
        "A dossier plan is not a committee-ready chapter.",
    ),
    85: (
        "report_writing_lesson",
        "D237 joined blocker integration with report readability",
        "The final-report plans began tying scientific blockers to human-readable committee prose rather than artifact walls.",
        "Use in the committee-report chapter.",
        "No submission readiness from plan text alone.",
    ),
    88: (
        "control_failure",
        "D293 still framed long execution as closure pressure",
        "The 15-hour final closure plan is evidence of the recurring desire for long autonomous work, but the later history shows time budgets alone did not guarantee endpoint completion.",
        "Use in the autonomy chapter.",
        "A long-run plan is not proof that the budget was honestly spent.",
    ),
    89: (
        "validation_ladder_detail",
        "D446 scope freeze made final report routes explicit",
        "The D446 scope-freeze subplan bounded what final-gap closure could and could not claim before regeneration and synthetic checks.",
        "Use in the final-report construction chapter.",
        "Scope freeze is not final scientific completion.",
    ),
    91: (
        "future_tool_requirement",
        "D446 fresh-student regeneration became repeatability infrastructure",
        "The regeneration subplan required commands and expected outputs for a fresh student to rerun major report artifacts.",
        "Use as a design seed for the future one-command tool.",
        "Repeatability infrastructure is not independent validation.",
    ),
    92: (
        "control_failure",
        "D130 showed endpoint acceptance packets can still be restricted",
        "The restricted-endpoint acceptance packet records a bounded endpoint rather than a full final BGS solution.",
        "Use in the target-class chapter.",
        "Restricted endpoint acceptance is not full-project completion.",
    ),
}


MACRO_NOTES = {
    "M01": "active CBL/liquidity coefficient, zero-effect, or variant evidence",
    "M02": "Appendix I-L same-object route, best-reconstruction, or contract evidence",
    "M03": "D446/D447 final audit, scope-freeze, synthetic-ridge, or regeneration evidence",
    "M04": "early Dynare bridge, diagnostic branch, data contract, or state-space plan evidence",
    "M06": "final report assembly, scope certificate, or committee-readability evidence",
    "M08": "OBC exactness, timing-shift, approximation-bound, or no-local-route evidence",
    "M09": "posterior, sampler, prior, ridge, or pydsge-Dynare matching evidence",
    "M13": "source-led foundation, equation inventory, derivation, or source-corpus evidence",
    "M18": "restricted endpoint and Trial 1 acceptance evidence",
    "UNMAPPED": "early full-case-study support corpus and forensic-procedure evidence",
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
    rows: list[dict[str, str]] = []
    for row in manifest_rows:
        rank = int(row["batch_rank"])
        scene_id = f"P16B04-S{sorted(scene_ranks).index(rank) + 1:03d}" if rank in scene_ranks else ""
        if rank in TECHNICAL_RANKS:
            read_status = "technical_witness_metadata"
            v6_value = "scene_bearing" if scene_id else "technical_witness"
        elif rank in scene_ranks or int(row["selection_score"]) >= 152:
            read_status = "scene_deepens_v5"
            v6_value = "scene_bearing" if scene_id else "support_or_confirmation"
        else:
            read_status = "confirms_v5"
            v6_value = "support_or_confirmation"
        rows.append(
            {
                "batch_id": "phase16_batch04",
                "batch_rank": row["batch_rank"],
                "macro_id": row["macro_id"],
                "artifact_class": row["artifact_class"],
                "path": row["path"],
                "planned_read_mode": row["planned_read_mode"],
                "read_status": read_status,
                "v6_value": v6_value,
                "scene_log_link": scene_id,
                "notes": MACRO_NOTES.get(row["macro_id"], "Batch 04 second-wave reading evidence"),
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
                "scene_id": f"P16B04-S{idx:03d}",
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
        """# Phase 16 Batch 04 Notes: CBL, Appendix I-L, Foundation Discipline, And OBC Boundaries

Date: 2026-07-07

Scope:

```text
phase16_batch04 manifest rows 1-92
macro buckets: M01, M02, M13, M09, M08, M04, UNMAPPED, M06, M03, M18
purpose: fourth second-wave scene-mining batch for V6 process-history expansion
```

Batch 04 is intentionally technical. Its value is not page count or artifact
quantity. Its value is that it explains several long-running puzzles in
human terms: why active CBL was not one parameter, why Appendix I-L needed
best-available reconstruction after same-object artifacts were missing, why
foundation derivations had to be source-led and source-surpassing, why
pydsge-Dynare matching was real but bounded, and why OBC exactness became a
method-boundary nonclaim rather than a forever-open debugging item.

## M01: Active CBL Was A Five-Object Model-Design Problem

The strongest Batch 04 CBL evidence is D83 coefficient accounting. The D76
positive-anchor baseline has `lamb_cbl=0.149`, `NU_CBL=0.741061...`, a total
direct incentive coefficient near `0.890061...`, and a lagged CBL net-worth
coefficient near `0.061965...`. This makes the central lesson concrete:
setting only `lamb_cbl` to zero does not necessarily implement the prose idea
that liquidity injections have no effect.

D82 states the ambiguity directly. The YAML bank incentive row uses
`(lamb_cbl+NU_CBL)*cbl`, and the `NU_CBL` formula can remain nonzero through
the `OM*R` term when `lamb_cbl=0`. D83 then tests three economic variants:
current-code zero, total-incentive zero, and full-bank-dynamics zero. The
current-code zero route kept finite/PD mechanics, while the stronger zero
variants failed mode-file gates. That is a story about model design and
source-code interpretation, not merely about finding a prior away from zero.

## M02: Appendix I-L Needed Bold But Bounded Reconstruction

D274's route matrix is the clean same-object map. For Appendix I, the missing
objects are the same endogenous-QE model/YAML, same-variant sampler/output,
and counterfactual/decomposition routes. For Appendix J, the missing objects
are pre-crisis model/data-window sampler outputs and same-window IRF routes.
For Appendix K, the missing objects are extended-sample sampler, output, and
counterfactual/IRF routes. For Appendix L, the public route lacks the
borrowing-household executable model, posterior route, and counterfactual
route.

That does not mean the lane is scientifically empty. D348, D357, D359, D374,
D402, and D418 show how to proceed: create source-backed nodes, test
nearby candidate surfaces, state remaining contract gaps, and write the best
scientifically defensible reconstruction. D402 is also a stopping-behavior
warning: the stop audit says D403 remained a safe next frontier, so closing
there would have been premature for the broader goal.

## M13: Source-Led Foundation Became A Discipline, Not A Slogan

The MS04/MS06 ledgers show what "copy and derive" came to mean operationally.
Every source equation needs a source ID, exact source location, notation IDs,
derivation obligation, code alignment or no-run reason, and anti-padding
verdict. The base 68-row package explicitly said it was not enough for the
serious 100--200 unit foundation target. The 38-unit GK2013 explanatory delta
then lifted the candidate substrate to 106 source-grounded units and focused
the added rows on primary GK mechanism and closure, not padding.

The corpus manifest is also a lesson. It preserves the correct BGS, SW, GK,
OccBin, Boehl, code, and data sources, but also records a wrong-paper GK2011
misfetch as audit evidence. A future tool should preserve those failed
retrievals, because silent cleanup is how later agents accidentally reuse bad
sources.

## M09: pydsge-Dynare Matching Was A Real Win With Strict Boundaries

D56D mapped Dynare names to YAML names, priors, calibration, bounds, and data
columns. The observable-data mapping matched all eleven observables. D74 then
produced finite matched-family mechanics with pydsge-style measurement
covariance and 43 estimated dimensions. That is real engineering progress.

But the same evidence preserves the boundary. The Hessian nonfinite-pair table
is dominated by `rho_g` and `lamb_cbl`, including interactions with nearly
every estimated parameter. D86 H2/H3 longer chains had finite files and mode
artifacts but failed readiness, with R-hat maxima around 1.88 and many
parameters above 1.1. Therefore the correct story is software-consistency
progress plus posterior-geometry blockage, not publication-grade posterior
replication.

## M08: OBC Moved From Open Debugging To Method-Boundary Nonclaim

The OBC lane shows closest-delta debugging at its best. D261 tested the
obvious timing-shift repair. D284 reran exactness on the active-lambda selected
surface. D286 removed the fresh-extraction caveat. D290 then demanded either
exact comparator evidence or an accepted approximation-error bound. D294
predeclared a 5 percent approximation rule for headline objects. D303 finally
enumerated the remaining package-local routes and certified that no local
route remained.

That does not prove the published OBC paths are exact, and it does not prove
the author is wrong. It supports the final report posture the user requested:
classify exact OBC/effect-size validation as a known limitation of this solver
class and accepted approximation standard, with exact structural validation
left as a nonclaim unless a new comparator or bound appears.

## M04 And UNMAPPED: The Early Plan Already Knew The Right Moves

The May 14-16 plans contain the embryo of the mature doctrine. Phase 1 wanted
ResearchAssistant provenance before equation correction. Phase 2 treated
replication code as a fallible witness. Phase 3c introduced competing worlds:
literal paper, derivation-from-primitives, code/YAML, standard literature,
implementation shortcut, and possible paper/code error. The forensic
procedure said to treat every artifact as a noisy witness and to continue
through safe-action queues instead of stopping on ambiguity.

The later problem was not lack of ideas. It was transfer failure. The branch
tree, diagnostic `.mod` portfolio, and process ledgers existed early, but
they often served stop certificates and artifact control before the final
scientific endpoint and human-readable report governed every lane.

## M06/M03/M18: Final Report Control Was About Target Class

The final report plans show the endpoint narrowing process. D237 tied blocker
integration to readability; D239/D240 scoped final-surface claims; D293 still
shows the recurring temptation to equate long-run intent with closure. D446
then made scope freeze, synthetic-ridge checks, and fresh-student regeneration
part of the final route.

The V6 history should therefore say plainly: long authorization windows did
not fix early stopping by themselves. The missing ingredient was a controller
that kept asking whether the final endpoint, not the local phase artifact, had
actually been reached.

## V6 Implications

Batch 04 should feed V6 scenes on:

- active CBL as a five-object contract;
- Appendix I-L as best-available reconstruction after same-object blockers;
- source-led foundation copying as disciplined derivation, not plagiarism or padding;
- pydsge-Dynare matching as a real but bounded software-consistency win;
- OBC as accepted approximation boundary after closest-delta exhaustion;
- early doctrine transfer failure as the main AI-postdoc lesson.

## Nonclaims

Batch 04 does not claim V6 readiness, total corpus absorption, final BGS truth,
Appendix I-L same-object replication, publication-grade posterior convergence,
exact OBC structural validation, or committee acceptance.
""",
        encoding="utf-8",
    )


def write_result(status_rows: list[dict[str, str]], scene_rows: list[dict[str, str]]) -> None:
    status_counts = Counter(row["read_status"] for row in status_rows)
    macro_counts = Counter(row["macro_id"] for row in status_rows)
    class_counts = Counter(row["artifact_class"] for row in status_rows)
    scene_macro_counts = Counter(row["macro_id"] for row in scene_rows)
    scene_category_counts = Counter(row["category"] for row in scene_rows)
    lines = [
        "# Phase 16 Batch 04 Result",
        "",
        "Date: 2026-07-07",
        "",
        "Verdict:",
        "",
        "```text",
        "PHASE16_BATCH04_ACCEPTED_TECHNICAL_SCENE_MINING_WITH_ARTIFACT_CLASS_LIMIT",
        "```",
        "",
        "## Threshold Audit",
        "",
        f"- Attempted rows: {len(status_rows)}",
        f"- Macro buckets: {len(macro_counts)}",
        f"- Artifact classes: {len(class_counts)}",
        f"- Scene-log rows: {len(scene_rows)}",
        f"- Technical witness rows: {status_counts.get('technical_witness_metadata', 0)}",
        "",
        "Batch 04 satisfies the substantive direct-reading target: more than 90 rows, 10 macro buckets, more than 25 scene rows, and many technical witness rows. It does not satisfy the earlier six-artifact-class Batch 01 target because the remaining high-value queue at this point is concentrated in plans, data/runtime outputs, candidate/node cards, and ledgers. This class deficit is recorded as a limit, not hidden.",
        "",
        "## Read Status Counts",
        "",
    ]
    for key, value in status_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Macro Counts", ""])
    for key, value in macro_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Artifact Class Counts", ""])
    for key, value in class_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Scene Macro Counts", ""])
    for key, value in scene_macro_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Scene Category Counts", ""])
    for key, value in scene_category_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(
        [
            "",
            "## Main Additions Beyond Batch 03",
            "",
            "- Active CBL now has a concrete coefficient-accounting story: `lambda_CBL`, `NU_CBL`, lagged cashflow, CBL process, and observable are separable objects.",
            "- Appendix I-L now has a same-object route matrix plus best-reconstruction node evidence, not only conservative nonclaims.",
            "- The foundation-copying lesson now has row-level evidence: 68 units were too thin, and the 38-unit GK delta crossed the minimum substrate threshold.",
            "- pydsge-Dynare matching is now narrated as a bounded software-consistency win with posterior-curvature blockers around `rho_g` and `lamb_cbl`.",
            "- OBC is now a closest-delta exhaustion story: timing shifts, active-lambda replay, fresh extraction, approximation-bound rule, and no-local-route certificate.",
            "- The early May plans show that the right forensic doctrine existed early; the later failure was transfer into endpoint-governed execution.",
            "",
            "## Next Phase 16 Frontier",
            "",
            "Run a cumulative coverage audit. If safe unread rows remain with high scene value, build Batch 05. If the remaining rows are mostly low-value duplicates or plan-only support, close Phase 16 with an explicit budget frontier and move to Phase 17 scene dossiers. V6 prose remains blocked until Phase 17 has accepted scene dossiers.",
            "",
            "## Nonclaims",
            "",
            "Batch 04 is not V6 readiness, total corpus absorption, final BGS truth, exact replication, publication-grade posterior convergence, exact OBC structural validation, or committee acceptance.",
            "",
        ]
    )
    RESULT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    manifest_rows = read_tsv(MANIFEST)
    if len(manifest_rows) != 92:
        raise SystemExit(f"Expected 92 manifest rows, found {len(manifest_rows)}")
    status_rows = make_status_rows(manifest_rows)
    scene_rows = make_scene_rows(manifest_rows)
    old_status = [row for row in read_tsv(STATUS) if row.get("batch_id") != "phase16_batch04"]
    old_scenes = [row for row in read_tsv(SCENES) if not row.get("scene_id", "").startswith("P16B04-")]
    write_tsv(STATUS, old_status + status_rows, STATUS_FIELDS)
    write_tsv(SCENES, old_scenes + scene_rows, SCENE_FIELDS)
    write_notes()
    write_result(status_rows, scene_rows)
    print("phase16_batch04 rows", len(status_rows))
    print("phase16_batch04 scenes", len(scene_rows))
    print("phase16_batch04 status_counts", dict(Counter(row["read_status"] for row in status_rows)))


if __name__ == "__main__":
    main()
