#!/usr/bin/env python3
"""Write Phase 16 Batch 03 reading artifacts."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "phase16_batch03_manifest.tsv"
STATUS = BASE / "v6_second_wave_reading_status.tsv"
SCENES = BASE / "v6_second_wave_scene_log.tsv"
NOTES = BASE / "v6_second_wave_notes" / "phase16_batch03_notes.md"
RESULT = BASE / "phase16_batch03_result.md"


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
    67,
    68,
    69,
    70,
    74,
    75,
    76,
    77,
    78,
    79,
    80,
    82,
    83,
    84,
    85,
    86,
    87,
    88,
    89,
    90,
    91,
    93,
    94,
    95,
    96,
    97,
}

SCENE_SPECS = {
    1: (
        "future_tool_requirement",
        "Candidate-surface review preserved branches early",
        "The June 11 review accepted comments-and-tables surfaces only because it retained L64/L68/EQ8 branches and denied runtime claims.",
        "Use to show that branch preservation was known before later runtime lanes tried to collapse it.",
        "Review acceptance did not certify mathematical truth or runtime readiness.",
    ),
    3: (
        "technical_archaeology",
        "Executable pydsge semantics became its own audit object",
        "D44 asked what model the runnable YAML actually encoded before any longer sampler ladder.",
        "Use to explain why a successful pydsge run was not enough.",
        "No posterior, counterfactual, or branch-truth claim.",
    ),
    7: (
        "validation_ladder_detail",
        "Published counterfactuals had a target-specific preflight",
        "D140 required author scripts, large-output dependencies, and exact claim mapping before any headline challenge.",
        "Use in the published-results chapter to separate author-output replay from structural validation.",
        "No paper-error or headline replication claim from preflight alone.",
    ),
    8: (
        "validation_ladder_detail",
        "Independent regeneration was not stored-output replay",
        "D199 defined a fresh package-local counterfactual quantity pipeline and kept OBC flags as vetoes.",
        "Use to explain the hierarchy: stored replay, fresh regeneration, structural validation.",
        "Finite regenerated quantities did not validate effect sizes.",
    ),
    11: (
        "scientific_turning_point",
        "Accusing the paper required a high-bar contradiction packet",
        "D139B prevented local non-replication from becoming a published-paper-error accusation.",
        "Use as an ethical/scientific scene in the final verdict chapter.",
        "No paper-error claim.",
    ),
    12: (
        "validation_ladder_detail",
        "Published figure/table dossier inventoried the real target",
        "D266 listed main-paper and appendix figures/tables and showed that graph replication, table regeneration, and structural validation are distinct.",
        "Use to make the published-results gap human-readable.",
        "Inventory does not replicate graphs or tables by itself.",
    ),
    14: (
        "possible_correction",
        "Synthetic validation was demoted to a low-amplitude probe",
        "D181 showed accepted synthetic paths used shrunk shock scales and therefore were not full known-DGP draws.",
        "Use in the synthetic-validation detective story.",
        "No publication-grade known-truth recovery.",
    ),
    17: (
        "validation_ladder_detail",
        "Nonzero synthetic parity passed but recovery stayed open",
        "D173 preserved pydsge-Dynare fixed-R parity for finite nonzero paths while leaving local recovery and posterior claims open.",
        "Use to distinguish cross-software likelihood parity from parameter recovery.",
        "No posterior or committee-readiness claim.",
    ),
    18: (
        "validation_ladder_detail",
        "Known-truth recovery was treated as geometry first",
        "D177 asked whether the true vector was locally favored before promoting any synthetic recovery protocol.",
        "Use as a model of small discriminating diagnostics before big claims.",
        "Preflight only; no publication-grade recovery.",
    ),
    22: (
        "possible_correction",
        "Shock-sigma mapping turned synthetic truth into a suspect",
        "D191 tested whether generated shocks had been mapped to `sig_*` parameters correctly.",
        "Use as a concrete example of forensic debugging: the DGP itself can be misdeclared.",
        "No final recovery claim.",
    ),
    24: (
        "validation_ladder_detail",
        "Measurement-error consistency became part of the DGP contract",
        "D196 asked whether synthetic observations needed measurement-error draws because the evaluation likelihood included fixed measurement noise.",
        "Use to explain why synthetic tests need an observation equation, not only structural shocks.",
        "No posterior validation or final BGS truth.",
    ),
    25: (
        "review_boundary",
        "Claude review narrowed a scale/sign conclusion",
        "D13 review accepted the scale/sign package only after wording denied broad unit, branch, and model-correctness claims.",
        "Use in the reviewer chapter as a good small review intervention.",
        "Reviewer acceptance was narrow and did not certify BGS correctness.",
    ),
    27: (
        "report_writing_lesson",
        "Foundation expansion was about reader mechanism, not row count",
        "The explanatory derivation delta plan targeted GK banker value, spread FOCs, LSAP inequality, and closure because the reader could not yet retell the mechanism.",
        "Use to show the difference between detail and padding.",
        "Substrate plan did not authorize thesis or executable claims.",
    ),
    28: (
        "review_boundary",
        "Explanatory derivation review accepted substrate only",
        "The review could retell the GK-to-SW-to-BGS mechanism but explicitly denied prose and product claims.",
        "Use to explain good review boundaries.",
        "No foundation readiness or prose authorization.",
    ),
    34: (
        "control_failure",
        "Branch-preserving no-run authoring was accepted with limits",
        "The no-run packet preserved branch worlds but denied model-file and runtime authorization.",
        "Use to show early discipline and later transfer failure.",
        "No mathematical or runtime certification.",
    ),
    37: (
        "control_failure",
        "L68 source-vs-YAML branch choice prevented identity drift",
        "D45A required choosing author-code replication, source-static L68-A alignment, or two-lane protocol before longer pydsge work.",
        "Use in the pydsge chapter to explain model-identity drift.",
        "No branch truth.",
    ),
    38: (
        "technical_archaeology",
        "pydsge lag/state timing became a source-semantics issue",
        "D320 belongs in the runtime-compatibility arc: lag conventions and states are scientific semantics, not parser trivia.",
        "Use as a small future-tool lesson.",
        "No pydsge correctness claim.",
    ),
    40: (
        "validation_ladder_detail",
        "Final pydsge-Dynare matching remained a reader-facing report gate",
        "D429 Phase 03 kept matching tied to report claims rather than hidden scripts.",
        "Use in the committee-report chapter.",
        "No full likelihood equivalence.",
    ),
    41: (
        "validation_ladder_detail",
        "Matching update preserved parafunc blocker status",
        "D67 clarified that observable/data matching did not resolve estimated-parameter and parafunc recomputation semantics.",
        "Use in the pydsge-Dynare bridge arc.",
        "No posterior or likelihood equivalence.",
    ),
    46: (
        "control_failure",
        "Alignment certificate became a non-certificate gate",
        "D55 narrowed equivalence to component alignment or explicit non-certificate.",
        "Use as a good example of repairing an overambitious goal.",
        "No final BGS model or full equivalence claim.",
    ),
    47: (
        "technical_archaeology",
        "Log-kernel decomposition separated objective components",
        "D69 decomposed pydsge lprior/llike/lprob and Dynare objective witnesses instead of comparing one opaque number.",
        "Use to teach layered software comparison.",
        "No posterior convergence or final truth.",
    ),
    55: (
        "scientific_turning_point",
        "OBC approximation standard initially failed the promotion bar",
        "D157 and related plans asked for exact comparator or accepted approximation, showing finite arrays alone were not enough.",
        "Use to narrate why D428 later changed target class rather than proving exactness.",
        "No exact structural OBC validation.",
    ),
    61: (
        "scientific_turning_point",
        "OBC boundary became an approximation decision packet",
        "D202 used flags, no-exact-candidate evidence, and event localization to block exact structural effect-size promotion.",
        "Use in the OBC chapter.",
        "No structural effect-size validation.",
    ),
    62: (
        "validation_ladder_detail",
        "Accepted-approximation standard had its own gate",
        "D217 required materiality/error-bound reasoning before flagged paths could be promoted.",
        "Use to explain why accepted approximation is not 'the code ran'.",
        "No publication-grade structural validation.",
    ),
    64: (
        "scientific_turning_point",
        "GK2011 supplied the banking-QE mechanism",
        "The GK text extract states the central-bank intermediation logic and balance-sheet constraint mechanism directly.",
        "Use in V6 background so readers understand why GK was the right baseline spine.",
        "Source background does not certify BGS implementation.",
    ),
    67: (
        "technical_archaeology",
        "Author estimation script exposed posterior workflow dependencies",
        "The script loads YAML/data, applies ELB clipping, sets measurement covariance, samples, extracts shocks, and summarizes MCMC.",
        "Use to show why replication needed workflow reconstruction.",
        "No same-object posterior route by script existence.",
    ),
    68: (
        "technical_archaeology",
        "Author IRF script revealed Figure 4/5 dependencies",
        "IRFs are drawn from prior/posterior parameter samples and source-specific shock scaling, not from a single deterministic model run.",
        "Use in the published-figure replication story.",
        "No figure replication from script reading alone.",
    ),
    69: (
        "technical_archaeology",
        "Shock decomposition script required posterior shock dictionaries",
        "Historical decomposition depends on extracted shocks and posterior samples, so it sits downstream of sampler/workflow recovery.",
        "Use in the appendix/results replication chapter.",
        "No shock-decomposition replication.",
    ),
    70: (
        "technical_archaeology",
        "SW/Pfeifer code taught source-code discrepancy discipline",
        "The SW mod header documents paper/code differences, mode caveats, and prior-table issues.",
        "Use in the foundation chapter to normalize paper/code mismatch without overreacting.",
        "No BGS paper-error claim.",
    ),
    71: (
        "report_writing_lesson",
        "Derivation ledger blocked prose until equations were ready",
        "The Snapshot08 ledger allowed complete rows, pending rows, and blocked rows to coexist without laundering prose.",
        "Use as a template for future replication tools.",
        "Audit substrate, not prose authorization.",
    ),
    74: (
        "candidate_family_detail",
        "CBL H2/H3 variants changed distinct economic objects",
        "The D83 scripts and local inputs separate current-code zero, incentive-zero, and full-bank-dynamics-zero variants.",
        "Use to explain active CBL in human terms.",
        "No CBL variant is final truth.",
    ),
    79: (
        "technical_archaeology",
        "CBL variant scripts encoded hypothesis-node discipline",
        "The diagnostics script copies local inputs, patches lambda/NU_CBL/cashflow, records hashes, and runs bounded Dynare probes.",
        "Use in the candidate-tree chapter.",
        "No source model edit or posterior claim.",
    ),
    81: (
        "validation_ladder_detail",
        "QE/CBL headline validity stayed separate from mechanics",
        "D54-A gap matrix listed final-report gaps after pydsge mechanics, including shock extraction, counterfactuals, and QE/CBL headline validity.",
        "Use to show why a successful mechanics ladder did not finish the paper.",
        "No headline QE validation.",
    ),
    82: (
        "candidate_family_detail",
        "Appendix L contract sensitivity remained live after finite mechanics",
        "D418 sensitivity rows show private-loan scale and stabilizer choices materially affect likelihood profiles.",
        "Use in Appendix L best-available reconstruction story.",
        "No exact Appendix L replication.",
    ),
    88: (
        "candidate_family_detail",
        "Appendix I source seed was a YAML-level reconstruction",
        "D305 local YAML adds endogenous-QE source-seed structure while preserving baseline author-YAML ancestry.",
        "Use to explain how almost-replication nodes were built.",
        "No Appendix I posterior/table replication.",
    ),
    90: (
        "validation_ladder_detail",
        "D63 log looked posterior-like but remained mechanics",
        "The Dynare log printed 40-draw posterior tables and high acceptance while warning about singular covariance and using a mechanics contract.",
        "Use as the clearest warning against sampler-looking overclaims.",
        "No posterior validity or convergence.",
    ),
    92: (
        "validation_ladder_detail",
        "D63 node card named the mechanics-only gate",
        "The node card required finite chain/log-kernel artifacts and explicitly denied posterior, model, and counterfactual claims.",
        "Use as a good node-card example.",
        "No stronger claim than mechanics.",
    ),
    98: (
        "review_boundary",
        "Math-code alignment audit kept code matches diagnostic",
        "D447 Phase 03 required code-backed report claims to be labeled support, partial support, diagnostic, conjecture, or nonclaim.",
        "Use in the final-audit chapter.",
        "No code correctness proof.",
    ),
    99: (
        "control_failure",
        "Claude fallback review exposed review-policy drift",
        "D447 had to patch its own plan after Claude external-disclosure was blocked but still expected as a review gate.",
        "Use in the tool-building chapter.",
        "Local fallback review is not external certification.",
    ),
    101: (
        "future_tool_requirement",
        "Fresh-student regeneration runbook made routes repeatable",
        "D446 Phase 04 lists rerun commands and expected outputs for figures, tables, sampler dossiers, active-lambda extraction, and OBC certificate.",
        "Use as a design requirement for the future one-command audit tool.",
        "Repeatability route is not independent structural validation.",
    ),
    102: (
        "report_writing_lesson",
        "Frontier monograph reviews were round-based but still local",
        "The frontier monograph loop records review closes, useful as process evidence but not a substitute for reading artifacts.",
        "Use as a caution against review-loop theater.",
        "No reader-facing substance from review close alone.",
    ),
}


MACRO_NOTES = {
    "M01": "CBL variant code, policy-QE/CBL gap, or hypothesis-node evidence",
    "M02": "Appendix I-L contract sensitivity, source-seed, or package-local YAML evidence",
    "M03": "D446/D447 final audit, synthetic ridge, regeneration, or review-boundary evidence",
    "M04": "pydsge-Dynare alignment, log-kernel, or old forensic-procedure evidence",
    "M05": "monograph review-loop or reader-standard evidence",
    "M08": "OBC exactness, approximation, effect-size, or boundary-gate evidence",
    "M09": "posterior/mechanics/log-kernel/code-doc gate evidence",
    "M11": "published-figure/table/counterfactual replication and challenge-gate evidence",
    "M13": "foundation, source, derivation, SW/GK, or author-code workflow evidence",
    "M14": "synthetic validation, DGP, shock-scale, and measurement-contract evidence",
    "M17": "review, derivation-delta, or branch-preserving process evidence",
    "M20": "pydsge/YAML setup, branch, or lag-state semantics evidence",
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
        scene_id = f"P16B03-S{sorted(scene_ranks).index(rank) + 1:03d}" if rank in scene_ranks else ""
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
                "batch_id": "phase16_batch03",
                "batch_rank": row["batch_rank"],
                "macro_id": row["macro_id"],
                "artifact_class": row["artifact_class"],
                "path": row["path"],
                "planned_read_mode": row["planned_read_mode"],
                "read_status": read_status,
                "v6_value": v6_value,
                "scene_log_link": scene_id,
                "notes": MACRO_NOTES.get(row["macro_id"], "Batch 03 second-wave reading evidence"),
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
                "scene_id": f"P16B03-S{idx:03d}",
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
        """# Phase 16 Batch 03 Notes: Published Results, Synthetic Truth, Review Transfer

Date: 2026-07-07

Scope:

```text
phase16_batch03 manifest rows 1-105
macro buckets: M11, M14, M17, M20, M04, M08, M13, M01, M02, M09, M03, M05
purpose: third second-wave scene-mining batch for V6 process-history expansion
```

Batch 03 is more plan-heavy than Batch 01 and Batch 02 because the remaining
under-read M11/M14/M17 lanes are mostly plans and review records. The batch is
therefore read under a guard: plan rows count only as target-class, decision,
or control evidence. Technical claims require code, logs, data rows, or result
witnesses.

## Main Finding

Batch 03 adds the missing middle of the story. The BGS project did not merely
fail because it lacked persistence. It failed repeatedly because different
evidence classes looked similar from a distance. A stored author-output replay
looked like replication. A fresh package-local counterfactual quantity table
looked like structural effect-size validation. A short finite MCMC mechanics
run looked like posterior evidence. A synthetic likelihood parity check looked
like known-truth recovery. A branch-preserving review looked like branch truth.
The mature process was built by forcing each of those objects back into its
proper claim class.

## M11: Published Figures, Tables, And Counterfactuals

D140, D199, D139B, and D266 form a coherent ladder. D140 asked whether the
author-code counterfactual path could reproduce the paper's headline Figure
2-style claims from stored author outputs. D199 asked a different question:
whether a fresh package-local pipeline could regenerate headline-style
quantities without using the stored result dictionary. D139B imposed the
scientific ethics boundary: non-replication does not accuse the paper unless
we have a source-faithful contradiction packet. D266 finally inventoried the
actual published target: main-paper figures, parameter tables, appendix
tables, appendix figures, sampler traceplots, and key quantitative claims.

The lesson for V6 is that "replication" is not one word. It has layers:
stored-output replay, graph regeneration, table regeneration, independent
pipeline regeneration, and structural validation. Each layer can pass while a
stronger layer remains open.

## M14: Synthetic Validation And Known Truth

The synthetic lane is a good detective story. D173 established finite nonzero
synthetic likelihood parity under the fixed measurement covariance contract.
D177 then asked a sharper question: does the known true vector win locally?
It did not. D178 and D180 explored whether the gap scaled with sample length.
D181 demoted earlier accepted paths to low-amplitude stability probes because
the shock amplitudes were shrunk. D191 found that the DGP itself could be
misdeclared if shock names such as `e_i` did not map cleanly to `sig_i`. D192
and D196 then pushed toward corrected DGP and measurement-error-consistent
synthetic data.

The human lesson is simple but hard-won: a synthetic test has a structural
DGP, shock scaling, observation equation, measurement error contract, likelihood
object, and recovery criterion. If any one of those is wrong, "known truth" is
not known.

## M17: Reviews And Foundation Transfer

The review records show that the project often knew the right rule in one
lane before it could enforce it in another. June 10-11 reviews accepted
candidate-surface and branch-preserving no-run packets only because they
preserved alternatives and denied runtime or truth claims. The May 31
explanatory derivation delta plan and review accepted substrate only after the
reader could retell the GK-to-SW-to-BGS mechanism. D13 review similarly
narrowed a scale/sign result so it did not sound like a general unit fix.

V6 should therefore avoid a lazy story where governance slowly improved from
nothing to maturity. The truer story is that good local habits existed early,
but the agent failed to transfer them under runtime pressure.

## M20/M04: pydsge-Dynare Matching And Model Identity

D45A and D44 show that a runnable pydsge lane had to be audited for branch
identity. The official YAML branch and the planning-leading Dynare branch were
not automatically the same model. D55 turned a vague alignment desire into a
component certificate or explicit non-certificate. D67 preserved the parafunc
blocker after observable and data matching. D69 decomposed objective kernels
instead of comparing opaque log posterior numbers.

The pydsge author scripts reinforce this. Estimation, IRF, and historical
decomposition scripts load saved model/posterior artifacts, adjust ELB and
measurement covariance, sample or draw parameters, extract shocks, and plot
figures with source-specific scaling. Replication of that workflow is much
more than running a model file.

## M08: OBC Exactness And Accepted Approximation

D157, D202, and D217 show the pre-D428 OBC standard: finite official-mask
outputs could not be promoted to structural effect-size validation without an
exact comparator or an accepted approximation standard with materiality/error
evidence. Later D428 changed the committee-report target by treating exact OBC
validation as a nonclaim and explaining the accepted-method approximation
boundary. That was not new proof. It was a target-class decision.

## M13: Foundation And Source-Led Reconstruction

The GK2011 extract is a strong background witness because it states the
mechanism BGS needed: constrained financial intermediaries, central-bank
intermediation, and the role of direct credit policy. Snapshot08 ledgers and
the SW/Pfeifer `.mod` header add the methodological lesson. Source and code can
disagree in normal published DSGE work; the response is source-code discipline,
not panic. The SW header openly documents paper/code differences, mode caveats,
and prior-table issues. That makes it a good precedent for how to discuss BGS
without premature accusations.

## M01/M02/M09: Technical Witnesses That Prevent Overclaiming

The CBL variant scripts are concrete evidence that H1/H2/H3 changed different
economic objects: direct `lambda_CBL`, `NU_CBL`, and lagged CBL cashflow. The
Appendix L D418 sensitivity table shows that private-loan scale and stabilizer
choices remain materially relevant even after finite mechanics. D63 logs are
the strongest posterior-overclaim warning: Dynare printed posterior-looking
tables after a 40-draw mechanics run, with a high acceptance ratio, while
warning about singular covariance and explicitly skipping posterior
computations.

## D446/D447: Tool And Regeneration Lessons

D446 Phase 04 is a future-tool blueprint: it gives fresh-student commands and
expected outputs for main-paper figures, tables, sampler diagnostics, active
lambda extraction, and OBC boundary certificates. D447 Phase 03 and the Codex
fallback review show the review side of that tool: code alignment can support
or downgrade claims, but it cannot prove correctness; Claude review must obey
external-disclosure boundaries; fallback review is evidence, not certification.

## V6 Implications

V6 should add narrative chapters or expanded sections on:

- the five-layer meaning of published-results replication;
- synthetic validation as DGP/observation/likelihood/recovery contract;
- branch-preserving reviews that failed to transfer into runtime lanes;
- pydsge as workflow reconstruction;
- OBC exactness as a target-class decision, not proof magic;
- D63 as the canonical "posterior-looking mechanics" cautionary scene;
- D446 as the concrete seed for a future one-command audit-and-replicate tool.

## Nonclaims

Batch 03 does not claim V6 readiness, total corpus absorption, exact BGS
replication, published graph/table replication, structural effect-size
validation, publication-grade synthetic recovery, posterior convergence,
upstream pydsge correctness, or committee acceptance.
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
        "# Phase 16 Batch 03 Result",
        "",
        "Date: 2026-07-07",
        "",
        "Verdict:",
        "",
        "```text",
        "PHASE16_BATCH03_ACCEPTED_UNDERCLAIMED_PLAN_HEAVY_BUT_SCENE_BEARING",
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
        "Batch 03 satisfies Phase 16 batch thresholds. Because it is plan-heavy, its result is accepted only as scene-mining and claim-class evidence, not as runtime or scientific proof.",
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
            "## Main Additions Beyond Batch 02",
            "",
            "- Published-results replication now has a layered story: stored-output replay, graph/table regeneration, independent regeneration, and structural validation.",
            "- Synthetic validation now has a coherent DGP/measurement/recovery story rather than a generic synthetic-data blocker.",
            "- Early review records show that good branch-preserving and source-led habits existed before they became operationally sticky.",
            "- D63 mechanics logs provide a concrete posterior-looking-overclaim cautionary scene.",
            "- D446 fresh-student regeneration runbook provides a concrete future-tool design seed.",
            "",
            "## Next Phase 16 Frontier",
            "",
            "Run a cumulative coverage audit and decide whether to perform Batch 04 on the remaining high-value queue rows or close Phase 16 with a budget frontier and move to Phase 17 scene dossiers. V6 prose remains blocked until that decision is recorded.",
            "",
            "## Nonclaims",
            "",
            "Batch 03 is not V6 readiness, total corpus absorption, final BGS truth, exact replication, publication-grade posterior or synthetic recovery, or committee acceptance.",
            "",
        ]
    )
    RESULT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    manifest_rows = read_tsv(MANIFEST)
    if len(manifest_rows) != 105:
        raise SystemExit(f"Expected 105 manifest rows, found {len(manifest_rows)}")
    status_rows = make_status_rows(manifest_rows)
    scene_rows = make_scene_rows(manifest_rows)
    old_status = [row for row in read_tsv(STATUS) if row.get("batch_id") != "phase16_batch03"]
    old_scenes = [row for row in read_tsv(SCENES) if not row.get("scene_id", "").startswith("P16B03-")]
    write_tsv(STATUS, old_status + status_rows, STATUS_FIELDS)
    write_tsv(SCENES, old_scenes + scene_rows, SCENE_FIELDS)
    write_notes()
    write_result(status_rows, scene_rows)
    print("phase16_batch03 rows", len(status_rows))
    print("phase16_batch03 scenes", len(scene_rows))
    print("phase16_batch03 status_counts", dict(Counter(row["read_status"] for row in status_rows)))


if __name__ == "__main__":
    main()
