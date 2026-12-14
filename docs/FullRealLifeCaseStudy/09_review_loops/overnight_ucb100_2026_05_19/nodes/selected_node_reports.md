# Selected Node Reports: Overnight UCB100

Date: 2026-05-19
Run label: `overnight_ucb100_2026_05_19`

Each section records five substantive rounds. Score justifications are compact but explicit:
`tv/ch/dep/mod/unc/exp/evid/cost/over/local`.

## CH-DYN-SS-01: Branch-Specific Steady-State Assumptions For `iter07-b`

Score justification:
`3/3/3/3/2/2/3/2/2/1`. The node is central to the `.mod` chapter, can advance the steady-state
badge, unlocks determinacy/data gates, directly concerns a leading candidate, reduces uncertainty
about placeholder parameter use, has moderate exploration value because branch-specific steady
state was not attempted, uses local branch files, costs more than a tiny check, risks overclaiming
solve readiness, and is not merely a log artifact.

Rounds:

1. Witnesses: `bgs-branch-iter07-b/branch_report.md` says the branch has 75/75 source count,
   timing OK, residual smoke 73 OK and 2 unsupported; its `.mod` file states placeholder parameter
   assignments are not calibrated to the paper/YAML.
2. Diagnostic derivation: a steady-state badge cannot be passed from zero `initval` and placeholder
   parameters. A steady state needs admitted parameter definitions, closure assumptions, and
   residual support for the non-AR(2) and AR(2) equations under those assumptions.
3. Disposition: `steady_state` remains `blocked`, but now as a precise badge node rather than a
   vague objection. Child nodes: `CH-DYN-SS-01a-PARAMFUNC-PARITY`,
   `CH-DYN-SS-01b-BOUNDARY-DRIVER-STEADY-STATES`, `CH-DYN-SS-01c-AR2-RESIDUAL-SUPPORT`.
4. Chapter integration: Dynare portfolio chapter gains a formal no-promotion reason for the lead
   candidate. No new `.mod` file is needed; the existing candidate is the test instrument.
5. Backpropagation: `iter07-b` remains the lead diagnostic branch but cannot be promoted beyond
   diagnostic status.

## CH-HH-01a: Full Household Utility/Budget Derivation Family

Score justification:
`3/3/3/1/3/3/3/3/2/1`. Household primitives are foundational, can move the household chapter,
unlock C.52-C.57 and SDF mapping, have little direct `.mod` badge movement, prune major
normalization worlds, remain underexplored at full primitive level, use paper/YAML witnesses, cost
several child derivations, risk premature typo claims, and add real chapter substance.

Rounds:

1. Witnesses: paper C.52-C.57 text, YAML lines 27-35, and prior household packets show the model
   combines habit, RANK/H2M split, portfolio adjustment costs, Fisher/deposit return definitions,
   and labor MRS.
2. Derivation target: a minimal primitive family is utility with external habit in consumption,
   separable labor disutility, RANK Euler/SDF, H2M rule `c_h2m = w + l_h2m`, and quadratic
   portfolio adjustment costs for capital and bonds. This family can generate C.52, C.55-C.56,
   and C.57-style MRS terms but does not decide `h gamma` versus `h/gamma` alone.
3. Disposition: admitted local primitive family; full household chapter remains partial until the
   growth normalization and type aggregation are written as a single coherent block.
4. `.mod` implication: household equations in `iter07-b` are diagnostic-compatible under YAML
   `h/gamma`, not proof of paper correctness.
5. Backpropagation: child nodes `CH-HH-01b` and `CH-HH-01c` selected in this run.

## CH-BANK-01a: Banking Settlement Convention And C.75

Score justification:
`3/2/3/2/3/2/3/3/2/1`. Banking settlement is central to the QE mechanism, can improve but not
close the chapter, unlocks C.75/C.76/C.77, affects candidate branches, has major surviving worlds,
moderate exploration, local witnesses are strong, derivation cost is high, overclaim risk is high,
and the node adds proof substance.

Rounds:

1. Witnesses: paper C.72-C.75 text, YAML line 64, and branch atlas rows show a sign/timing fork:
   paper-extracted C.75 appears positive in OCR, YAML and dominant branches use `-rd(-1)*OM`.
2. Derivation target: if the intermediary SDF includes lagged deposit repayment as a cost in
   current net-worth valuation, a negative lagged deposit return term is locally coherent. If the
   OCR/paper expression has a positive term, the settlement convention or source reading must be
   discharged before claiming error.
3. Disposition: `C75-negative-settlement` survives as primitive-compatible; `C75-positive-paper`
   survives as source-review debt; no final typo/error claim.
4. `.mod` implication: branches using YAML-sign C.75 remain diagnostic; positive-sign branch
   remains a review-debt stress test.
5. Backpropagation: banking chapter advances by replacing "C.75 issue" with explicit settlement
   worlds and proof obligations.

## CH-REAL-01a: Investment FOC Derivation

Score justification:
`3/2/2/2/2/2/3/2/1/1`. The investment FOC is core model exposition, advances real-side chapter,
unlocks capital accumulation and steady-state badges, affects `.mod` branch credibility, narrows
adjustment-cost worlds, has moderate exploration value, uses local witnesses, is moderate cost,
has low overclaim risk if labeled template, and adds derivation substance.

Rounds:

1. Witnesses: paper C.58-C.59 text and YAML lines 21-25, 44-45.
2. Derivation: standard investment adjustment costs with `S(1)=S'(1)=0` yield a forward equation in
   `i_t`, `i_{t-1}`, expected `i_{t+1}`, and Tobin's `q_t`. This matches the object in C.58/YAML,
   but coefficient equality depends on the exact normalization of `phiss`, `betabar`, and `gamma`.
3. Disposition: investment FOC template admitted; coefficient-level BGS proof remains open.
4. `.mod` implication: real-side equations in `iter07-b` are source-compatible but not fully
   primitive-certified.
5. Backpropagation: real-side chapter moves from broad proof debt to a precise coefficient-proof
   node.

## CH-DATA-01b: Extra-Column Policy

Score justification:
`2/3/2/2/3/4/3/1/1/0`. Data policy is less central to model math but can close a partial chapter,
unlocks likelihood/data badges, affects `.mod` data contract, reduces CSV/YAML uncertainty, is a
strong exploration pick, evidence is local, cost is low, overclaim risk is manageable, and it is
not local-completion fluff.

Rounds:

1. Witnesses: final CSV header has 17 columns including date; YAML declares 11 observables; data
   script writes GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds, CB_Bonds_10Y, CB_Loans, CBL, BAA,
   GZSpread, ACMTP10, R10obs.
2. Classification: YAML baseline observables are `GDP, Cons, Inv, Lab, Infl, Wage, FFR,
   CB_Bonds_10Y, CBL, CB_Loans, GZSpread`. Extra final CSV series are `Hours, CB_Bonds,
   BAASpread, ACMTP10, R10obs`; script also writes `BAA` while final header reports `BAASpread`.
3. Disposition: extra columns are not silently usable in baseline likelihood. They are classified
   as `auxiliary_or_variant_pending_contract`.
4. `.mod` implication: `data_contract` badge remains blocked until branch observable order and
   included/excluded status are explicit.
5. Backpropagation: measurement chapter improves from "extra columns exist" to a policy table.

## CH-OBC-01a: Typed OBC Inspector Contract

Score justification:
`3/2/2/3/3/3/3/2/2/1`. OBC semantics are central to policy/QE, advance runtime blocker, unlock OBC
badge, affect `.mod` translation, prune product-only worlds, are underexplored as typed tooling,
use local witnesses, cost is moderate, overclaim risk is high, and the node improves tooling.

Rounds:

1. Witnesses: paper C.80 writes a max rule; YAML lines 139-144 include a constraint block with
   `r=rn`; prior OBC package separates max, complementarity, product-only, and placeholder worlds.
2. Contract: a typed OBC object must include constrained variable `r`, shadow/notional variable
   `rn`, lower bound, inequalities, complementarity equation, source context, and runtime validation
   flag.
3. Disposition: typed inspector schema admitted as tool-design requirement; runtime validation
   remains blocked.
4. `.mod` implication: product-zero branch cannot pass OBC semantics; literal max branch remains
   fail-closed diagnostic; placeholder branch remains runtime-context candidate.
5. Backpropagation: OBC chapter gains an executable schema target.

## CH-BANK-01b: C.77 Source/Runtime Worlds

Score justification:
`3/2/3/2/3/3/3/3/2/1`. C.77 is central, can improve banking chapter, unlocks banking/data branch
worlds, affects candidate branches, has major uncertainty, is high exploration, evidence is local,
cost is high, overclaim risk is high, and the node prunes worlds.

Rounds:

1. Witnesses: paper C.77 uses bank-held assets `Kb` and `Qb Bb`; YAML line 68 uses aggregate `k`
   and `b`; branch variants include both bank-held and aggregate worlds.
2. Worlds: `bank_held_entry`, `aggregate_shortcut`, `market_clearing_substituted`, and
   `source_generation_bug` remain possible.
3. Test: bank-held and aggregate C.77 are not generically equivalent without household holdings,
   QE holdings, or market-clearing restrictions. Therefore aggregate YAML is not a literal paper
   transcription.
4. `.mod` implication: bank-held branches are better for paper-parity diagnostics; aggregate YAML
   branches are useful shortcut/runtime witnesses.
5. Backpropagation: C.77 remains a child node, but the chapter can now explain why.

## CH-REAL-01b: Calvo Price Equation Packet

Score justification:
`3/2/2/1/3/3/3/3/1/1`. Price Phillips curve is central, partial chapter impact, unlocks real-side
proof debt, low direct `.mod` badge movement, prunes coefficient worlds, is underexplored, evidence
is local, cost is high, overclaim risk is low under template label, and adds substance.

Rounds:

1. Witnesses: paper C.67 text says NK Phillips curve with Kimball curvature and markup; YAML line
   41 gives `Pi = ... + kappa*mc + eps_p`.
2. Derivation target: Calvo with indexation yields lagged inflation, expected inflation, and
   marginal cost terms. Kimball curvature changes the slope coefficient.
3. Disposition: template admitted; coefficient-level proof requires mapping `kappa`, `epsilon`,
   markup, and indexation parameters.
4. `.mod` implication: `Pi` equation is diagnostic-compatible but not fully primitive-certified.
5. Backpropagation: real-side chapter gains a precise price-setting proof obligation.

## CH-HH-01b: RANK/H2M Mapping

Score justification:
`3/2/2/1/3/3/3/2/2/1`. Household type mapping is central to interpreting YAML, advances chapter
partly, unlocks C.52/C.57 aggregation, weak direct `.mod` badge movement, prunes aggregate-vs-type
worlds, has exploration value, local evidence exists, cost is moderate, overclaim risk is moderate,
and it adds chapter substance.

Rounds:

1. Witnesses: paper C.52-C.57 is compact aggregate notation; YAML lines 27-32 split Ricardian and
   H2M households.
2. Mapping: RANK/H2M YAML should be treated as model-variant representation, not literal page
   transcription.
3. Disposition: admitted mapping worlds: aggregate paper shorthand, RANK/H2M implementation, and
   type-specific primitive world.
4. `.mod` implication: branch equations using `c_r`, `c_h2m`, `l_r`, `l_h2m` remain valid
   diagnostic worlds but need a type-aggregation chapter subsection.
5. Backpropagation: household chapter no longer blocks on "paper aggregate vs YAML split" as a
   vague mismatch.

## CH-DYN-BADGE-02: Diagnostic `.mod` Badge Update

Score justification:
`2/2/3/3/2/2/3/2/2/1`. Badge update is implementation-relevant, advances portfolio chapter,
unlocks later tests, directly targets `.mod` promotion, narrows candidate ranking, has moderate
exploration, evidence is local, cost is moderate, overclaim risk is high, and local-completion risk
is controlled by badge gates.

Rounds:

1. Inventory: 17 branch reports, 14 diagnostic `.mod` files, zero implementation-ready `.mod`
   files.
2. Badge conclusion: `iter07-b` remains lead diagnostic candidate with parse/count/timing static
   evidence; steady-state/determinacy/OBC/data/likelihood badges remain blocked.
3. Disposition: no candidate promoted; no-mod certificate not applicable because candidates exist.
4. Chapter integration: portfolio chapter now cites UCB100 badge update as post-scoring evidence.
5. Backpropagation: `CH-DYN-SS-01a` and `CH-DATA-01d` remain high-value children.

## CH-DATA-01c: Measurement Covariance Policy

Score justification:
`2/2/2/2/3/4/3/2/1/0`. Covariance policy is empirical rather than core math, improves partial data
chapter, unlocks likelihood, affects data badge, reduces uncertainty, is strong exploration,
evidence exists in paper text, cost moderate, overclaim risk low, and it is substantive.

Rounds:

1. Witnesses: paper states measurement errors are small, with variance 0.01 times time-series
   variance and FFR divided again by 100.
2. Contract: likelihood readiness requires explicit covariance matrix or rule, observable order,
   missingness policy, and state mapping.
3. Disposition: covariance policy admitted as a paper-witnessed contract candidate, not executed.
4. `.mod` implication: data/likelihood badges remain blocked until this contract is instantiated
   with a solved state-space object.
5. Backpropagation: data chapter gains covariance subsection.

## CH-REAL-01c: Calvo Wage Equation Packet

Score justification:
`3/2/2/1/3/3/3/3/1/1`. Wage Phillips curve is central to real-side exposition, advances chapter,
unlocks real-side proof debt, weak direct `.mod` badge movement, prunes wage markup worlds, is
underexplored, local witnesses exist, cost high, overclaim risk low under template label, and it
adds real derivation substance.

Rounds:

1. Witnesses: paper C.68 text, YAML line 43, and C.57 wage MRS link.
2. Derivation target: Calvo wage setting with indexation yields lagged wage/inflation terms,
   expected wage/inflation terms, and a wage-markup gap `(wh-w)` term.
3. Disposition: wage-setting template admitted; coefficient equality remains proof debt.
4. `.mod` implication: `w` equation remains diagnostic-compatible but not fully primitive-certified.
5. Backpropagation: real-side chapter gains a wage-setting proof packet.

## CH-BANK-01c: C.71 Coefficient Route

Score justification:
`3/2/3/2/2/2/3/3/2/1`. C.71 is central, partial chapter impact, unlocks banking block, affects
branches, reduces coefficient uncertainty, moderate exploration, local evidence strong, high cost,
overclaim risk high, and adds algebraic structure.

Rounds:

1. Witnesses: paper C.31 and C.71, YAML line 56.
2. Derivation: first-order expansion of the binding incentive constraint has capital wedge,
   bond wedge, net-worth, and liquidity-relaxation term classes.
3. Disposition: term-class and local coefficient route strengthened; full normalization proof open.
4. `.mod` implication: C.71 branch rows can be marked locally coefficient-derived pending global
   admission.
5. Backpropagation: banking chapter gains proposition-level C.71 explanation.

## CH-HH-01c: C.57 Normalization Proof

Score justification:
`3/2/2/1/3/2/3/1/2/1`. C.57 is central, improves household chapter, unlocks typo/normalization
worlds, weak `.mod` impact, high pruning power, moderate exploration, evidence is local, cost low,
overclaim risk high, and not a log artifact.

Rounds:

1. Witnesses: paper C.52 uses `h/gamma`; paper C.57 text shows `h gamma`; YAML and branches use
   `h/gamma`.
2. MathDevMCP: `gamma*(h*gamma - h/gamma) = h*(gamma**2 - 1)` is certified equivalent, so the two
   coefficients differ generically when `gamma^2 != 1`.
3. Disposition: `h/gamma` branch is strongly supported by C.52/YAML/branch witnesses; final typo
   claim remains blocked by possible source/normalization worlds.
4. `.mod` implication: candidate branches using `h/gamma` are coherent diagnostic worlds.
5. Backpropagation: household chapter can state a proved non-equivalence and a surviving
   source-layer review debt.

## CH-DATA-01d: State-Observable Order Contract

Score justification:
`2/2/3/3/2/3/2/3/1/0`. State-observable ordering is implementation-facing, improves data chapter,
unlocks likelihood and `.mod` data badges, directly affects candidate promotion, reduces
uncertainty, has exploration value, evidence is partial, cost high, overclaim risk low, and it is
substantive.

Rounds:

1. Witnesses: YAML observable order and final CSV header.
2. Contract: baseline order should follow YAML observables; extra CSV columns must be excluded or
   assigned to named variants before filtering.
3. Disposition: order contract drafted, but solved state vector is blocked.
4. `.mod` implication: no empirical branch can pass `data_contract` or `likelihood_readiness` yet.
5. Backpropagation: data and Dynare chapters gain a shared blocker.

## CH-OBC-01c: Dynare Translation Alternatives

Score justification:
`3/2/2/3/2/3/3/2/2/1`. Translation is central to OBC/Dynare, advances chapter, unlocks OBC badge,
direct `.mod` impact, moderate uncertainty reduction, high exploration value, local fixtures exist,
cost moderate, overclaim risk high, and adds implementation implications.

Rounds:

1. Witnesses: OBC fixture branches max/product/placeholder.
2. Alternatives: literal max fail-closed, product-zero counterexample, placeholder runtime world,
   and explicit complementarity contract.
3. Disposition: complementarity contract is the only semantically complete representation; runtime
   support remains blocked.
4. `.mod` implication: OBC runtime badge blocked for all policy-connected candidates.
5. Backpropagation: OBC chapter gains ranked translation alternatives.

## CH-REAL-01d: Utilization/Capital Normalization

Score justification:
`2/2/2/1/2/2/3/2/1/1`. This is less central than FOCs but needed for real-side clarity, advances
chapter, unlocks return/capital equations, weak direct `.mod` impact, reduces normalization
uncertainty, moderate exploration, evidence local, cost moderate, overclaim risk low, and adds
substance.

Rounds:

1. Witnesses: YAML lines 21, 24-25; paper C.60-C.62.
2. Derivation: effective capital `keff = k(-1)+cap` separates utilization from physical capital;
   conflating `k` and `keff` is a model-world error.
3. Disposition: normalization packet admitted locally.
4. `.mod` implication: real-side branches must preserve `keff`/`k` distinction for badge tests.
5. Backpropagation: real-side chapter gains normalization guard.

## CH-BANK-01d: C.76 Timing And Scale

Score justification:
`3/2/3/2/2/2/3/3/2/1`. C.76 is core banking, partial chapter impact, unlocks C.75/C.77 block,
affects branches, reduces timing uncertainty, moderate exploration, local evidence strong, high
cost, overclaim risk high, and adds proof packet substance.

Rounds:

1. Witnesses: paper C.76, YAML line 66, timing audit.
2. Derivation: old-bank law uses beginning-of-period assets and deposits, current realized returns,
   survival `theta`, and growth scaling `1/gamma`.
3. Disposition: term/timing classes strengthened; coefficient-scale proof remains open.
4. `.mod` implication: branches using lagged balance sheet timing are diagnostic-compatible.
5. Backpropagation: banking chapter gains C.76 timing subsection.

## CH-TOOL-SCORE-01: Frontier Scorecard Schema Requirement

Score justification:
`2/2/3/2/2/4/3/1/0/0`. Tool node is process-useful, improves tool chapter, unlocks future
automation, indirectly affects `.mod` promotion, reduces controller uncertainty, is a strong
exploration pick, evidence is local, cost low, no overclaim risk, and no local-completion risk.

Rounds:

1. Failure: prompt-level scoring law is auditable but not machine-enforced.
2. Requirement: `frontier_scorecard` schema with ordinal fields, justifications, visits, UCB bonus,
   concentration share, exploration picks, and stop class.
3. Disposition: tool requirement admitted.
4. `.mod` implication: DynareMCP should consume scorecards for promotion-priority scheduling.
5. Backpropagation: tool-design chapter gains executable acceptance tests.

## CH-CROSS-PHASE10-01: Cross-Package Synthesis

Score justification:
`3/3/3/2/2/2/3/2/2/1`. Synthesis is required by Phase 10, can improve final artifact, unlocks
reader-facing output, affects `.mod` chapter presentation, reduces cross-chapter uncertainty,
moderate exploration, evidence ready, cost moderate, overclaim risk high, and local-completion risk
is controlled by label demotion.

Rounds:

1. Inputs: all node reports plus prior accepted partial packages.
2. Claim audit: thesis-grade still not justified; partial thesis candidate strengthened.
3. Disposition: assemble `partial_thesis_candidate_v3_ucb100`.
4. `.mod` implication: diagnostic portfolio remains useful but unpromoted.
5. Backpropagation: frontier remains open; stop is budget exhaustion, not completion.

