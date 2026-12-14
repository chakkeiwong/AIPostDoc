#!/usr/bin/env python3
"""Insert the reconciled BGS teaching visuals at exact TeX heading anchors."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


FAMILY_SPECS: dict[str, tuple[str, tuple[str, ...]]] = {
    "amplitude_axis": ("timeline", ("small accepted scale", "0.15-scale paths", "larger scales fail", "full amplitude untested")),
    "appendix_cards": ("cards", ("Appendix I: QE rule", "Appendix J: sample", "Appendix K: posterior", "Appendix L: economy")),
    "asset_journey": ("timeline", ("asset purchased", "bank finances it", "payoff arrives", "capacity changes")),
    "asset_payoff_clock": ("timeline", ("purchase at t", "rental or coupon", "resale at t+1", "funding repaid")),
    "author_replay": ("flow", ("stored draws", "states and shocks", "replay formula", "headline path")),
    "backward_induction": ("timeline", ("terminal condition", "last-period rule", "substitute backward", "today's choice")),
    "bad_return_steps": ("flow", ("level payoff", "net-worth return", "linear sign", "economic response")),
    "bank_balance_capacity": ("layer", ("capital claims", "long bonds", "deposits + net worth", "diversion-weighted capacity")),
    "bank_exit_branch": ("tree", ("future bank net worth", "exit: household payout", "continue: internal funds", "franchise value if constrained")),
    "bank_value_recursion": ("cycle", ("portfolio today", "payoffs tomorrow", "bank net worth", "continuation value")),
    "belief_updates": ("flow", ("prior interpretation", "new evidence", "alternative removed", "revised interpretation")),
    "bond_linearization": ("timeline", ("price paid", "coupon", "continuation price", "linear return signs")),
    "bond_yield_bridge": ("flow", ("cash-flow payoff", "required return", "bond price", "reported yield")),
    "break_map": ("cards", ("capital timing", "bank valuation", "units and closure", "numerical object")),
    "budget_flow": ("flow", ("income and payoffs", "one budget constraint", "shadow value", "asset choices")),
    "candidate_construction": ("tree", ("source ambiguity", "complete reading A", "complete reading B", "downstream receivers")),
    "candidate_propagation": ("flow", ("disputed row", "level meaning", "linear receivers", "data and counterfactual")),
    "candidate_tree": ("tree", ("candidate economy", "discount sign", "entrant base", "shock scale")),
    "circular_flow": ("cycle", ("household goods and labor", "firm output and wages", "bank deposits and assets", "central-bank liabilities")),
    "capacity_surface": ("capacity", ("bank net worth", "asset mix", "liquidity", "carrying capacity")),
    "capital_clock": ("timeline", ("investment at t", "installation", "capital at t+1", "services and payoff")),
    "closure_map": ("flow", ("printed rows", "steady states", "missing closure", "complete economy")),
    "diagnostic_tree": ("tree", ("observed failure", "access or parsing", "numerical evaluation", "economic model")),
    "data_order": ("flow", ("structural model variable", "timing, units, and transform", "ordered observation vector", "eleven matched data columns")),
    "discount_sign": ("compare", ("printed positive sign", "level-derived negative sign", "future bank payoff", "opposite valuation")),
    "duration_multiples": ("cards", ("no binding", "one period", "two periods", "three periods")),
    "economy_cast": ("cycle", ("household", "firm", "bank", "central bank")),
    "endogenous_qe": ("cycle", ("economic state", "QE rule", "asset holdings", "bank capacity")),
    "entrant_base": ("compare", ("bank-held asset base", "economy-wide base", "same holder swap", "different persistence")),
    "equation_family_map": ("flow", ("households and firms", "bank valuation", "policy and regimes", "measurement and evidence")),
    "equation_roles": ("cards", ("identity", "constraint", "choice condition", "market clearing")),
    "equations_to_posterior": ("flow", ("economic transition", "measurement", "likelihood", "posterior")),
    "evidence_lineage": ("tree", ("declared model surface", "calculation", "evidence object", "permitted conclusion")),
    "evidence_map": ("cards", ("mechanics", "same-surface comparison", "replay", "exact regime test")),
    "failure_cards": ("cards", ("timing or units", "compatibility", "search restriction", "regime inconsistency")),
    "experiment_cards": ("cards", ("input object", "calculation", "diagnostic", "bounded conclusion")),
    "factor_payments": ("flow", ("labor + capital services", "production", "factor payments", "marginal product")),
    "financial_row_ladder": ("flow", ("asset payoffs", "shadow values", "net worth and spreads", "aggregates and data")),
    "first_year_map": ("flow", ("save and finance", "buy long assets", "earn excess payoff", "carry net worth forward")),
    "fiscal_clearing": ("cycle", ("resource use", "government budget", "asset supply", "market clearing")),
    "fisher_euler_sign": ("compare", ("normal: nominal rate adjusts", "bound: nominal rate fixed", "expected inflation falls", "real return rises")),
    "foundation_composition": ("flow", ("GK bank friction", "SW macro carrier", "OBC regime path", "BGS assembly")),
    "future_regime_paths": ("compare", ("future path stays slack", "future path binds", "expected real return", "choice today")),
    "generated_truth": ("tree", ("declared generator", "name lookup", "shock scale", "truth actually tested")),
    "gk_source_ribbon": ("timeline", ("households", "banks", "QE purchases", "production and equilibrium")),
    "guess_solve_verify": ("cycle", ("guess regime path", "solve equations", "check inequalities", "accept or revise")),
    "hidden_state_filter": ("cycle", ("prior state", "predict observation", "forecast error", "update state")),
    "holder_worlds": ("compare", ("unconstrained holder", "constrained bank", "same asset purchase", "different required return")),
    "habit_timeline": ("timeline", ("past consumption habit", "current consumption", "surplus consumption", "expected real return")),
    "holdings_response": ("response", ("expected spread", "household holdings", "low curvature", "high curvature")),
    "household_absorption": ("compare", ("easy direct absorption", "costly direct absorption", "bank holdings", "spread response")),
    "household_choice_fan": ("tree", ("one household budget", "consumption", "saving and assets", "labor supply")),
    "household_composition": ("flow", ("two household types", "aggregation weights", "marginal utility", "asset pricing")),
    "implementation_objects": ("layer", ("model file", "parameters and data", "solver output", "scientific quantity")),
    "investment_adjustment": ("timeline", ("lagged investment", "current installation", "adjustment cost", "expected future investment")),
    "isoquant_cost": ("isoquant", ("labor", "capital services", "production target", "least-cost tangent")),
    "liquidity_loop": ("cycle", ("liquidity stock", "shadow value", "bank capacity", "policy and measurement")),
    "local_linearization": ("linearization", ("steady state", "nonlinear relation", "local tangent", "outside local region")),
    "macro_carrier": ("flow", ("required return and q", "investment and services", "marginal cost and prices", "policy, consumption, data")),
    "macro_closure": ("cycle", ("capital price", "production and prices", "policy and resources", "asset clearing")),
    "matched_inputs": ("layer", ("matched initial state", "matched residual shocks", "pydsge path", "Dynare path")),
    "matrix_overlay": ("layer", ("Euler row", "Phillips row", "policy row", "state-control blocks")),
    "max_system": ("layer", ("state and controls", "normal equations", "binding equations", "max constraint")),
    "mcmc_landscape": ("posterior", ("local mode", "short chain", "posterior ridge", "unexplored mass")),
    "measurement_transform": ("flow", ("structural level", "timing and units", "measurement equation", "recorded series")),
    "method_to_likelihood": ("flow", ("candidate equations", "regime transition", "filter", "likelihood")),
    "missing_link": ("flow", ("published object", "required input", "missing relation", "current evidentiary limit")),
    "multiplier_geometry": ("budget", ("original budget", "relaxed budget", "old optimum", "value of one more unit")),
    "nk_regimes": ("compare", ("normal policy row", "binding policy row", "Euler demand", "Phillips inflation")),
    "notation_harmonization": ("compare", ("source notation", "local notation", "same economic object", "declared conversion")),
    "obc_failure_tree": ("tree", ("candidate spell", "inequalities fail", "one valid spell", "multiple or mapping failure")),
    "object_taxonomy": ("cards", ("printed summary", "stored path", "rendered figure", "structural counterfactual")),
    "occbin_bgs": ("layer", ("shared BGS equations", "binding replacement", "notional-rate extractor", "inequality verifier")),
    "payoff_receiver_map": ("flow", ("household discount factor", "firm payoffs", "bank portfolio", "spreads and quantities")),
    "piecewise_rules": ("compare", ("shared state", "normal decision rule", "binding decision rule", "regime boundary")),
    "policy_measurement": ("layer", ("flexible allocation", "notional policy rule", "actual constrained rate", "observed series")),
    "portfolio_feasible_set": ("portfolio", ("bank-held capital", "bank-held bonds", "slack portfolio", "binding capacity boundary")),
    "posterior_ridge": ("posterior", ("mechanism parameter", "shock parameter", "similar likelihood", "ridge, not a point")),
    "price_vintages": ("timeline", ("old price cohorts", "firms resetting now", "expected future resets", "aggregate inflation")),
    "price_wage_recursions": ("compare", ("price reset cohorts", "wage reset cohorts", "current choice", "aggregate recursion")),
    "q_investment_bridge": ("flow", ("required capital return", "installed-capital price q", "installation margin", "investment")),
    "qe_balance_swap": ("compare", ("bank holds long asset", "central bank holds it", "total asset unchanged", "private capacity released")),
    "qe_causal_chain": ("flow", ("QE holder swap", "bank spread and q", "investment and costs", "inflation and consumption")),
    "quarter_clock": ("timeline", ("inherited state", "new information", "current choice", "next state and observation")),
    "question_evidence": ("layer", ("scientific question", "matching object", "available evidence", "open remainder")),
    "rank_coordinates": ("compare", ("dependent coordinates", "rank-revealing rotation", "independent block", "economic validity separate")),
    "reconstruction_cards": ("cards", ("reconstruct equations", "reproduce an object", "validate structure", "different conclusions")),
    "residual_decomposition": ("cards", ("likelihood difference", "prior-accounting difference", "posterior-kernel difference", "same parameter point")),
    "resource_allocation": ("cards", ("consumption", "investment", "government use", "utilization and adjustment costs")),
    "result_consequences": ("cards", ("replay: public object", "likelihood parity: matched implementation", "posterior ridge: identification", "regime test: exactness")),
    "risk_premium_units": ("flow", ("deposit-return wedge", "household Euler row", "bank funding row", "measurement units")),
    "same_object_stack": ("matched", ("equations and timing", "parameters and transforms", "data, measurement, covariance, and priors", "initial state, shocks, and regime path")),
    "sampler_spec": ("compare", ("appendix sampler description", "declared dimensions", "captured sampler", "actual dimensions and cadence")),
    "regime_margin": ("timeline", ("official mask", "notional rate", "binding/slack margin", "violated dates")),
    "regime_path": ("timeline", ("notional rule", "bound crossed", "actual rate", "regime sequence")),
    "replay_exactness": ("compare", ("stored-path replay", "approximate solver agreement", "exact inequality test", "different verdicts")),
    "restricted_surface": ("layer", ("included blocks", "fixed blocks", "absent full-BGS blocks", "results tied to this surface")),
    "saving_timeline": ("timeline", ("income today", "saving", "gross payoff tomorrow", "future consumption")),
    "scientific_statement_cards": ("cards", ("target", "computed object", "evidence", "conclusion")),
    "search_region": ("search", ("parameter value", "root distance", "stale admissible region", "target candidate outside")),
    "shared_evaluator": ("compare", ("pydsge evaluator", "Dynare evaluator", "same inputs", "likelihood and prior residual")),
    "shock_receivers": ("flow", ("named innovation", "shock state", "primitive receiver", "economic propagation")),
    "shock_normalization": ("compare", ("written investment shock", "BGS coefficient", "SW-normalized coefficient", "different capital response")),
    "software_layers": ("layer", ("file compatibility", "parsed model", "numerical solve", "economic interpretation")),
    "source_mapping": ("compare", ("source equation", "economic job", "BGS receiver", "code witness")),
    "source_order_ribbon": ("timeline", ("household choices", "firm payoffs", "bank valuation", "policy, shocks, closure")),
    "source_provenance": ("flow", ("official files", "stored objects", "published output", "reproducible conclusion")),
    "spell_timeline": ("timeline", ("slack before", "binding spell", "first slack date", "exit inequality")),
    "state_control": ("layer", ("inherited state", "current controls", "invertible block", "next state")),
    "state_payoff_tree": ("tree", ("asset bought today", "good-state payoff", "bad-state payoff", "state-dependent value")),
    "stored_spell_map": ("flow", ("entry and duration", "precomputed map", "candidate path", "same sign test")),
    "stronger_evidence": ("flow", ("current result", "unsettled inference", "new scientific object", "possible revision")),
    "substitution_ladder": ("timeline", ("one substitution", "two substitutions", "three substitutions", "general geometric sum")),
    "three_rates": ("layer", ("notional policy rate", "actual traded rate", "observed rate", "one distinct job each")),
    "three_sign_propagation": ("tree", ("QE lowers spread", "investment rises", "inflation falls", "consumption can fall")),
    "unit_transform": ("cards", ("positive level: log change", "zero baseline: level change", "rate: net or gross", "data: scaled observable")),
    "utilization_valve": ("flow", ("installed capital stock", "utilization choice", "effective capital services", "output plus utilization cost")),
    "wage_anchor": ("flow", ("consumption value", "labor disutility", "efficient wage", "wage gap and inflation")),
    "wage_vintages": ("timeline", ("household wage anchor", "old wage cohorts", "reset wage", "aggregate wage inflation")),
    "yaml_mod": ("layer", ("YAML declarations", "equations and shocks", "MOD translation", "semantic checks")),
}


TITLE_ALIASES = {
    "from the financial wedge to macroeconomic outcomes": "carry the financial wedge to investment prices and consumption",
    "source led bgs derivations": "reconstructing the applied bgs model from its sources",
    "alternative bgs specifications": "constructing the alternative bgs model specifications",
    "scientific cross checks": "what the computations establish about the bgs result",
}

DECISION_ANCHOR_OVERRIDES = {
    # These audit rows describe retained historical headings. Place their
    # visual obligation in the current live section that performs the same job.
    "D039": "A singular block can be a coordinate problem",
    "D084": "Four calculations that are often called one calculation",
    "D230": "What we learned about QE",
    "D231": "The affirmative result",
    "D232": "What is wrong relative to the strongest published reading",
    "D249": "What evidence would move the decision",
    "D256": "The affirmative result",
    "D239": "The Scientific Questions Must Remain Separate",
    "D257": "Replication Evidence And Its Limits",
    "D263": "Which model is being compared?",
    # The provenance Part is intentionally suppressed. Its useful scientific
    # belief changes belong in the live conclusion, without internal run IDs.
    "D248": "The affirmative result",
    "D261": "Back To The Purchase: What The Committee Can Conclude",
    "D262": "What is wrong relative to the strongest published reading",
    "D264": "Committee decision",
}

DECISION_LABEL_OVERRIDES = {
    "D069": ("same written shock", "0.004975 to capital", "0.0025 to capital", "different future services"),
    "D070": ("level discount product", "printed positive sign", "derived negative sign", "opposite bank values"),
    "D071": ("bank-held assets", "total assets", "twenty-unit holder swap", "different entrant funds"),
    "D072": ("price paid at t", "coupon at t+1", "continuation price", "C.79 and its receivers"),
    "D075": ("structural level", "growth or annualized rate", "spread or GDP share", "observed series"),
    "D086": ("model output", "timing and steady state", "growth, rates, and spreads", "recorded BGS series"),
    "D088": ("likelihood residual", "prior accounting", "posterior-kernel residual", "same parameter point"),
    "D089": ("intended generator", "shock-name fallback", "scale-mismatched truth", "test actually run"),
    "D101": ("larger scales fail", "accepted 0.15 scale", "full amplitude untested", "no recovery claim"),
    "D104": ("matched initial state", "matched residual shocks", "both solvers", "remaining path difference"),
    "D105": ("appendix sampler description", "captured sampler", "shared elements", "different elements"),
    "D136": ("inflation", "output gap and growth", "smoothing and shock", "notional policy rate"),
    "D138": ("surplus consumption", "marginal utility", "intertemporal FOC", "collected Euler row"),
    "D140": ("q and investment", "installed capital", "capital services", "C.58--C.62 return"),
    "D153": ("Euler row", "Phillips row", "policy row", "two-regime matrices"),
    "D159": ("entry time l", "duration k", "propagated entry state", "accumulated forcing"),
    "D162": ("original coordinates", "QL or SVD", "rank-revealing blocks", "null directions"),
    "D167": ("actual BGS rate", "notional BGS rate", "observed federal funds rate", "binding/slack margin"),
    "D171": ("C.1--C.6 household", "C.7--C.14 firms", "C.15--C.21 prices/wages", "payoffs supplied to banks"),
    "D181": ("bank assets and net worth", "diversion weights", "liquidity level unit", "capacity and shadow values"),
    "D185": ("fiscal and resource rows", "asset clearing", "QE purchase residuals", "GDP-scaled observables"),
    "D186": ("C.52--C.57 households", "C.58--C.62 capital", "C.63--C.68 prices/wages", "financial objects carried forward"),
    "D187": ("C.52--C.55 household", "C.56 direct holdings", "C.57 wage anchor", "C.58--C.68 macro carrier"),
    "D191": ("C.69 capital shadow value", "C.70 bond shadow value", "C.71 liquidity", "C.72--C.77 returns and net worth"),
    "D193": ("C.78 fiscal", "C.79 long bond", "C.80 lower bound", "C.81--C.85 measurement"),
    "D194": ("C.86--C.89 macro shocks", "C.90 investment shock", "C.91--C.93 financial shocks", "C.94--C.96 policy tools"),
    "D207": ("same candidate and data", "pydsge likelihood", "Dynare likelihood", "likelihood/prior residual"),
    "D209": ("official regime mask", "notional-rate path", "inequality margin", "violated dates"),
    "D216": ("YAML declarations", "equations and shocks", "Dynare MOD blocks", "semantic equality checks"),
    "D220": ("posterior mode", "local covariance ellipse", "short MCMC path", "wider ridge geometry"),
    "D236": ("mechanism parameter", "shock scale", "same likelihood ridge", "candidate that generated it"),
    "D237": ("official mask failure", "wider search", "matched inputs", "prefix then full-path divergence"),
    "D244": ("household and rigidity", "policy", "finance and liquidity", "QE/OBC and shocks"),
    "D245": ("generator and truth", "covariance repair", "shock name and scale", "held-out inference"),
    "D247": ("official mask", "prefix agreement", "later spell divergence", "exact inequality failure"),
    "D248": ("restricted model blocks", "bounded cross-software evidence", "full-model definitions still needed", "restricted is not full BGS"),
    "D257": ("declared surface", "likelihood and posterior", "replay and OBC", "published objects"),
    "D261": ("initial full-model reading", "mathematical and numerical evidence", "stronger readings ruled out", "restricted conclusion"),
    "D262": ("unique full-BGS reading", "source branches, posterior ridge, and regime failures", "stronger interpretations removed", "restricted reconstruction"),
    "D264": ("replayed exact-effect reading", "failed exact-regime tests", "accepted approximation boundary", "exact effect unsupported"),
    "D266": ("C.75 and C.77", "investment scale and C.79", "liquidity and capital clock", "derivation locations"),
    "D267": ("household and firm primitives", "bank and policy/OBC", "measurement and likelihood", "published objects"),
}

DECISION_QUESTION_OVERRIDES = {
    "D300": "What scientific belief would each of the four calculations change?",
}


HEADING_RE = re.compile(
    r"^(?P<prefix>\\(?:part|chapter|section|subsection|subsubsection)\*?"
    r"(?:\[[^]]*\])?\{)(?P<title>.*)(?P<suffix>\})\s*$"
)


def normalize_title(value: str) -> str:
    value = re.sub(r"^Chapter\s+\d+\s*:\s*", "", value, flags=re.I)
    value = re.sub(r"^\d+(?:\.\d+)*\s+", "", value)
    value = value.replace("``", '"').replace("''", '"').replace("--", "-")
    value = value.replace(r"\(", "").replace(r"\)", "")
    value = re.sub(r"\\[A-Za-z]+\*?(?:\[[^]]*\])?", "", value)
    value = value.replace("{", "").replace("}", "").replace("\\", "")
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def tex_escape(value: str) -> str:
    value = value.replace("`", "").replace("–", "--").replace("—", "---")
    value = value.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")
    value = value.replace("_", r"\_")
    return value


def heading_index(root: Path) -> dict[str, list[tuple[Path, int, str]]]:
    result: dict[str, list[tuple[Path, int, str]]] = {}
    excluded = {"visual_master_catalog.tex"}
    for path in sorted(root.glob("*.tex")):
        if path.name in excluded:
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            split_heading = re.match(r"^\\(?:part|chapter|section|subsection|subsubsection)\*?\[([^]]+)\]\s*$", line.strip())
            if split_heading and number < len(lines) and lines[number].strip().startswith("{"):
                short_title = split_heading.group(1)
                rendered_title = lines[number].strip().strip("{}")
                anchor_line = number + 1
                result.setdefault(normalize_title(short_title), []).append((path, anchor_line, rendered_title))
                result.setdefault(normalize_title(rendered_title), []).append((path, anchor_line, rendered_title))
                continue
            match = HEADING_RE.match(line.strip())
            if not match:
                continue
            title = match.group("title")
            result.setdefault(normalize_title(title), []).append((path, number, title))
    return result


def choose_anchor(row: dict, index: dict[str, list[tuple[Path, int, str]]]) -> tuple[Path, int, str]:
    title = DECISION_ANCHOR_OVERRIDES.get(row["decision_id"], row["heading"])
    key = normalize_title(title)
    key = TITLE_ALIASES.get(key, key)
    candidates = index.get(key, [])
    if not candidates:
        raise ValueError(f"no heading anchor for {row['decision_id']}: {row['heading']!r}")
    if len(candidates) == 1:
        return candidates[0]
    # Prefer files that are directly part of the live route over retained source alternatives.
    penalties = ("archive", "source_led_archive", "errors_and_gaps_reader_chapter")
    candidates.sort(key=lambda item: (sum(p in item[0].name for p in penalties), len(item[0].name), item[1]))
    best = candidates[0]
    tied = [item for item in candidates if item[0].name == best[0].name]
    if len(tied) > 1:
        raise ValueError(f"ambiguous heading anchor for {row['decision_id']}: {candidates}")
    return best


def macro_definitions() -> str:
    return r"""% Generated analytical visual grammar.  Each placement is local to a reader question.
\tikzset{
  bgsflow/.style={readernode,text width=2.35cm,font=\scriptsize},
  bgsemphasis/.style={readeraccent,text width=2.35cm,font=\scriptsize},
  bgswarn/.style={readerwarning,text width=2.35cm,font=\scriptsize},
  bgsarrow/.style={->,thick,draw=readerblue},
  bgsexpect/.style={->,thick,dashed,draw=readergold}
}
\newcommand{\BGSVisualQuestion}[1]{\par\medskip\noindent{\bfseries\color{readerblue}#1}\par\smallskip}
\newcommand{\BGSVisualAfter}[1]{\visualcaption{#1}\par\medskip}
\newcommand{\BGSVisualRecall}[3]{\par\smallskip\noindent\textcolor{readerblue}{\textbf{Recall the earlier picture.}} \if\relax\detokenize{#1}\relax #2\else\hyperref[vis:#1]{#2}\fi\ #3\par\smallskip}
\newcommand{\BGSVisualFlow}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=7mm]
  \node[bgsflow] (a) {#1}; \node[bgsflow,right=of a] (b) {#2};
  \node[bgsflow,right=of b] (c) {#3}; \node[bgsemphasis,right=of c] (d) {#4};
  \draw[bgsarrow] (a)--(b); \draw[bgsarrow] (b)--(c); \draw[bgsarrow] (c)--(d);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualTimeline}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=3.05cm,y=1cm]
  \draw[bgsarrow] (0,0)--(3.35,0);
  \draw (0,.12)--(0,-.12); \node[align=center,font=\scriptsize,text width=2.45cm,above=3mm] at (0,0){#1};
  \draw (1,.12)--(1,-.12); \node[align=center,font=\scriptsize,text width=2.45cm,above=3mm] at (1,0){#2};
  \draw (2,.12)--(2,-.12); \node[align=center,font=\scriptsize,text width=2.45cm,above=3mm] at (2,0){#3};
  \draw (3,.12)--(3,-.12); \node[align=center,font=\scriptsize,text width=2.45cm,above=3mm] at (3,0){#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualCompare}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=10mm]
  \node[bgsflow,text width=4.3cm] (a) {#1\\[2pt]\textit{#2}};
  \node[bgsemphasis,text width=4.3cm,right=18mm of a] (b) {#3\\[2pt]\textit{#4}};
  \draw[<->,thick,draw=readergold] (a)--node[above,font=\scriptsize]{compare the same object} (b);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualMatched}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=16mm]
  \node[bgsflow,text width=4.15cm,align=left] (a) {\textbf{Implementation A}\\[3pt]
    1. #1\\2. #2\\3. #3\\4. #4};
  \node[bgsemphasis,text width=4.15cm,align=left,right=of a] (b) {\textbf{Implementation B}\\[3pt]
    1. #1\\2. #2\\3. #3\\4. #4};
  \draw[<->,thick,draw=readergold]
    ([yshift=4mm]a.north east)--node[above,font=\scriptsize]{match row by row}
    ([yshift=4mm]b.north west);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualTree}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=7mm]
  \node[bgsemphasis,text width=3.2cm] (r) {#1};
  \node[bgsflow,below left=10mm and 18mm of r] (a) {#2};
  \node[bgsflow,below=10mm of r] (b) {#3};
  \node[bgsflow,below right=10mm and 18mm of r] (c) {#4};
  \draw[bgsarrow] (r)--(a); \draw[bgsarrow] (r)--(b); \draw[bgsarrow] (r)--(c);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualCycle}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=8mm]
  \node[bgsflow] (a) {#1}; \node[bgsflow,right=18mm of a] (b) {#2};
  \node[bgsflow,below=10mm of b] (c) {#3}; \node[bgsemphasis,left=18mm of c] (d) {#4};
  \draw[bgsarrow] (a)--(b); \draw[bgsarrow] (b)--(c); \draw[bgsarrow] (c)--(d); \draw[bgsarrow] (d)--(a);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualCards}[5]{%
  \begin{center}\begin{tikzpicture}[node distance=5mm]
  \node[bgsflow] (a) {#1}; \node[bgsflow,right=of a] (b) {#2};
  \node[bgsflow,right=of b] (c) {#3}; \node[bgsemphasis,right=of c] (d) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualLayer}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,node distance=7mm]
  \node[bgsflow,text width=4cm] (a) {#1}; \node[bgsflow,text width=4cm,right=12mm of a] (b) {#2};
  \node[bgsflow,text width=4cm,below=7mm of a] (c) {#3}; \node[bgsemphasis,text width=4cm,below=7mm of b] (d) {#4};
  \draw[bgsarrow] (a)--(b); \draw[bgsarrow] (a)--(c); \draw[bgsarrow] (b)--(d); \draw[bgsarrow] (c)--(d);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualGeometry}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3) node[above,font=\scriptsize,align=center]{#2};
  \draw[thick,readerblue] (.6,.45).. controls (3,2.5) and (7,.5)..(9.2,2.45);
  \draw[dashed,readergold,thick] (.8,.8)--(8.8,2.15);
  \node[readernode,font=\scriptsize] at (3.0,2.45) {#3};
  \node[readeraccent,font=\scriptsize] at (7.4,.75) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualBudget}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0); \draw[->,thick] (0,0)--(0,3.25);
  \draw[thick,readerblue] (.8,2.25)--(7.2,.35) node[below right,font=\scriptsize]{#1};
  \draw[thick,dashed,readergold] (2.0,2.8)--(8.8,.75) node[right,font=\scriptsize]{#2};
  \fill[readerblue] (4.65,1.11) circle (2.2pt);
  \node[readernode,font=\scriptsize,text width=2.2cm] at (3.35,2.65) {#3};
  \draw[bgsexpect] (4.9,1.25) to[bend left=18] node[above,font=\scriptsize,align=center]{#4} (6.05,1.58);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualIsoquant}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3.35) node[above,font=\scriptsize,align=center]{#2};
  \draw[thick,readerblue] (1.0,2.85).. controls (2.2,1.05) and (5.7,.62)..(9.0,.43);
  \draw[thick,dashed,readergold] (1.15,2.95)--(8.8,.34);
  \fill[readerblue] (3.75,1.15) circle (2.2pt);
  \node[readernode,font=\scriptsize,text width=2.15cm] at (7.5,2.35) {#3};
  \node[readeraccent,font=\scriptsize,text width=2.15cm] at (4.15,2.55) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualPortfolio}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3.35) node[above,font=\scriptsize,align=center]{#2};
  \fill[readerblue!8] (.2,.15)--(.2,3.0)--(8.8,.15)--cycle;
  \draw[thick,readerblue] (.2,3.0)--(8.8,.15);
  \fill[readerblue] (3.0,1.0) circle (2.2pt);
  \node[readernode,font=\scriptsize,text width=2.15cm] at (2.75,1.95) {#3};
  \fill[readergold] (5.45,1.26) circle (2.4pt);
  \node[readeraccent,font=\scriptsize,text width=2.25cm] at (7.55,2.45) {#4};
  \draw[bgsexpect] (6.8,2.1)--(5.55,1.36);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualPosterior}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0); \draw[->,thick] (0,0)--(0,3.35);
  \begin{scope}[rotate around={13:(5,1.7)}]
    \draw[readerblue!28,line width=15pt] (5,1.7) ellipse (3.7 and .42);
    \draw[readerblue,very thick] (5,1.7) ellipse (3.7 and .42);
    \draw[dashed,readergold,thick] (5,1.7) ellipse (4.35 and .74);
  \end{scope}
  \fill[readerblue] (4.25,1.54) circle (2.5pt);
  \node[readernode,font=\scriptsize,text width=1.9cm] at (2.05,2.65) {#1};
  \draw[readerblue,thick] (4.25,1.54)--(4.55,1.82)--(4.9,1.58)--(5.2,1.95)--(5.55,1.72);
  \node[readernode,font=\scriptsize,text width=1.9cm] at (6.0,.65) {#2};
  \node[readeraccent,font=\scriptsize,text width=2.0cm] at (7.65,2.55) {#3};
  \node[bgswarn,font=\scriptsize,text width=2.0cm] at (8.25,.75) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualLinearization}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0); \draw[->,thick] (0,0)--(0,3.35);
  \draw[thick,readerblue] (.7,.45).. controls (2.6,.6) and (3.4,2.85)..(9.1,3.0);
  \draw[thick,dashed,readergold] (2.0,.45)--(7.7,3.08);
  \fill[readerblue] (4.35,1.54) circle (2.5pt);
  \node[readernode,font=\scriptsize,text width=1.9cm] at (3.1,2.55) {#1};
  \node[readeraccent,font=\scriptsize,text width=2.0cm] at (7.95,2.25) {#2};
  \node[readernode,font=\scriptsize,text width=1.9cm] at (6.15,.65) {#3};
  \draw[<->,thick] (3.45,.25)--node[below,font=\scriptsize]{local neighborhood}(5.25,.25);
  \node[bgswarn,font=\scriptsize,text width=2.0cm] at (8.75,.65) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualSearch}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3.35) node[above,font=\scriptsize,align=center]{#2};
  \fill[readerblue!8,rounded corners] (1.0,.45) rectangle (5.55,2.8);
  \draw[readerblue,thick,dashed,rounded corners] (1.0,.45) rectangle (5.55,2.8);
  \node[readernode,font=\scriptsize,text width=2.25cm] at (3.25,1.65) {#3};
  \fill[readergold] (7.75,2.25) circle (2.6pt);
  \node[readeraccent,font=\scriptsize,text width=2.25cm] at (7.65,1.0) {#4};
  \draw[bgsexpect] (6.75,1.45)--(7.65,2.1);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualCapacity}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3.35) node[above,font=\scriptsize,align=center]{#4};
  \draw[thick,readerblue] (.8,.45).. controls (3.0,1.35) and (6.6,2.2)..(9.0,2.48);
  \draw[thick,dashed,readergold] (.8,.78).. controls (3.0,1.72) and (6.6,2.55)..(9.0,2.82);
  \node[readernode,font=\scriptsize,text width=2.15cm] at (6.9,1.25) {#2};
  \node[readeraccent,font=\scriptsize,text width=2.15cm] at (3.25,2.65) {#3};
  \draw[bgsexpect] (4.7,1.62)--(4.7,1.98);
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualResponse}[5]{%
  \begin{center}\begin{tikzpicture}[>=Latex,x=1cm,y=1cm]
  \draw[->,thick] (0,0)--(10,0) node[right,font=\scriptsize]{#1};
  \draw[->,thick] (0,0)--(0,3.35) node[above,font=\scriptsize,align=center]{#2};
  \draw[thick,readerblue] (.7,.35).. controls (3.0,1.9) and (6.0,2.75)..(9.1,2.95);
  \draw[thick,dashed,readergold] (.7,.35).. controls (3.0,.9) and (6.0,1.55)..(9.1,2.05);
  \node[readernode,font=\scriptsize,text width=2.05cm] at (6.65,2.85) {#3};
  \node[readeraccent,font=\scriptsize,text width=2.05cm] at (7.05,1.15) {#4};
  \end{tikzpicture}\end{center}\BGSVisualAfter{#5}}
\newcommand{\BGSVisualPlacement}[1]{\begin{samepage}\typeout{BGS-VISUAL-RENDER:#1}\phantomsection\label{vis:#1}\ifcsname bgsvisual@#1\endcsname\csname bgsvisual@#1\endcsname\else\PackageError{bgsvisual}{Unknown visual #1}{}\fi\end{samepage}}
"""


def default_question(kind: str, labels: tuple[str, ...]) -> str:
    questions = {
        "flow": f"What changes first, and how does that change reach {labels[3]}?",
        "timeline": f"What happens between {labels[0]} and {labels[3]}, and why does the order matter?",
        "compare": f"What is held fixed when {labels[0]} is compared with {labels[2]}?",
        "tree": f"Which alternatives branch from {labels[0]}, and where do their consequences separate?",
        "cycle": f"Which link carries the effect back from {labels[3]} to {labels[0]}?",
        "cards": f"Which of these four objects answers the question at hand, and which answer a different question?",
        "layer": f"Which lower-level objects must agree before {labels[3]} can be interpreted?",
        "geometry": f"Where do {labels[2]} and {labels[3]} sit in the same geometry?",
        "budget": f"What is the economic value of moving from {labels[0]} to {labels[1]}?",
        "isoquant": f"Where does the {labels[3]} touch the {labels[2]}, and what does that tangency mean?",
        "portfolio": f"When does the {labels[2]} reach the {labels[3]}?",
        "posterior": f"What can {labels[0]} and {labels[1]} reveal, and what remains in {labels[3]}?",
        "linearization": f"Where does the {labels[2]} represent the {labels[1]}, and where does it cease to do so?",
        "search": f"Can the stated search region actually reach the {labels[3]}?",
        "capacity": f"How do {labels[1]} and {labels[2]} change {labels[3]} for a given {labels[0]}?",
        "response": f"How does the response to {labels[0]} differ under {labels[2]} and {labels[3]}?",
    }
    return questions[kind]


def placement_definition(row: dict) -> str:
    family = row["master_visual_id"]
    kind, labels = FAMILY_SPECS[family]
    labels = DECISION_LABEL_OVERRIDES.get(row["decision_id"], labels)
    macro = {
        "flow": "BGSVisualFlow", "timeline": "BGSVisualTimeline",
        "compare": "BGSVisualCompare", "tree": "BGSVisualTree",
        "matched": "BGSVisualMatched",
        "cycle": "BGSVisualCycle", "cards": "BGSVisualCards",
        "layer": "BGSVisualLayer", "geometry": "BGSVisualGeometry",
        "budget": "BGSVisualBudget", "isoquant": "BGSVisualIsoquant",
        "portfolio": "BGSVisualPortfolio", "posterior": "BGSVisualPosterior",
        "linearization": "BGSVisualLinearization", "search": "BGSVisualSearch",
        "capacity": "BGSVisualCapacity", "response": "BGSVisualResponse",
    }[kind]
    question = DECISION_QUESTION_OVERRIDES.get(
        row["decision_id"], row["reader_question"] or default_question(kind, labels)
    )
    message = row["main_message"] or "The visual keeps the relevant economic objects together before the detailed derivation begins."
    args = "".join("{" + tex_escape(label) + "}" for label in labels)
    return (
        f"% {row['placement_id']} / {row['decision_id']} / {family}\n"
        f"\\expandafter\\def\\csname bgsvisual@{row['placement_id']}\\endcsname{{%\n"
        f"  \\BGSVisualQuestion{{{tex_escape(question)}}}%\n"
        f"  \\{macro}{args}{{{tex_escape(message)}}}%\n"
        f"}}\n"
    )


def insert_catalog_input(master: Path, relative_catalog: str) -> None:
    lines = master.read_text(encoding="utf-8").splitlines()
    marker = f"\\input{{{relative_catalog}}}"
    if marker in lines:
        return
    for i, line in enumerate(lines):
        if line.strip() == "}" and i > 0 and lines[i - 1].strip().endswith("readerwarning/.style={draw=BrickRed,fill=BrickRed!8,rounded corners,"):
            raise RuntimeError("unexpected split tikz style marker")
    # The shared tikzset ends immediately before the document title.
    title_index = next(i for i, line in enumerate(lines) if line.startswith(r"\title{"))
    lines[title_index:title_index] = [marker, ""]
    master.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--master", required=True, type=Path)
    args = parser.parse_args()

    rows = json.loads(args.ledger.read_text(encoding="utf-8"))
    placements = [row for row in rows if row["placement_id"]]
    missing_specs = sorted({row["master_visual_id"] for row in placements} - FAMILY_SPECS.keys())
    if missing_specs:
        raise SystemExit(f"missing family specs: {missing_specs}")

    index = heading_index(args.root)
    modifications: dict[Path, list[tuple[int, str, dict]]] = {}
    for row in placements:
        path, line_no, actual_title = choose_anchor(row, index)
        call = f"% BGS-VISUAL-{row['placement_id']} ({row['decision_id']})\n\\BGSVisualPlacement{{{row['placement_id']}}}"
        modifications.setdefault(path, []).append((line_no, call, row))
        row["source_file"] = path.name
        row["insertion_anchor"] = actual_title
        row["implementation_state"] = "inserted_pending_render"

    # Cross-references are reader-facing recurrences, not ledger-only decisions.
    # Insert a short recall sentence at the requested local heading.
    for row in (item for item in rows if item["disposition"] == "cross_reference"):
        if row["decision_id"] == "D232":
            target = "P053"  # The live four-break/QE map first appears in Chapter 11.
        else:
            target = row["first_use_placement"]
        if not target:
            raise ValueError(f"cross-reference without visual target: {row['decision_id']}")
        row["first_use_placement"] = target
        path, line_no, actual_title = choose_anchor(row, index)
        summary = tex_escape(row["main_message"] or "The same relation is now applied to this section's object.")
        call = (
            f"% BGS-VISUAL-RECALL-{row['decision_id']}\n"
            f"\\typeout{{BGS-VISUAL-RECALL-RENDER:{row['decision_id']}}}\n"
            f"\\BGSVisualRecall{{{target}}}{{Return to the earlier visual.}}{{{summary}}}"
        )
        modifications.setdefault(path, []).append((line_no, call, row))
        row["source_file"] = path.name
        row["insertion_anchor"] = actual_title
        row["implementation_state"] = "cross_reference_inserted_pending_render"

    for path, edits in modifications.items():
        lines = path.read_text(encoding="utf-8").splitlines()
        for line_no, call, row in sorted(edits, reverse=True):
            marker = call.splitlines()[0]
            if any(line.startswith(marker) for line in lines):
                continue
            lines[line_no:line_no] = call.splitlines()
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    catalog = args.root / "visual_master_catalog.tex"
    catalog_text = [macro_definitions()]
    catalog_text.extend(placement_definition(row) for row in placements)
    catalog.write_text("\n".join(catalog_text), encoding="utf-8")
    relative_catalog = f"{args.root.name}/visual_master_catalog"
    insert_catalog_input(args.master, relative_catalog)

    args.ledger.write_text(json.dumps(rows, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"inserted {len(placements)} visual placements across {len(modifications)} TeX files")


if __name__ == "__main__":
    main()
