#!/usr/bin/env python3
"""Build a reviewable disposition ledger from the bounded Maliar campaigns."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29"
CAMPAIGNS = CORPUS / "02_citation_closure/campaigns"
OUT = CORPUS / "02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.jsonl"
SUMMARY = CORPUS / "02_citation_closure/exhaustive_source_disposition_summary_2026_07_30.md"
READABLE = CORPUS / "02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.md"
SEED_METADATA = CORPUS / "00_seed_papers/maliar2021_crossref.json"
CITING_WORKS = CORPUS / "02_citation_closure/source_attempts/maliar2021_openalex_citing_works_20260730.json"


CORE_PATTERNS = (
    r"deep learning for solving dynamic economic models",
    r"maliar.*winant",
)
DIRECT_PATTERNS = (
    r"deep equilibrium nets?",
    r"deep[- ]?ham",
    r"neural network learning for nonlinear economies",
    r"machine learning projection method for macro",
    r"deep[- ]macrofin",
    r"neural networks searching equilibrium for a dynamic economic model",
    r"sequential solution for dsge models",
    r"neural solution.*dynamic economic",
    r"deep learning for solving and estimating dynamic",
    r"deep learning in the sequence space",
    r"deep learning.*parameterized expectations",
    r"stochastic parameterized expectations algorithm",
    r"scalable global solution techniques.*dynare",
    r"high-dimensional dynamic stochastic model representation",
    r"economics-inspired neural networks",
    r"artificial neural networks to solve dynamic programming problems",
    r"deep learning classification: modeling discrete labor choice",
)
IMPROVEMENT_PATTERNS = (
    r"smolyak method for solving dynamic economic models",
    r"sparse grids for dynamic economic models",
    r"numerically stable.*stochastic simulation.*dynamic economic",
    r"occasionally binding constraints",
    r"bias-corrected monte carlo operator",
    r"low-discrepancy sampling.*dynamic programming",
    r"stabilizing homotopies",
    r"automatic differentiation",
    r"taylor projection",
    r"parameterized expectations algorithm",
    r"merging simulation and projection",
    r"model reduction",
    r"set transformer",
    r"tensor-train approximation.*economic models",
)
EVALUATION_PATTERNS = (
    r"lower bounds on approximation errors.*dynamic economic",
    r"comparing solution methods for dynamic equilibrium",
    r"comparison of solutions to the incomplete markets model",
    r"solution and estimation methods for dsge models",
    r"numerical methods for large scale dynamic economic models",
    r"numerical solution of dynamic economic models",
)
DOWNSTREAM_PATTERNS = (
    r"estimating nonlinear heterogeneous agents models with neural networks",
    r"differentiable particle filter",
    r"pseudo-marginal hamiltonian monte carlo",
    r"neural likelihood",
    r"deep structural estimation",
)
BACKGROUND_PATTERNS = (
    r"numerical methods in economics",
    r"economic dynamics: theory and computation",
    r"deep learning$",
    r"perceptron",
    r"krusell.*smith",
    r"income and wealth heterogeneity in the macroeconomy",
    r"endogenous grid",
    r"envelope condition method",
    r"solving dynamic general equilibrium models using a second-order",
    r"solving stochastic equilibrium models with the extended path",
)

SEED_REFERENCE_DISPOSITIONS = {
    1: ("IMPROVEMENT_EVIDENCE", "Extended-path predecessor for stochastic dynamic-model solution."),
    2: ("BACKGROUND_ONLY", "Heterogeneous-agent application context; not a solver-method contribution."),
    3: ("DIRECT_COMPARATOR", "Envelope-condition solution method provides a direct dynamic-programming comparator."),
    4: ("EVALUATION_STANDARD", "Canonical comparison of dynamic-equilibrium solution methods."),
    5: ("DIRECT_COMPARATOR", "Closest neural equilibrium-residual comparator."),
    6: ("DIRECT_COMPARATOR", "High-dimensional heterogeneous-agent perturbation comparator."),
    7: ("DIRECT_COMPARATOR", "Endogenous-grid dynamic-programming comparator."),
    8: ("IMPROVEMENT_EVIDENCE", "Antithetic-variates source for a variance-reduction mechanism, conditional on target preservation."),
    9: ("IRRELEVANT_TO_SURVEY", "Programming-language comparison does not establish a solver mechanism or improvement."),
    10: ("BACKGROUND_ONLY", "Foundational heterogeneous-agent solution context."),
    11: ("EVALUATION_STANDARD", "Cross-method accuracy comparison for the incomplete-markets benchmark."),
    12: ("DIRECT_COMPARATOR", "Parameterized-expectations predecessor for Euler-equation solution."),
    13: ("DIRECT_COMPARATOR", "Continuous-time machine-learning solution route; relevant as a distinct model class."),
    14: ("DIRECT_COMPARATOR", "Early neural parameterized-expectations application."),
    15: ("BACKGROUND_ONLY", "Economic application motivating high-dimensional wealth-distribution solution."),
    16: ("BACKGROUND_ONLY", "General deep-learning prerequisite, not economic-solver evidence."),
    17: ("BACKGROUND_ONLY", "Application using the method; not independent improvement evidence."),
    18: ("IMPROVEMENT_EVIDENCE", "Mathematical source for Fischer--Burmeister complementarity handling."),
    19: ("DIRECT_COMPARATOR", "Reinforcement-learning solution of an incomplete-markets model."),
    20: ("DIRECT_COMPARATOR", "Canonical projection-method comparator."),
    21: ("BACKGROUND_ONLY", "General numerical-method textbook prerequisite."),
    22: ("EVALUATION_STANDARD", "Simulation/integration accuracy and numerical-stability standard."),
    23: ("EVALUATION_STANDARD", "Lower-bound accuracy standard for numerical dynamic-model solutions."),
    24: ("BACKGROUND_ONLY", "Benchmark economic model, not a numerical-method improvement."),
    25: ("DIRECT_COMPARATOR", "Deep-learning application to a nonlinear lower-bound model."),
    26: ("DIRECT_COMPARATOR", "Parameterized-expectations implementation predecessor."),
    27: ("DIRECT_COMPARATOR", "Envelope-condition versus endogenous-grid comparison."),
    28: ("IMPROVEMENT_EVIDENCE", "Simulation-projection and adaptive-domain predecessor."),
    29: ("IMPROVEMENT_EVIDENCE", "Constraint/regime classification extension of the source method."),
    30: ("BACKGROUND_ONLY", "Large-scale numerical-method survey and prerequisite."),
    31: ("BACKGROUND_ONLY", "Krusell--Smith implementation context."),
    32: ("IMPROVEMENT_EVIDENCE", "Distributional model-reduction comparator."),
    33: ("BACKGROUND_ONLY", "Historical neural-network foundation; no dynamic-economic solver mechanism."),
    34: ("BACKGROUND_ONLY", "Dynamic-programming numerical-method prerequisite."),
    35: ("BACKGROUND_ONLY", "General survey of dynamic-economic numerical solution."),
    36: ("IRRELEVANT_TO_SURVEY", "Simulated-VAR estimation is a different inference target and does not inform the residual solver here."),
    37: ("BACKGROUND_ONLY", "Dynamic-programming and computation textbook prerequisite."),
    38: ("DIRECT_COMPARATOR", "Machine-learning projection comparator for macro-finance models."),
    39: ("DOWNSTREAM_CONTEXT_ONLY", "Connects heterogeneous-agent solution to estimation but does not test the Maliar residual method."),
}


# These overrides are source-review results, not title-keyword guesses.  Version
# duplicates stay visible so the ledger preserves every provider observation.
MANUAL_OVERRIDES = {
    "doi:10.1016/j.jmoneco.2021.07.004": {
        "survey_disposition": "CORE_METHOD",
        "disposition_reason": "Published source that defines the residual-learning framework and AiO operator under review.",
        "technical_claim_support": True,
        "review_basis": "published_full_text_technical_read",
        "local_source": "/home/chakwong/python/MathDevMCP/docs/Deep learning for solving dynamic economic models Maliar(21).pdf",
    },
    "doi:10.1111/iere.12575": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Direct neural equilibrium-residual solver; technical claims use the inspected author working paper with an explicit journal-version boundary.",
        "technical_claim_support": True,
        "review_basis": "author_working_paper_and_repository_technical_read_journal_version_boundary",
    },
    "doi:10.2139/ssrn.3393482": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Working-paper identity for Deep Equilibrium Nets; retained as the technically inspected version behind the journal-version boundary.",
        "technical_claim_support": True,
        "review_basis": "author_working_paper_full_text_technical_read",
    },
    "seed_reference:05:deep equilibrium nets": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Seed-bibliography observation of Deep Equilibrium Nets; the journal and inspected working-paper identities are retained separately.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "doi:10.21033/wp-2022-19": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Technically inspected working-paper version of a machine-learning projection solver for macro-finance equilibrium models.",
        "technical_claim_support": True,
        "review_basis": "working_paper_full_text_technical_read",
    },
    "doi:10.3982/qe1403": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Published version of the machine-learning projection paper; positive technical claims are anchored to the inspected working-paper version.",
        "technical_claim_support": False,
        "review_basis": "published_version_not_separately_technical_read",
    },
    "doi:10.2139/ssrn.4119888": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "SSRN version of the machine-learning projection paper; the inspected Federal Reserve working paper is the retained technical source.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "doi:10.2139/ssrn.3209934": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Earlier title/version observation of the machine-learning projection work; later inspected and published identities are retained.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "seed_reference:38:machine learning projection methods for macro-finance models": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Seed-bibliography observation of the machine-learning projection work; the inspected working-paper identity is retained.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "doi:10.48550/arxiv.2112.14377": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Technically inspected DeepHAM version; learns permutation-invariant generalized moments for heterogeneous-agent state reduction.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read",
    },
    "doi:10.2139/ssrn.3990409": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "DeepHAM working-paper identity; technical claims use the inspected arXiv version of the same work.",
        "technical_claim_support": True,
        "review_basis": "arxiv_version_full_text_technical_read",
    },
    "doi:10.3982/qe2190": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Published DeepHAM version; retained as a version observation, while technical claims use the inspected preprint with a version boundary.",
        "technical_claim_support": False,
        "review_basis": "published_version_not_separately_technical_read",
    },
    "doi:10.48550/arxiv.2202.06555": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Technically inspected adaptive-sparse-grid and dimensional-decomposition representation for high-dimensional stochastic models.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read",
    },
    "doi:10.1137/21m1392231": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Published identity of the high-dimensional stochastic-representation paper; technical claims use the inspected arXiv version.",
        "technical_claim_support": False,
        "review_basis": "published_version_not_separately_technical_read",
    },
    "doi:10.2139/ssrn.3603294": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "SSRN identity of the high-dimensional stochastic-representation paper; technical claims use the inspected arXiv version.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "doi:10.48550/arxiv.2408.10368": {
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Technically inspected continuous-time equilibrium neural network with equation-informed and architecture-level constraints.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read",
    },
    "doi:10.2139/ssrn.4386477": {
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Technically inspected homotopy and market-clearing-layer mechanisms for stabilizing neural equilibrium training.",
        "technical_claim_support": True,
        "review_basis": "public_preprint_full_text_technical_read",
    },
    "doi:10.2139/ssrn.4476122": {
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Technically inspected bias-corrected Monte Carlo operator that generalizes AiO through off-diagonal shock-pair products.",
        "technical_claim_support": True,
        "review_basis": "working_paper_full_text_technical_read",
        "local_source": "/home/chakwong/python/dsge_hmc/docs/ssrn-4476122.pdf",
    },
    "doi:10.1016/j.jedc.2024.104853": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Published identity of the bias-corrected Monte Carlo paper; technical claims use the inspected working paper with a version boundary.",
        "technical_claim_support": False,
        "review_basis": "published_version_not_separately_technical_read",
    },
    "doi:10.3982/qe14": {
        "survey_disposition": "EVALUATION_STANDARD",
        "disposition_reason": "Technically inspected source on integration error, numerical stability, and fresh residual evaluation for dynamic models.",
        "technical_claim_support": True,
        "review_basis": "published_full_text_technical_read",
    },
    "doi:10.3982/ecta12791": {
        "survey_disposition": "BLOCKED_UNAVAILABLE",
        "disposition_reason": "Potentially decisive lower-bound accuracy standard, but the main article was not lawfully retrieved; the local file bearing its intended name is a different paper.",
        "technical_claim_support": False,
        "review_basis": "exact_identity_verified_main_article_full_text_blocked",
    },
    "doi:10.3982/qe740": {
        "survey_disposition": "DOWNSTREAM_CONTEXT_ONLY",
        "disposition_reason": "Technically inspected solution-and-estimation method; informs downstream validation but does not directly improve the Maliar residual solver.",
        "technical_claim_support": True,
        "review_basis": "published_full_text_technical_read",
    },
    "doi:10.21033/wp-2022-26": {
        "survey_disposition": "DOWNSTREAM_CONTEXT_ONLY",
        "disposition_reason": "Technically inspected parameter-conditioned neural solution and learned-likelihood method; solver ideas are conditional and estimation claims remain downstream.",
        "technical_claim_support": True,
        "review_basis": "working_paper_full_text_technical_read",
    },
    "doi:10.2139/ssrn.4138711": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "SSRN version of Kase--Melosi--Rottner; the inspected Federal Reserve working paper is retained.",
        "technical_claim_support": False,
        "review_basis": "version_duplicate_resolved",
    },
    "doi:10.1016/j.jmoneco.2024.103723": {
        "survey_disposition": "IRRELEVANT_TO_SURVEY",
        "disposition_reason": "Studies economic agents learning expectations and equilibrium selection, not a researcher computing policy functions or reducing residual-solver error.",
        "technical_claim_support": False,
        "review_basis": "full_text_scope_review",
    },
    "doi:10.3386/w32807": {
        "survey_disposition": "DUPLICATE_OR_SUPERSEDED",
        "disposition_reason": "Working-paper version of the agent-learning paper; it is outside the numerical-solver target for the same reason as the journal version.",
        "technical_claim_support": False,
        "review_basis": "full_text_scope_review_version_duplicate",
    },
    "doi:10.2139/ssrn.6835726": {
        "survey_disposition": "BLOCKED_UNAVAILABLE",
        "disposition_reason": "Metadata nominates a sequential neural DSGE solver, but SSRN returned HTTP 403 and equations, objective, diagnostics, and appendices were not inspected.",
        "technical_claim_support": False,
        "review_basis": "multi_provider_identity_verified_full_text_blocked",
    },
    "doi:10.2139/ssrn.6758340": {
        "survey_disposition": "BLOCKED_UNAVAILABLE",
        "disposition_reason": "Potentially relevant solver-and-estimation tutorial, but only metadata and abstract were available after SSRN HTTP 403.",
        "technical_claim_support": False,
        "review_basis": "multi_provider_identity_verified_full_text_blocked",
    },
}


SUPPLEMENTAL_TECHNICAL_ROWS = [
    {
        "paper_id": "doi:10.48550/arxiv.2112.14377",
        "title": "DeepHAM: A Global Solution Method for Heterogeneous Agent Models with Aggregate Shocks",
        "authors": ["Jiequn Han", "Yucheng Yang", "Weinan E"],
        "year": 2021,
        "identifiers": {"arxiv": ["2112.14377"], "doi": ["10.48550/arxiv.2112.14377"]},
        "identity_status": "resolved",
        "observations": [{"campaign": "depth_2_mechanism_closure", "campaign_disposition": "TECHNICAL_SOURCE", "providers": ["arxiv"], "source_urls": ["https://arxiv.org/abs/2112.14377"]}],
        "survey_disposition": "DIRECT_COMPARATOR",
        "disposition_reason": "Technically inspected DeepHAM version; learns permutation-invariant generalized moments for heterogeneous-agent state reduction.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read",
    },
    {
        "paper_id": "doi:10.48550/arxiv.1709.06181",
        "title": "On Nesting Monte Carlo Estimators",
        "authors": ["Tom Rainforth", "Robert Cornish", "Hongseok Yang", "Andrew Warrington", "Frank Wood"],
        "year": 2018,
        "identifiers": {"arxiv": ["1709.06181"], "doi": ["10.48550/arxiv.1709.06181"]},
        "identity_status": "resolved",
        "observations": [{"campaign": "depth_2_equation_closure", "campaign_disposition": "TECHNICAL_SOURCE", "providers": ["arxiv"], "source_urls": ["https://arxiv.org/abs/1709.06181"]}],
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Technically inspected nested-Monte-Carlo analysis; supports product-of-expectations rearrangement when the algebra and independence conditions hold.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read",
    },
    {
        "paper_id": "doi:10.48550/arxiv.1706.04859",
        "title": "Sobolev Training for Neural Networks",
        "authors": ["Wojciech Marian Czarnecki", "Simon Osindero", "Max Jaderberg", "Grzegorz Swirszcz", "Razvan Pascanu"],
        "year": 2017,
        "identifiers": {"arxiv": ["1706.04859"], "doi": ["10.48550/arxiv.1706.04859"]},
        "identity_status": "resolved",
        "observations": [{"campaign": "depth_2_mechanism_closure", "campaign_disposition": "TECHNICAL_SOURCE", "providers": ["arxiv"], "source_urls": ["https://arxiv.org/abs/1706.04859"]}],
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Cross-domain derivative-supervision mechanism; relevant only when correct target derivatives are independently available.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read_conditional_cross_domain",
    },
    {
        "paper_id": "doi:10.48550/arxiv.1711.02257",
        "title": "GradNorm: Gradient Normalization for Adaptive Loss Balancing in Deep Multitask Networks",
        "authors": ["Zhao Chen", "Vijay Badrinarayanan", "Chen-Yu Lee", "Andrew Rabinovich"],
        "year": 2018,
        "identifiers": {"arxiv": ["1711.02257"], "doi": ["10.48550/arxiv.1711.02257"]},
        "identity_status": "resolved",
        "observations": [{"campaign": "depth_2_mechanism_closure", "campaign_disposition": "TECHNICAL_SOURCE", "providers": ["arxiv"], "source_urls": ["https://arxiv.org/abs/1711.02257"]}],
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Cross-domain adaptive task-weighting mechanism; does not establish that equation losses are economically commensurable or that solver accuracy improves.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read_conditional_cross_domain",
    },
    {
        "paper_id": "doi:10.48550/arxiv.2001.06782",
        "title": "Gradient Surgery for Multi-Task Learning",
        "authors": ["Tianhe Yu", "Saurabh Kumar", "Abhishek Gupta", "Sergey Levine", "Karol Hausman", "Chelsea Finn"],
        "year": 2020,
        "identifiers": {"arxiv": ["2001.06782"], "doi": ["10.48550/arxiv.2001.06782"]},
        "identity_status": "resolved",
        "observations": [{"campaign": "depth_2_mechanism_closure", "campaign_disposition": "TECHNICAL_SOURCE", "providers": ["arxiv"], "source_urls": ["https://arxiv.org/abs/2001.06782"]}],
        "survey_disposition": "IMPROVEMENT_EVIDENCE",
        "disposition_reason": "Cross-domain conflicting-gradient mechanism; conditional nomination only because projecting gradients changes the optimization path and may trade off economic equations.",
        "technical_claim_support": True,
        "review_basis": "arxiv_full_text_technical_read_conditional_cross_domain",
    },
    {
        "paper_id": "local_identity_mismatch:lower_bounds_approximation_errors_w22953.pdf",
        "title": "How Destructive is Innovation? [misfiled as lower-bounds paper]",
        "authors": ["Daniel Garcia-Macia", "Chang-Tai Hsieh", "Peter J. Klenow"],
        "year": 2016,
        "identifiers": {"nber": ["w22953"]},
        "identity_status": "local_file_mismatch",
        "observations": [{"campaign": "exact_source_retrieval", "campaign_disposition": "IDENTITY_MISMATCH", "providers": ["nber"], "source_urls": ["https://www.nber.org/papers/w22953"]}],
        "survey_disposition": "UNRESOLVED_IDENTITY",
        "disposition_reason": "The downloaded file is an unrelated innovation paper, not Judd et al. (2017); it is quarantined and cannot support the requested accuracy claim.",
        "technical_claim_support": False,
        "review_basis": "pdf_title_author_and_content_identity_mismatch",
        "local_source": "02_citation_closure/source_attempts/lower_bounds_approximation_errors_w22953.pdf",
    },
]

ECONOMIC_SIGNAL = re.compile(
    r"economic|economy|economies|macro|dsge|heterogeneous agent|dynamic programming|"
    r"bellman|euler|krusell|policy function|equilibrium model|asset pricing|"
    r"consumption|savings|monetary|fiscal|labor market",
    re.I,
)
OBVIOUS_OTHER_DOMAIN = re.compile(
    r"fluid|traffic|seismic|epidem|vaccin|schr.dinger|thermal|optical|geoscience|"
    r"lightning|beam|soil|turbulence|weather|wind turbine|manufactur|bioprocess|"
    r"solar tracking|electricity theft|smartgrid|medicine|forestry|option pricing|"
    r"queue|nuclear|brownian motion|epidemiology|remote sensing|connectome|"
    r"classification without discrimination|wine and art|creative industries",
    re.I,
)


def matches(patterns: tuple[str, ...], text: str) -> bool:
    return any(re.search(pattern, text, re.I) for pattern in patterns)


def classify(row: dict) -> tuple[str, str, str]:
    title = (row.get("title") or "").strip()
    abstract = (row.get("abstract") or "").strip()
    text = f"{title}\n{abstract}"
    if row.get("identity_status") != "resolved" or row.get("disposition") == "BLOCKED_IDENTITY_CONFLICT":
        return (
            "UNRESOLVED_IDENTITY",
            "Provider records conflict on a stable scholarly identity; no technical inference is allowed.",
            "identity_review_required",
        )
    if matches(CORE_PATTERNS, title):
        return "CORE_METHOD", "Directly identifies the Maliar--Maliar--Winant method or source.", "technical_reading_required"
    if matches(DIRECT_PATTERNS, title):
        return "DIRECT_COMPARATOR", "Addresses a neural or closely related global solution method for dynamic economic models.", "technical_reading_required"
    if matches(IMPROVEMENT_PATTERNS, title):
        return "IMPROVEMENT_EVIDENCE", "Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement.", "technical_triage_required"
    if matches(EVALUATION_PATTERNS, title):
        return "EVALUATION_STANDARD", "Potentially supplies an independent numerical-solution comparison or accuracy standard.", "technical_triage_required"
    if matches(DOWNSTREAM_PATTERNS, title):
        return "DOWNSTREAM_CONTEXT_ONLY", "Bears on later estimation or inference use, not directly on Maliar solver quality.", "technical_triage_required"
    if matches(BACKGROUND_PATTERNS, title):
        return "BACKGROUND_ONLY", "Provides a prerequisite model or numerical-method background but does not discriminate among proposed improvements.", "background_no_priority_read"
    if OBVIOUS_OTHER_DOMAIN.search(text) and not ECONOMIC_SIGNAL.search(title):
        return "IRRELEVANT_TO_SURVEY", "Shares generic neural, dynamic, equilibrium, Monte Carlo, or accuracy vocabulary but studies a different scientific domain and target.", "no_further_action"
    if not ECONOMIC_SIGNAL.search(text):
        return "IRRELEVANT_TO_SURVEY", "No inspected metadata mechanism links the work to solving or validating dynamic economic models.", "no_further_action"
    if re.search(r"forecast|prediction|predicting", title, re.I) and not re.search(r"policy function|solution", text, re.I):
        return "IRRELEVANT_TO_SURVEY", "Studies empirical forecasting rather than structural dynamic-model solution or validation.", "no_further_action"
    return "BACKGROUND_ONLY", "Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role.", "manual_relevance_review"


def campaign_rows() -> tuple[dict[str, dict], list[str]]:
    merged: dict[str, dict] = {}
    files = sorted(CAMPAIGNS.glob("*/seed_report.json"))
    for path in files:
        report = json.loads(path.read_text(encoding="utf-8"))
        campaign = path.parent.name
        for row in report.get("candidates", []):
            paper_id = row.get("paper_id")
            if not paper_id:
                continue
            current = merged.get(paper_id)
            observation = {
                "campaign": campaign,
                "campaign_disposition": row.get("disposition"),
                "providers": row.get("providers", []),
                "source_urls": row.get("source_urls", []),
            }
            if current is None:
                current = {
                    "paper_id": paper_id,
                    "title": row.get("title"),
                    "authors": row.get("authors", []),
                    "year": row.get("year"),
                    "identifiers": row.get("identifiers", {}),
                    "identity_status": row.get("identity_status"),
                    "abstract": row.get("abstract"),
                    "observations": [],
                }
                merged[paper_id] = current
            elif not current.get("abstract") and row.get("abstract"):
                current["abstract"] = row["abstract"]
            current["observations"].append(observation)
            if row.get("disposition") == "BLOCKED_IDENTITY_CONFLICT":
                current["identity_status"] = "conflict"
    return merged, [str(path.relative_to(ROOT)) for path in files]


def add_seed_references(merged: dict[str, dict]) -> None:
    message = json.loads(SEED_METADATA.read_text(encoding="utf-8"))["message"]
    for index, reference in enumerate(message["reference"], start=1):
        title = reference.get("article-title") or reference.get("series-title") or "Untitled seed reference"
        doi = reference.get("DOI")
        paper_id = f"doi:{doi.casefold()}" if doi else f"seed_reference:{index:02d}:{title.casefold()}"
        disposition, reason = SEED_REFERENCE_DISPOSITIONS[index]
        row = merged.setdefault(paper_id, {
            "paper_id": paper_id,
            "title": title,
            "authors": [reference["author"]] if reference.get("author") else [],
            "year": int(reference["year"]) if str(reference.get("year", "")).isdigit() else None,
            "identifiers": {"doi": [doi.casefold()] if doi else []},
            "identity_status": "resolved",
            "abstract": None,
            "observations": [],
        })
        row["observations"].append({
            "campaign": "maliar2021_complete_seed_bibliography",
            "campaign_disposition": "SEED_REFERENCE",
            "providers": ["crossref_seed_record"],
            "source_urls": [f"https://doi.org/{doi}"] if doi else [],
        })
        row["seed_reference_index"] = index
        row["seed_reference_disposition"] = disposition
        row["seed_reference_reason"] = reason


def add_citing_works(merged: dict[str, dict]) -> None:
    data = json.loads(CITING_WORKS.read_text(encoding="utf-8"))
    for work in data["results"]:
        doi_url = work.get("doi")
        doi = doi_url.removeprefix("https://doi.org/").casefold() if doi_url else None
        openalex_id = (work.get("id") or "").rsplit("/", 1)[-1].casefold()
        paper_id = f"doi:{doi}" if doi else f"openalex:{openalex_id}"
        authors = [
            item.get("author", {}).get("display_name")
            for item in work.get("authorships", [])
            if item.get("author", {}).get("display_name")
        ]
        row = merged.setdefault(paper_id, {
            "paper_id": paper_id,
            "title": work.get("display_name"),
            "authors": authors,
            "year": work.get("publication_year"),
            "identifiers": {"doi": [doi] if doi else [], "openalex": [openalex_id]},
            "identity_status": "resolved",
            "abstract": None,
            "observations": [],
        })
        row["observations"].append({
            "campaign": "maliar2021_openalex_citing_works_20260730",
            "campaign_disposition": "CITING_WORK",
            "providers": ["openalex"],
            "source_urls": [value for value in (doi_url, work.get("id")) if value],
        })
        row["cites_maliar2021"] = True
        row["open_access_metadata"] = work.get("open_access")


def merge_rows() -> tuple[list[dict], list[str]]:
    merged, files = campaign_rows()
    add_seed_references(merged)
    add_citing_works(merged)
    output = []
    for row in merged.values():
        disposition, reason, action = classify(row)
        if row.get("seed_reference_disposition"):
            disposition = row["seed_reference_disposition"]
            reason = row["seed_reference_reason"]
            action = (
                "technical_reading_required"
                if disposition in {"CORE_METHOD", "DIRECT_COMPARATOR", "IMPROVEMENT_EVIDENCE", "EVALUATION_STANDARD"}
                else "manual_relevance_review" if disposition == "DOWNSTREAM_CONTEXT_ONLY" else "no_further_action"
            )
        row["survey_disposition"] = disposition
        row["disposition_reason"] = reason
        row["next_action"] = action
        row["technical_claim_support"] = False
        row["review_basis"] = "metadata_triage_pending_source_review"
        if row["paper_id"] in MANUAL_OVERRIDES:
            row.update(MANUAL_OVERRIDES[row["paper_id"]])
            row["next_action"] = (
                "technical_source_retained"
                if row["technical_claim_support"]
                else "access_or_version_boundary_recorded"
                if row["survey_disposition"] in {"BLOCKED_UNAVAILABLE", "DUPLICATE_OR_SUPERSEDED", "UNRESOLVED_IDENTITY"}
                else "no_further_action"
            )
        output.append(row)
    known = {row["paper_id"] for row in output}
    for supplemental in SUPPLEMENTAL_TECHNICAL_ROWS:
        if supplemental["paper_id"] in known:
            continue
        row = dict(supplemental)
        row["next_action"] = (
            "technical_source_retained" if row["technical_claim_support"] else "identity_quarantine"
        )
        output.append(row)
    output.sort(key=lambda row: (row["survey_disposition"], (row.get("title") or "").casefold(), row["paper_id"]))
    files.extend([
        str(SEED_METADATA.relative_to(ROOT)),
        str(CITING_WORKS.relative_to(ROOT)),
    ])
    return output, files


def markdown_cell(value: object) -> str:
    text = "" if value is None else str(value)
    return text.replace("|", "\\|").replace("\n", " ").strip()


def write_readable_ledger(rows: list[dict]) -> None:
    """Expose the complete seed/citing screens without pasting all campaign noise."""
    seed_rows = sorted(
        (row for row in rows if row.get("seed_reference_index") is not None),
        key=lambda row: row["seed_reference_index"],
    )
    citing_rows = sorted(
        (row for row in rows if row.get("cites_maliar2021")),
        key=lambda row: (row.get("year") or 0, (row.get("title") or "").casefold()),
    )
    technical_rows = sorted(
        (row for row in rows if row.get("technical_claim_support")),
        key=lambda row: ((row.get("title") or "").casefold(), row["paper_id"]),
    )
    blocked_rows = sorted(
        (
            row
            for row in rows
            if row["survey_disposition"] in {"BLOCKED_UNAVAILABLE", "UNRESOLVED_IDENTITY"}
        ),
        key=lambda row: ((row.get("title") or "").casefold(), row["paper_id"]),
    )

    lines = [
        "# Exhaustive Source Disposition Ledger",
        "",
        "Date: 2026-07-30",
        "",
        "Status: `BOUNDED_SCREENING_COMPLETE_TECHNICAL_USE_SOURCE_GATED`",
        "",
        "The JSONL file with the same stem is the row-level authority for all campaign records. This readable view prints every one of the seed paper's 39 references and every one of the 102 OpenAlex citing works. It also lists technically used and blocked/identity-conflict rows. The remaining broad-query records stay in JSONL because reproducing hundreds of generic or cross-domain metadata hits in prose would obscure rather than strengthen the survey.",
        "",
        "A disposition answers whether a source bears on the survey question. `technical_claim_support=true` separately records whether relevant method, equations, assumptions, evaluation, and appendices were inspected. Thus a source can be screened as a plausible comparator yet remain unusable for substantive prose.",
        "",
        "## Complete Seed Bibliography (39 Of 39)",
        "",
        "| Ref. | Year | Title | Disposition | Technical use | Reason |",
        "| ---: | ---: | --- | --- | --- | --- |",
    ]
    for row in seed_rows:
        lines.append(
            "| {index} | {year} | {title} | `{disposition}` | {technical} | {reason} |".format(
                index=row["seed_reference_index"],
                year=markdown_cell(row.get("year")),
                title=markdown_cell(row.get("title")),
                disposition=row["survey_disposition"],
                technical="yes" if row.get("technical_claim_support") else "no",
                reason=markdown_cell(row["disposition_reason"]),
            )
        )

    lines.extend([
        "",
        "## Complete OpenAlex Citing Set (102 Of 102)",
        "",
        "| No. | Year | Title | Disposition | Technical use | Reason |",
        "| ---: | ---: | --- | --- | --- | --- |",
    ])
    for index, row in enumerate(citing_rows, start=1):
        lines.append(
            "| {index} | {year} | {title} | `{disposition}` | {technical} | {reason} |".format(
                index=index,
                year=markdown_cell(row.get("year")),
                title=markdown_cell(row.get("title")),
                disposition=row["survey_disposition"],
                technical="yes" if row.get("technical_claim_support") else "no",
                reason=markdown_cell(row["disposition_reason"]),
            )
        )

    lines.extend([
        "",
        "## Sources Authorized For Technical Claims",
        "",
        "| Year | Title | Role | Review basis |",
        "| ---: | --- | --- | --- |",
    ])
    for row in technical_rows:
        lines.append(
            "| {year} | {title} | `{disposition}` | {basis} |".format(
                year=markdown_cell(row.get("year")),
                title=markdown_cell(row.get("title")),
                disposition=row["survey_disposition"],
                basis=markdown_cell(row.get("review_basis")),
            )
        )

    lines.extend([
        "",
        "## Blocked And Identity-Conflict Rows",
        "",
        "| Year | Title | Disposition | Exact blocker or mismatch |",
        "| ---: | --- | --- | --- |",
    ])
    for row in blocked_rows:
        lines.append(
            "| {year} | {title} | `{disposition}` | {reason} |".format(
                year=markdown_cell(row.get("year")),
                title=markdown_cell(row.get("title")),
                disposition=row["survey_disposition"],
                reason=markdown_cell(row["disposition_reason"]),
            )
        )

    lines.extend([
        "",
        "## Coverage Boundary",
        "",
        f"The machine ledger contains {len(rows)} unique identities/observations after adding depth-2 equation and mechanism sources. Every `IRRELEVANT_TO_SURVEY` row has a nonempty reason. Exhaustive coverage means complete screening of the declared campaign surface, not universal coverage of private, paywalled, unindexed, future, or Google Scholar-only literature.",
        "",
    ])
    READABLE.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    rows, files = merge_rows()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=True, sort_keys=True) + "\n")
    counts = Counter(row["survey_disposition"] for row in rows)
    review = [row for row in rows if row["next_action"] in {"technical_reading_required", "technical_triage_required", "manual_relevance_review", "identity_review_required"}]
    lines = [
        "# Exhaustive Source Disposition Summary",
        "",
        "Date: 2026-07-30",
        "",
        "Status: `BOUNDED_SCREENING_COMPLETE_TECHNICAL_USE_SOURCE_GATED`",
        "",
        "This summary accounts for every unique identity in the bounded ResearchAssistant campaign surface, every item in the seed paper's 39-reference bibliography, every work in the bounded OpenAlex citing set, and the depth-2 sources needed for equations or mechanisms. The JSONL ledger is the row-level authority. Metadata-screened roles are routing judgments only; substantive survey claims use rows with `technical_claim_support=true`.",
        "",
        f"- Campaign reports: {len(files)}",
        f"- Unique identities: {len(rows)}",
        f"- Rows requiring technical or identity review: {len(review)}",
        "",
        "## Disposition Counts",
        "",
        "| Disposition | Count |",
        "| --- | ---: |",
    ]
    for key in sorted(counts):
        lines.append(f"| `{key}` | {counts[key]} |")
    lines.extend([
        "",
        "## Interpretation",
        "",
        "`IRRELEVANT_TO_SURVEY` rows remain in the JSONL and readable Markdown ledgers with an explicit reason. `BACKGROUND_ONLY` rows remain visible but do not enter the report unless they provide a prerequisite that the reader needs. A positive metadata disposition does not authorize a technical claim unless `technical_claim_support=true`; inaccessible nominations are explicitly `BLOCKED_UNAVAILABLE` where material.",
        "",
        "Provider caps and Google Scholar's unsupported automated route remain coverage limitations. This ledger is exhaustive only for the recorded campaign surface.",
        "",
        "## Inputs",
        "",
    ])
    lines.extend(f"- `{path}`" for path in files)
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_readable_ledger(rows)
    print(json.dumps({"rows": len(rows), "counts": dict(sorted(counts.items())), "review_rows": len(review)}, indent=2))


if __name__ == "__main__":
    main()
