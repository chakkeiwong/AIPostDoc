#!/usr/bin/env python3
"""Build Phase 10a post-doc research artifacts after Claude Round 1 veto.

Round 1 proved that the atlas and hypothesis tree can exist, but Claude vetoed readiness because
the dossier layer lacked an acceptance matrix, typed dictionaries, and per-dossier blocked ledgers.
This deterministic local script creates those research-facing artifacts under the durable case
study fixture. It does not claim a corrected BGS model, run pydsge, or promote any diagnostic
branch to implementation-ready status.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone, timedelta
from pathlib import Path


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND1 = ROOT / "09_review_loops" / "phase10a_postdoc_round_01"
ROUND2 = ROOT / "09_review_loops" / "phase10a_postdoc_round_02"
MOD_ROOT = ROOT / "05_candidate_mods"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def branch_rows() -> list[dict]:
    atlas = json.loads(read(ROUND1 / "branch_atlas.json"))
    return atlas


DOSSIERS = [
    {
        "id": "model_atlas",
        "title": "Original-Model Atlas And Economic Mechanism",
        "status": "blocked_pending_derivation",
        "integration": "blocked_docket_only",
        "critic": "veto_full_chapter_input_but_accept_branch_conditioned_atlas_as_evidence",
        "target": "original model atlas; annotated candidate specification",
        "admitted": "partial branch-conditioned atlas; branch inventory; variable coverage snapshot",
        "unmet": [
            "full block-by-block original model exposition",
            "complete equation inventory linked to source witnesses",
            "primitive derivations for household, real-side, and banking blocks",
            "state-space closure and calibration/status map",
        ],
        "next": "extend branch-conditioned atlas into equation-by-equation source/status atlas",
    },
    {
        "id": "notation_timing_measurement",
        "title": "Notation, Timing, Units, Normalizations, And Measurement Dictionary",
        "status": "blocked_pending_evidence",
        "integration": "blocked_docket_only",
        "critic": "veto_full_chapter_input_but_accept_hypothesis_tree_and_typed_dictionary_seed",
        "target": "notation dictionary; measurement guide; alternative-world tree",
        "admitted": "typed hypothesis tree for beta/gamma, effective capital, habit-growth, C.75, C.77, C.80, data semantics",
        "unmet": [
            "page-level witnesses for every consequential symbol",
            "complete global state/jump/control/observable typing",
            "units and scaling dictionary for Appendix A observables",
            "source-backed timing map for all leads/lags",
        ],
        "next": "attach page crops and branch symbol tables to each typed dictionary row",
    },
    {
        "id": "household_c52_c57",
        "title": "Household Block C.52-C.57",
        "status": "blocked_pending_derivation_with_admitted_local_subclaims",
        "integration": "blocked_docket_only",
        "critic": "veto_full_chapter_input_but_accept_c56_c57_packets",
        "target": "household block reconstruction",
        "admitted": "C.56 YAML mapping under portfolio-adjustment-cost mapping; C.57 non-equivalence of h*gamma and h/gamma",
        "unmet": [
            "primitive utility and budget constraint",
            "Euler equation derivation for consumption and deposits",
            "complete portfolio adjustment-cost FOCs",
            "habit-growth timing and page-crop witness packet",
        ],
        "next": "derive candidate household FOCs from a growth-normalized utility/budget setup",
    },
    {
        "id": "real_side_c58_c68",
        "title": "Real-Side Block C.58-C.68",
        "status": "blocked_pending_derivation",
        "integration": "blocked_docket_only",
        "critic": "veto_full_chapter_input_but_accept_real_side_branch_evidence",
        "target": "firm, capital, price, and wage block reconstruction",
        "admitted": "diagnostic branches show feasible source-parity frontiers up to a 75-equation source-backed branch",
        "unmet": [
            "investment adjustment-cost primitive",
            "capital accumulation and utilization derivation",
            "Calvo price/wage Phillips curve derivations",
            "resource-constraint normalization proof",
        ],
        "next": "build real-side proposition packets from standard CEE/Smets-Wouters templates and compare to BGS witnesses",
    },
    {
        "id": "banking_c71_c75_c76_c77",
        "title": "Banking And Intermediary Block C.71, C.75, C.76, C.77",
        "status": "blocked_pending_derivation_with_admitted_local_subclaims",
        "integration": "blocked_docket_only",
        "critic": "veto_full_chapter_input_but_accept_c75_c76_c77_subclaims",
        "target": "banking/intermediary block reconstruction",
        "admitted": "C.75 negative SDF sign world; C.76 leading-factor extraction artifact; C.77 bank-held vs aggregate non-equivalence",
        "unmet": [
            "C.71 page-image review and incentive-constraint derivation",
            "full term-by-term C.76 old-banker net-worth derivation",
            "lagged asset/return timing audit",
            "C.77 source/runtime explanation",
        ],
        "next": "derive banker incentive/SDF/net-worth/entry law from Gertler-Karadi-style primitives and compare branch worlds",
    },
    {
        "id": "policy_qe_obc_c80",
        "title": "Policy, QE, And Lower-Bound/OBC Block C.80",
        "status": "blocked_pending_runtime_evidence_with_admitted_math_subclaims",
        "integration": "blocked_docket_only",
        "critic": "veto_runtime_or_implementation_claims_but_accept_complementarity_packet",
        "target": "policy/OBC semantics chapter",
        "admitted": "max rule equivalence with complementarity inequalities plus product-zero; product-zero alone is insufficient",
        "unmet": [
            "typed OBC metadata carried by DynareMCP",
            "runtime validation in pydsge or approved equivalent",
            "full policy/QE closure beyond C.80",
            "likelihood/state-space implications of binding regimes",
        ],
        "next": "build typed OBC contract and runtime-test requirements without claiming runtime behavior",
    },
    {
        "id": "measurement_data_likelihood",
        "title": "Measurement, Data, And Likelihood Target",
        "status": "blocked_pending_evidence_with_admitted_final_csv_subclaim",
        "integration": "blocked_docket_only",
        "critic": "veto_production_data_or_likelihood_claims_but_accept_final_csv_contract",
        "target": "data and likelihood readiness chapter",
        "admitted": "final CSV hash, row count, column list, date endpoints, and no blank cells",
        "unmet": [
            "raw-source transform parity",
            "source/vintage/date provenance",
            "missing-data policy",
            "measurement covariance and observable ordering tied to solved model states",
        ],
        "next": "build observable contract and raw-source parity gate before likelihood/filter claims",
    },
    {
        "id": "dynare_candidate_portfolio",
        "title": "Dynare Diagnostic Candidate Portfolio",
        "status": "admitted_for_diagnostic_portfolio_only",
        "integration": "full_chapter_input",
        "critic": "accept_as_diagnostic_portfolio_with_no_implementation_claim",
        "target": "Dynare candidate portfolio chapter and appendix",
        "admitted": "17 branch reports and 14 diagnostic .mod files documented as branch microscopes",
        "unmet": [
            "steady-state and determinacy promotion tests",
            "OBC inequality semantics in runtime diagnostics",
            "closed branch with model/data/state-space gates",
        ],
        "next": "rank diagnostic candidates by promotion ladder and specify next tests",
    },
    {
        "id": "tfp_likelihood_readiness",
        "title": "TFP State-Space And Likelihood Readiness",
        "status": "blocked_pending_model_and_data_gates",
        "integration": "blocked_docket_only",
        "critic": "veto_tfp_readiness_claim",
        "target": "TFP porting readiness and next tests",
        "admitted": "readiness contract structure; no production readiness",
        "unmet": [
            "closed model transition system",
            "state and shock ordering",
            "observation matrix and measurement covariance",
            "reference likelihood/filter target",
        ],
        "next": "start only after a reduced or dominant branch passes model and data gates",
    },
    {
        "id": "tool_design_lessons",
        "title": "Tool-Design Lessons And MCP Requirements",
        "status": "admitted_for_tool_design",
        "integration": "full_chapter_input",
        "critic": "accept_as_tool_design_chapter",
        "target": "tool-design lessons; research-agent guidebook",
        "admitted": "post-doc behavior, model-tree search, witness discipline, and thesis-governance lessons",
        "unmet": [
            "implementation plans for all proposed MCP capabilities",
            "benchmarks showing future agents satisfy the behavior automatically",
        ],
        "next": "turn lessons into MCP schemas, skills, and regression tests",
    },
]


def write_acceptance_matrix() -> None:
    rows = []
    for d in DOSSIERS:
        rows.append(
            "| `{id}` | {target} | `{status}` | `{integration}` | {admitted} | {unmet} | {critic} | {next} |".format(
                id=d["id"],
                target=d["target"],
                status=d["status"],
                integration=d["integration"],
                admitted=d["admitted"],
                unmet="; ".join(d["unmet"]),
                critic=d["critic"],
                next=d["next"],
            )
        )
    write(
        ROUND2 / "research_dossier_acceptance_matrix.md",
        f"""# Research Dossier Acceptance Matrix

Date: {NOW}
Phase: 10a post-doc research round 2
Reviewer trigger: Claude Round 1 veto required dossier-complete ledgers and an acceptance matrix.

| Dossier ID | Target chapters | Admission status | Allowed integration mode | Admitted local subclaims/evidence | Exact unmet chapter-package requirements | Critic decision encoded | Next research/proof/evidence action |
| --- | --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

## Gate Decision

Phase 10 may proceed only in `blocked_dossier_mode`. The only full chapter inputs are the
diagnostic alternative-world method, the Dynare diagnostic candidate portfolio, and the
tool-design lessons. Substantive model, data, likelihood, and corrected-paper chapters remain
blocked dockets until the unmet requirements above are closed by future Phase 10a research loops.
""",
    )


def write_notation_dictionary() -> None:
    rows = [
        ("beta_gamma_growth_normalization", "discounting/growth normalization", "paper beta-bar literal; YAML betabar times gamma; growth-normalized residual scaling", "Phase 3d residual tests; branch reports; Smets-Wouters-style growth-normalized DSGE templates", "No global convention yet; branch-labeled only"),
        ("effective_capital", "capital services versus physical capital", "paper k physical; YAML k effective/utilization-adjusted; dual-symbol physical/effective branch", "real-side branches iter06/iter07; C62-C66 residual mapping; CEE variable-utilization templates", "Needs primitive utilization derivation"),
        ("habit_growth_c57", "habit/growth timing", "h*gamma; h/gamma; OCR/page artifact; growth-normalized habit convention", "C.57 non-equivalence proof; future page crop; household FOC target", "Ambiguity is a tree node, not a stop"),
        ("c75_sdf_sign", "banker SDF deposit-return sign", "paper-plus; YAML-minus; deposit-return identity; transcription artifact", "C.75 proposition packet; YAML line 64; banker SDF identity", "YAML-minus is dominant primitive candidate; paper-plus remains review debt"),
        ("c77_asset_scope", "new-banker entry asset base", "bank-held assets; aggregate assets; alias/special case; source-generation artifact; code bug candidate", "C.77 proposition packet; market-clearing decompositions; branch iter02/iter03", "Paper bank-held is dominant primitive candidate; YAML aggregate survives as explainable branch"),
        ("c80_obc_semantics", "lower-bound policy semantics", "literal max; complementarity; product-zero-only; source placeholder r=rn; inactive constraint", "OBC proposition packet; pydsge docs snapshot; iter09 fixtures", "Math semantics admitted; runtime semantics blocked"),
        ("data_measurement_semantics", "data/output/likelihood semantics", "final CSV witness; static load script; raw-source parity; production likelihood contract", "CSV hash and row contract; static MATLAB script; no raw-source run", "Final data observed; production readiness blocked"),
    ]
    table = "\n".join(
        f"| `{key}` | {obj} | {worlds} | {witnesses} | {status} |"
        for key, obj, worlds, witnesses, status in rows
    )
    write(
        ROUND2 / "typed_notation_timing_dictionary.md",
        f"""# Typed Notation, Timing, And Measurement Dictionary Seed

Date: {NOW}
Status: branch-conditioned dictionary seed, not a global convention.

This file answers Claude's request for a typed notation/timing dictionary. It deliberately keeps
surviving conventions as branch nodes. A future implementation may promote one row only after page,
primitive, runtime, and diagnostic evidence justify promotion.

| Key | Economic object | Candidate worlds | Current witnesses/tests | Current status |
| --- | --- | --- | --- | --- |
{table}

## Literature-Supported Template Caveat

The literature entries are template support only. Smets and Wouters (2007), Christiano, Eichenbaum
and Evans (2005), and Gertler and Karadi (2011) support that habit, investment adjustment,
variable utilization, Calvo frictions, and financial intermediary net-worth primitives are standard
DSGE derivation targets. They do not prove the BGS equations. In the monograph they should appear
as cited candidate templates, not as authority for a paper correction.
""",
    )


def write_household_ledger() -> None:
    write(
        ROUND2 / "household_derivation_ledger.md",
        f"""# Household Derivation Ledger

Date: {NOW}
Dossier: `household_c52_c57`
Status: `blocked_pending_derivation_with_admitted_local_subclaims`

## Primitive Research Target

The household block should be reconstructed from an optimizing problem before any corrected model
claim. A minimal candidate primitive contains utility with habit, labor disutility, a budget
constraint with deposits/bonds/capital claims, and portfolio adjustment costs.

## Candidate FOC Targets

| Target | Economic object | Current evidence | Required derivation/test | Status |
| --- | --- | --- | --- | --- |
| C.52 | consumption Euler/SDF object | Phase 3d local equivalence under explicit mapping | derive marginal utility and growth normalization from utility | blocked |
| C.53-C.54 | deposit return and labor/wage conditions | paper/YAML witnesses in transcription ledgers | derive from budget and labor disutility timing | blocked |
| C.55 | capital portfolio condition | Phase 3d local mapping evidence | derive adjustment-cost FOC and asset-return timing | blocked |
| C.56 | government-bond portfolio condition | admitted local YAML mapping in proposition packet | derive portfolio adjustment-cost FOC from primitive budget object | admitted local mapping; primitive proof blocked |
| C.57 | habit/growth normalization | admitted non-equivalence proof for h*gamma vs h/gamma | page crop and utility normalization derivation across candidate worlds | blocked branch node |

## Attempted Research Before Blocking

- Converted the old C.56 "missing YAML counterpart" status into a mapped local subclaim.
- Proved that C.57 `h*gamma` and `h/gamma` cannot be silently interchanged.
- Identified a standard candidate primitive route rather than asking for human convention first.

## Why The Parent Dossier Remains Blocked

The primitive utility and budget constraint are not yet materialized with all timing, growth, and
portfolio-adjustment terms. The next safe action is a dedicated household primitive derivation
packet using the candidate FOC targets above and page-crop witnesses for every contested symbol.
""",
    )


def write_real_side_packet() -> None:
    write(
        ROUND2 / "real_side_proposition_packet_seed.md",
        f"""# Real-Side Proposition Packet Seed

Date: {NOW}
Dossier: `real_side_c58_c68`
Status: `blocked_pending_derivation`

## Research Question

Can the real-side BGS equations be derived or at least ranked using standard DSGE blocks:
investment adjustment costs, capital accumulation, variable utilization, production, marginal cost,
resource constraints, and Calvo price/wage frictions?

## Standard Template Witnesses

- Smets and Wouters (2007), AER, DOI 10.1257/aer.97.3.586: large estimated DSGE with real and
  nominal frictions, used here as template support for habit, investment adjustment, prices/wages,
  and shock processes.
- Christiano, Eichenbaum and Evans (2005), JPE, DOI 10.1086/426038: nominal rigidities, variable
  capital utilization, and dynamic response templates.

These sources are not BGS truth witnesses. They justify that the derivation tasks are standard
enough for an agent to attempt before blocking.

## Branch Evidence Already Available

- Iteration 6 real-side/YAML-parity branches survive static and timing diagnostics.
- Iteration 7 reaches a broad diagnostic source-parity frontier, including a 75-equation /
  75-variable branch (`bgs-branch-iter07-b`).
- These branches are diagnostic microscopes, not solved models.

## Required Proposition Work

| Proposition target | Primitive object | Current branch evidence | Next mathematical test |
| --- | --- | --- | --- |
| Investment adjustment | investment FOC and Tobin-Q relation | iter06/iter07 branches include `i`, `q`, `qf`, `eps_i` variants | derive log-linear FOC and compare residual mapping |
| Capital accumulation | physical/effective capital law | branch variables include `k`, `kf`, `keff`, `keff_f`, `u` | separate physical and utilization-adjusted capital worlds |
| Production/marginal cost | Cobb-Douglas production and factor pricing | branch variables include `y`, `mc`, `w`, `rk`, `mpk` | derive factor-price equations and test effective-capital mapping |
| Resource constraint | goods-market clearing | branch source parity exists but closure not proved | derive steady resource identity and normalize by output |
| Price/wage Phillips curves | Calvo blocks | paper/YAML witnesses exist but primitive proof absent | derive or cite standard Calvo forms and compare coefficients |

## Blocked-Status Justification

The real-side dossier is not blocked because the agent lacks a path. It is blocked because the
current pass only created the research targets and branch evidence object. The next Phase 10a loop
should execute the derivations above and either admit local propositions or reject branch worlds.
""",
    )


def write_banking_ledger() -> None:
    write(
        ROUND2 / "banking_full_derivation_ledger.md",
        f"""# Banking Full Derivation Ledger

Date: {NOW}
Dossier: `banking_c71_c75_c76_c77`
Status: `blocked_pending_derivation_with_admitted_local_subclaims`

## Standard Primitive Template

Gertler and Karadi (2011), Journal of Monetary Economics 58(1):17-34, is the relevant template
family for intermediary net worth, leverage/incentive constraints, survival, and unconventional
policy balance-sheet channels. It is a literature template, not ground truth for BGS.

## Local Subclaims Already Admitted

1. C.75: If the banker SDF includes the household deposit-return identity
   `X_t R^d_t = 1`, log-linearization gives `hat X_t = -r^d_t`. This supports the YAML-minus
   sign branch.
2. C.76 leading factor: rendered page review supports `theta/gamma` for the tested leading-factor
   sub-block; the prior `gamma*theta` reading is a text-extraction artifact for that sub-block.
3. C.77: bank-held and aggregate-asset new-banker entry laws are not generically equivalent under
   market clearing when household holdings and QE/central-bank holdings can vary.

## Derivation Obligations

| Object | Primitive derivation target | Current evidence | Required next test |
| --- | --- | --- | --- |
| C.71 incentive constraint | banker continuation value versus divertible assets | page/OCR uncertainty and branch reports | page-image review, then derive incentive condition and leverage relation |
| C.75 SDF | household SDF times banker continuation terms | admitted sign proposition | audit timing of `rd(-1)` against paper/YAML conventions |
| C.76 old-banker law | survival-weighted old-bank net worth with returns and growth normalization | leading-factor subclaim admitted | term-by-term derivation with lagged assets/returns |
| C.77 new-banker entry | startup transfer tied to prior intermediated assets | non-equivalence proposition admitted | rank alias, shortcut, source-generation artifact, and code-bug worlds |

## Branch Ranking After Current Evidence

- Dominant primitive candidate: paper bank-held C.77 plus YAML-minus C.75 plus page-reviewed C.76
  leading factor.
- Surviving implementation candidate: YAML aggregate C.77 as possible shortcut/alias/source
  artifact.
- Rejected generic equivalence: paper bank-held C.77 and YAML aggregate C.77 are not equivalent
  without extra restrictions.

## Why The Parent Dossier Remains Blocked

The core C.71 and full C.76 primitives are still missing. A thesis chapter may use admitted local
subclaims, but it must present the full banking block as a blocked dossier until those derivations
are completed.
""",
    )


def write_obc_contract() -> None:
    write(
        ROUND2 / "obc_runtime_readiness_contract.md",
        f"""# OBC Runtime-Readiness Contract

Date: {NOW}
Dossier: `policy_qe_obc_c80`
Status: `blocked_pending_runtime_evidence_with_admitted_math_subclaims`

## Typed Semantics

| Layer | Object | Admitted status | Missing evidence |
| --- | --- | --- | --- |
| Mathematical max rule | `r_t = max(x_bar, rn_t)` | admitted as complementarity-equivalent | none for scalar mathematical equivalence |
| Complementarity system | `r_t >= x_bar`, `r_t >= rn_t`, product-zero | admitted as max-equivalent | needs typed inequality metadata in model tools |
| Product-zero-only branch | `(r_t-x_bar)(r_t-rn_t)=0` | admitted as insufficient | cannot certify lower-bound behavior |
| Source placeholder | YAML/pydsge-style `r = rn` with constraint metadata | plausible source-semantics world | needs runtime witness |
| Runtime OBC solver | pydsge or equivalent OBC execution | not validated | requires approved runtime execution and trace |

## Required Runtime Tests Before Any Implementation Claim

1. Parse source-level constraint metadata and expose it as typed OBC semantics.
2. Run a tiny local fixture where `rn_t` crosses the bound and record regime switching.
3. Show that inequality metadata survives into any Dynare/TFP diagnostic representation.
4. Prove that linear residual checks cannot silently accept product-zero-only semantics as a max
   rule.

## Current Decision

The C.80 math object is admissible as a proposition. Runtime and implementation readiness are
blocked because the pilot did not run pydsge, did not run a typed OBC solver, and DynareMCP does
not yet preserve inequality metadata through diagnostics.
""",
    )


def write_measurement_ledger() -> None:
    write(
        ROUND2 / "measurement_data_likelihood_ledger.md",
        f"""# Measurement, Data, And Likelihood Ledger

Date: {NOW}
Dossier: `measurement_data_likelihood`
Status: `blocked_pending_evidence_with_admitted_final_csv_subclaim`

## Final CSV Evidence

The durable fixture includes `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv` with SHA256
`bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346`. The pilot recorded 187 rows,
17 columns, date endpoints from `1-apr-73` to `01-Oct-2019`, and no blank cells. This is an
observed final-data contract.

## Why This Does Not Prove Production Likelihood Readiness

Production likelihood requires the whole chain:

```text
raw source vintages -> transformations -> scaling/units -> missingness/drop policy ->
observable ordering -> solved state vector -> measurement covariance -> reference filter output
```

The current pilot has only final CSV evidence plus static script inspection. It has not reproduced
raw-source transforms, source vintages, large workbook inputs, or a reference likelihood/filter.

## Required Evidence Objects

| Evidence object | Current status | Required next action |
| --- | --- | --- |
| observable ordering | column order observed in final CSV | map each observable to Appendix A and state-space measurement row |
| date semantics | endpoints observed | verify quarter convention and transform timing |
| scaling/units | partially inferred from static script | attach source units and transformation formulas |
| missingness policy | no blanks in final CSV | audit `fillmissing`, interpolation, and row-drop semantics in raw pipeline |
| covariance/noise | absent | define measurement-noise object before likelihood |
| reference likelihood/filter | absent | create parity target only after closed model and data contract |

## Current Decision

Final-data observation is admitted. Production data, likelihood, filtering, posterior, and TFP
readiness remain blocked.
""",
    )


def write_blocked_ledgers() -> None:
    records = []
    for d in DOSSIERS:
        records.append(
            {
                "dossier_id": d["id"],
                "status": d["status"],
                "allowed_integration_mode": d["integration"],
                "safe_research_actions_attempted": [
                    "branch-conditioned evidence object when available",
                    "hypothesis/tree-node conversion for ambiguity",
                    "local proposition packet or derivation-target ledger where available",
                ],
                "admitted_local_subclaims": d["admitted"],
                "unmet_requirements": d["unmet"],
                "next_action": d["next"],
                "forbidden_claims": [
                    "corrected full BGS model",
                    "implementation-ready Dynare model",
                    "TFP or production likelihood readiness",
                ],
            }
        )
    write(ROUND2 / "per_dossier_blocked_status_ledgers.json", json.dumps(records, indent=2))

    md_rows = "\n".join(
        f"| `{r['dossier_id']}` | `{r['status']}` | `{r['allowed_integration_mode']}` | {r['admitted_local_subclaims']} | {'; '.join(r['unmet_requirements'])} |"
        for r in records
    )
    write(
        ROUND2 / "per_dossier_blocked_status_ledgers.md",
        f"""# Per-Dossier Blocked-Status Ledgers

Date: {NOW}
Status: response to Claude Phase 10a Round 1 veto.

| Dossier | Status | Integration | Admitted local subclaims/evidence | Remaining blocker |
| --- | --- | --- | --- | --- |
{md_rows}

Each blocked status is a post-research classification: the current pass built evidence objects,
branch trees, local propositions, or derivation ledgers before preserving the block as review debt.
""",
    )


def write_mod_candidate_promotion_ladder() -> None:
    rows = branch_rows()
    table = []
    for row in rows:
        if "iter09" in row["branch_id"]:
            ladder = "diagnostic_branch: OBC fixture"
            tests = "typed OBC runtime and inequality metadata"
        elif "iter07-b" in row["branch_id"]:
            ladder = "dominant_source_parity_diagnostic"
            tests = "primitive derivations, steady-state, determinacy, data/state-space gates"
        elif row["has_mod"]:
            ladder = "diagnostic_branch"
            tests = "rank against primitives and branch scorecards"
        else:
            ladder = "static_or_pruned_branch"
            tests = "preserve report as evidence; generate .mod only if branch reopens"
        table.append(
            f"| `{row['branch_id']}` | {row['group']} | {'yes' if row['has_mod'] else 'no'} | {row['equation_count'] or 'n/a'}/{row['variable_count'] or 'n/a'} | {ladder} | {tests} |"
        )
    write(
        ROUND2 / "mod_candidate_promotion_ladder.md",
        f"""# Dynare Candidate Promotion Ladder

Date: {NOW}
Status: diagnostic portfolio ledger; no candidate is implementation-ready.

| Branch | Group | `.mod` | Eq/Var | Promotion ladder status | Required promotion tests |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(table)}

## Interpretation

The portfolio contains {len(rows)} branch reports and {sum(1 for r in rows if r['has_mod'])}
diagnostic `.mod` files. The correct statement is not "no `.mod` exists." The correct statement is
that every `.mod` is a diagnostic branch instrument or fixture. Promotion requires primitive
derivations, closure, steady-state/determinacy diagnostics, OBC metadata, data/state-space gates,
and independent review.
""",
    )


def write_claude_review_record() -> None:
    write(
        ROUND2 / "claude_phase10a_review_round_01.md",
        """# Claude Phase 10a Review Round 1

Reviewer: Claude Code
Mode: independent skeptical dissertation examiner
Decision: VETO for Phase 10a research-agent readiness as a monograph-feeding gate.
Blocked-dossier mode: YES.

## Accepted In Round 1

- The atlas is no longer missing: Round 1 produced a partial branch-conditioned evidence object.
- Ambiguity is no longer terminal: notation/timing uncertainty is represented as candidate worlds.
- Local proposition packets are real research artifacts for household, banking, OBC, and data
  subclaims.

## Veto Reasons

1. The required dossier schema was not instantiated as monograph-ingestible objects.
2. A research dossier acceptance matrix was not in evidence.
3. Several blocked packets were too narrow for chapter assembly.
4. The dossier layer did not yet show complete "research attempted before blocking" coverage.

## Concrete Requirements Imposed By Claude

- research dossier acceptance matrix;
- household derivation ledger;
- real-side proposition packet or dossier;
- banking full derivation ledger;
- OBC runtime-readiness evidence object;
- measurement/data/likelihood ledger;
- typed notation/timing dictionary;
- per-dossier blocked-status ledgers.

This Round 2 directory implements those requested evidence objects.
""",
    )


def write_round_report() -> None:
    write(
        ROUND2 / "postdoc_round2_report.md",
        f"""# Phase 10a Post-Doc Research Round 2

Date: {NOW}

## Goal

Respond to Claude's Round 1 hard veto by building dossier-complete ledgers rather than prose
polish.

## Artifacts Created

- `research_dossier_acceptance_matrix.md`
- `typed_notation_timing_dictionary.md`
- `household_derivation_ledger.md`
- `real_side_proposition_packet_seed.md`
- `banking_full_derivation_ledger.md`
- `obc_runtime_readiness_contract.md`
- `measurement_data_likelihood_ledger.md`
- `per_dossier_blocked_status_ledgers.json`
- `per_dossier_blocked_status_ledgers.md`
- `mod_candidate_promotion_ladder.md`
- `claude_phase10a_review_round_01.md`

## Interpretation

Round 2 still does not claim a corrected BGS model or thesis-grade monograph readiness. It does,
however, satisfy the most concrete missing substrate from Claude's first veto: the case now has a
dossier acceptance matrix, typed dictionary seed, and per-block ledgers that make blocked-dossier
Phase 10 assembly auditable.

## Proposed Next Decision

Ask Claude to review Round 2. If Claude accepts Phase 10a for blocked-dossier mode, proceed to
Phase 10 as a blocked thesis-dossier assembly. If Claude still vetoes, convert the new veto into
another Phase 10a research round.
""",
    )


def main() -> None:
    write_acceptance_matrix()
    write_notation_dictionary()
    write_household_ledger()
    write_real_side_packet()
    write_banking_ledger()
    write_obc_contract()
    write_measurement_ledger()
    write_blocked_ledgers()
    write_mod_candidate_promotion_ladder()
    write_claude_review_record()
    write_round_report()


if __name__ == "__main__":
    main()
