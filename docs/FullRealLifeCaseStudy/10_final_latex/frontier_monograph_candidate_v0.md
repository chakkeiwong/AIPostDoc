# BGS Frontier Monograph Candidate v0

Date: 2026-05-17
Status: `frontier_monograph_candidate_v0`
Source case: Boehl, Goy, and Strobel, "A Structural Investigation of Quantitative Easing"

Audience and purpose: this is a reviewer-facing frontier synthesis for deciding the next research
queue. It is meant to help a macro-finance researcher see what has been learned, what remains
uncertain, and what should be tested next. It is not a thesis chapter ready for submission.

## Status And Claim Boundary

This document is not a final thesis-grade reconstruction. It is the best current human-facing
frontier document assembled from the Phase 10a Trial-2 accepted narrow chapter packages.

It is written to make the next audit useful. It explains what is currently understood, what is only
locally proved, what remains a hypothesis world, and what research nodes should be executed next.

Forbidden interpretations:

- this is not a corrected BGS paper;
- this is not a singleton corrected model;
- this is not a production Dynare implementation;
- this is not real-data likelihood/filter validation;
- this is not a TFP-ready implementation;
- this is not the final thesis-grade monograph.

Every substantive claim below uses one of these statuses:

- `proved_local`: derived in the current case-study artifacts under explicit assumptions;
- `cited_witness`: supported by a paper, YAML, data, rendered-page, script, or diagnostic witness;
- `diagnostic`: supported only by a bounded diagnostic artifact;
- `conjecture`: plausible but not yet proved or strongly witnessed;
- `review_debt`: needs deeper derivation, source checking, or principal-investigator review;
- `blocked_from_final`: cannot support final thesis/model/implementation promotion.

## 1. Executive Summary

The BGS case is a real-life research-salvage stress test. The paper, appendix equations, YAML/model
source, final CSV, and diagnostic Dynare branches are treated as noisy witnesses. None is ground
truth. The purpose of the exercise is to design an AI-postdoc workflow that can reconstruct,
derive, compare, and test candidate model worlds while preventing premature claims.

Phase 10a Trial-2 produced ten narrow packages accepted by Claude Code under file-level review:
household, banking, real side, policy/OBC, measurement/data, model atlas, Dynare candidate
portfolio, TFP/likelihood contract, cross-package synthesis, and AI-postdoc tool-design closeout.
Those packages contain real research substance. They also leave broad gaps. The accepted narrow
packages are strong enough to justify a frontier synthesis like this one; the ten-package Trial-2
budget has been used; and final thesis assembly remains blocked until a separate chapter-depth
audit decides which parts require another research round.

The immediate research conclusion is not "BGS is fixed." The conclusion is that a structured
frontier exists. It is now possible to describe candidate worlds, local propositions, forbidden
claims, diagnostic `.mod` candidates, and a precise next research queue.

## 2. Original Model And Economic Mechanism

BGS studies quantitative easing in a structural DSGE environment with household demand,
New-Keynesian real and nominal frictions, financial intermediaries, government and central-bank
balance-sheet objects, and an occasionally binding policy lower bound.

The research-salvage interpretation of the economic mechanism is:

1. Households consume, supply labor, hold deposits, and may hold assets directly depending on the
   model variant.
2. Firms produce with effective capital and labor, with nominal price and wage rigidities.
3. Banks/intermediaries hold capital claims and government bonds, finance these positions with net
   worth and deposits, and face an incentive constraint.
4. Quantitative easing and central-bank liquidity enter by changing the composition or constraints
   on bank balance sheets and therefore spreads and real activity.
5. A lower-bound monetary policy rule can make the policy-rate object non-smooth and
   regime-dependent.

This mechanism is economically coherent at a high level. The forensic difficulty is not the broad
idea. The difficulty is that implementation-quality work requires exact equations, timing,
normalization, data semantics, and state-space ordering. Several paper/YAML/diagnostic witnesses do
not yet agree at that level.

Status: `cited_witness` for the broad BGS mechanism; `blocked_from_final` for a complete corrected
model.

## 3. Notation, Timing, And Measurement Guide

The central notation lesson is that many disputes are not isolated typos. They are timing,
normalization, scaling, or witness-layer disputes.

Important current nodes:

- `gamma`: deterministic gross growth trend used in normalized real equations.
- `h`: external habit parameter.
- `c_t`: consumption object; its exact normalization matters.
- `q_t`, `q_t^b`: capital and bond price deviations.
- `K_b`, `B_b`: bank-held assets.
- `N`, `D`, `L^q`: bank net worth, deposits, and central-bank liquidity.
- `r`, `rn`, `x_bar`: constrained policy rate, notional or shadow rate, and lower bound.

The household habit dispute illustrates the problem. If normalized consumption is

```text
c_t^n = C_t / A_t
```

and trend growth satisfies

```text
A_t = gamma A_{t-1},
```

then lagged consumption in current-trend units is

```text
C_{t-1}/A_t = c_{t-1}^n/gamma.
```

Thus a habit stock `h C_{t-1}` appears as `(h/gamma)c_{t-1}^n` in current normalized units. This
is a local derivation, not a proof of the whole household block.

Status: `proved_local` for the normalization identity; `review_debt` for the full household
notation dictionary.

## 4. Household Frontier

The household package asks whether a narrow subset of C.52-C.57 can be made source-backed and
mathematically auditable. The current answer is yes for local habit-growth and portfolio subclaims,
but no for the full household block.

### Local Habit Result

Under current-trend normalization, lagged habit enters with an `h/gamma` coefficient. This is a
direct consequence of expressing `C_{t-1}` in units of `A_t`.

Status: `proved_local`.

### C.57 Candidate Worlds

The current witnesses imply a narrow conflict:

- C.52 and implementation-side witnesses use an `h/gamma` habit-growth convention.
- The visible C.57 paper witness appears to use `h gamma`.
- YAML and diagnostic branches use `h/gamma`.

If the same normalized consumption variable is used, the `h gamma` and `h/gamma` readings are not
generically equivalent. Equality would require special cases such as zero habit or unit growth.

Current worlds:

| World | Interpretation | Current status |
| --- | --- | --- |
| `C57-TYPO-HGAMMA` | paper C.57 should use `h/gamma` | strong surviving candidate, not final typo claim |
| `C57-HIDDEN-NORMALIZATION` | C.57 may be using a different, unstated consumption normalization | `review_debt` |
| `C57-SOURCE-LAYER` | the visible rendered equation may differ from source TeX or intended notation | `review_debt` |

The final typo claim is blocked because the source-definition and hidden-normalization worlds have
not been fully discharged.

Status: `proved_local` for non-equivalence under shared normalization; `blocked_from_final` for a
definitive typo/correction claim.

### Portfolio Conditions

C.55-C.56 have a candidate primitive route through locally quadratic portfolio-adjustment costs.
This supports a diagnostic interpretation of the household asset conditions. It does not complete
the full stochastic discount factor (SDF), budget, or representative-agent/rule-of-thumb household
(RANK/H2M) aggregation derivation.

Status: `conjecture` to `proved_local` depending on subclaim; broad household chapter remains
`blocked_from_final`.

Next research nodes:

- `RQ-HH-01`: derive candidate utility, budget, SDF, habit, portfolio, and aggregation worlds.
- `RQ-HH-02`: adjudicate C.57 typo, hidden-normalization, and source-layer worlds.

## 5. Banking Frontier

The banking block is central to the QE mechanism because it determines the intermediary balance
sheet, incentive constraint, spreads, and the channel through which central-bank balance-sheet
policy can matter.

### C.71 Incentive Constraint

The accepted narrow banking package derives C.71 as a first-order expansion of the binding
incentive-constraint FOC under explicit normalizations and a zero-steady-state liquidity
assumption. The derivation groups the capital-side, bond-side, net-worth, and liquidity terms and
matches the YAML line-56 structure.

Status: `proved_local` for the local coefficient grouping under stated assumptions.

### C.76 Old-Banker Net Worth

C.76 is locally derivable from an old-banker net-worth law after using the bank balance sheet to
eliminate deposit-stock deviations. Earlier concern over the leading factor was reduced because
the rendered page witness supports `theta/gamma`, matching YAML.

Status: `proved_local` for the local balance-sheet substitution under stated assumptions.

### C.75 And C.77 Remain Frontier Nodes

C.75 remains a settlement/sign world. The primitive SDF route favors the YAML negative-sign world,
but the rendered paper crop remains review debt until settlement conventions or source TeX are
checked.

C.77 remains a branch because the paper appears to use bank-held lagged assets while YAML uses
aggregate assets. This might be an implementation shortcut, a market-clearing alias, a
source-generation artifact, or a code/model bug. It cannot yet be collapsed to one world.

Status: `review_debt` and `blocked_from_final` for C.75/C.77 final claims.

Next research nodes:

- `RQ-BANK-01`: derive C.75 SDF and settlement timing worlds.
- `RQ-BANK-02`: derive C.77 entry-law worlds under bank-held, aggregate, shortcut, and
  source-generation interpretations.

## 6. Real-Side Frontier

The real-side block provides the nonfinancial DSGE backbone: investment adjustment costs, capital
accumulation, utilization, production, marginal cost, and Calvo price/wage dynamics.

### Effective Capital And Production

Effective capital satisfies:

```text
Keff_t = U_t K_{t-1}.
```

Log-linearization gives:

```text
keff_t = u_t + k_{t-1}.
```

Under the notation node `cap=u`, this aligns the paper and YAML witnesses.

Cobb-Douglas production gives the local production form:

```text
y_t = z_t + alpha keff_t + (1-alpha) l_t,
```

with a `Phi_p` normalization or fixed-cost node still requiring review.

Status: `proved_local` for the log-linear identities; `review_debt` for normalization constants.

### Investment And Calvo Debt

C.58 has the recognizable investment-adjustment lag/lead/q structure, but the full
coefficient-level derivation has not been completed. C.67 and C.68 are recognizable Calvo
price/wage objects, but their coefficients require dedicated derivation packets.

Status: `cited_witness` plus `conjecture` for standard-template support; `blocked_from_final` for
full coefficient admission.

Next research nodes:

- `RQ-REAL-01`: investment adjustment-cost coefficient derivation.
- `RQ-REAL-02`: price and wage Calvo coefficient derivation from cited templates.

## 7. Policy, QE, And OBC Frontier

The lower-bound equation C.80 is not an ordinary smooth policy equation. It represents a max or
complementarity object. In this document, OBC means occasionally binding constraint: a constraint
that may bind in some states but not others.

### Max Rule And Complementarity

For real `r`, `rn`, and `x_bar`, the max rule

```text
r = max(x_bar, rn)
```

is equivalent to the typed complementarity system:

```text
r >= x_bar,
r >= rn,
(r-x_bar)(r-rn)=0.
```

Product-zero alone is not equivalent. If `rn > x_bar`, product-zero allows `r=x_bar`, while the max
rule requires `r=rn`.

Status: `proved_local`.

### YAML Placeholder World

YAML `r=rn` appears in a constraint block and should be treated as a source-level runtime
placeholder world, not an unconstrained Taylor-rule equality. A literal `max` branch can fail closed
in translation while still preserving paper semantics as a mathematical object.

Status: `diagnostic` and `review_debt` for runtime validation.

Next research node:

- `RQ-OBC-01`: specify typed OBC runtime fixture and metadata contract.

## 8. Data, Measurement, Likelihood, And TFP Frontier

The final data artifact is concrete, but production data and likelihood readiness are not admitted.

### Final CSV Facts

The final CSV witness has stable observed properties:

```text
sha256 bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows including header: 188
data rows: 187
columns: 17 including date
first data row: 1-apr-73
last data row: 01-Oct-2019
literal blank/NaN cells: zero
```

Status: `cited_witness` and `proved_local` by artifact check.

### Why This Is Not Likelihood Readiness

The final CSV does not prove raw-source transform parity. Production data readiness requires a
statement like:

```text
T(raw, policy) = final_csv.
```

That equality depends on source vintages, frequency conversions, growth-rate losses, scaling, row
drops, fill operations, and observable mapping. Static script inspection found fill/drop operations,
so zero final blanks do not imply no missing-data policy.

The YAML observable block maps only a subset of the final CSV columns. Therefore a likelihood
contract must specify what is included, excluded, or used only diagnostically.

Status: `proved_local` for insufficiency; `blocked_from_final` for production data and likelihood
readiness.

### TFP Contract

TensorFlow Probability (TFP) work should begin only after branch-specific state-space readiness
exists:

```text
x_t = f_theta(x_{t-1}, epsilon_t)
y_t = h_theta(x_t, eta_t)
```

The pilot currently lacks an admitted solved transition, ordered state vector, observation map,
measurement covariance, fixed parameter vector, and reference likelihood target.

Status: `blocked_from_final` for TFP and likelihood readiness; `cited_witness` for the readiness
contract.

Next research nodes:

- `RQ-DATA-01`: raw-source parity and source-vintage docket.
- `RQ-DATA-02`: missingness, observable order, and covariance contract.
- `RQ-TFP-01`: state-space and reference-likelihood gate packet.

## 9. Dynare Diagnostic Candidate Portfolio

The case study contains a diagnostic branch portfolio, not an implementation-ready model.

Current inventory:

- 17 branch reports;
- 14 diagnostic `.mod` files;
- scorecards for multiple tree-search iterations;
- OBC max/product/placeholder diagnostic branches;
- no admitted steady-state, determinacy, OBC runtime, data, or likelihood gates.

The most useful current interpretation is:

| Candidate | Use | Promotion limit |
| --- | --- | --- |
| `bgs-branch-iter07-b` | broad source-backed YAML-parity diagnostic branch | not solved; no runtime gates |
| `bgs-branch-iter05-a` | financial/QE closure slice | real side reduced/exogenous |
| `bgs-branch-iter03-a` | dominant banking sign/world branch | no global closure/data/OBC gates |
| `bgs-branch-iter09-obc-*` | OBC semantics fixtures | no runtime validation |
| `bgs-branch-iter06-c` | real-side frontier | primitive coefficients incomplete |

Status: `diagnostic` for branch usefulness; `blocked_from_final` for production Dynare readiness.

Next research node:

- `RQ-DYN-01`: build branch-specific promotion ladder and allowed safe diagnostics.

## 10. Cross-Package Frontier Synthesis

The accepted narrow packages form a mosaic:

- household local habit/portfolio results;
- banking local C.71/C.76 results;
- real-side local identities and proof-debt map;
- OBC mathematical semantics;
- final CSV and measurement-contract facts;
- branch-conditioned atlas;
- diagnostic `.mod` portfolio, meaning `.mod` files used as test instruments rather than as
  claimed implementations;
- TFP/likelihood readiness contract;
- process-control lessons.

This mosaic justifies a frontier synthesis. It does not justify a final thesis.

The strongest current cross-package result is a negative governance theorem:

```text
narrow accepted local packages
do not imply
corrected full model, production implementation, likelihood readiness, or final thesis.
```

Proof sketch: each final claim requires at least one gate not currently closed: full primitive
derivations, singleton branch choice, runtime OBC semantics, raw data parity, steady state,
determinacy, state-space ordering, covariance, and reference likelihood. Since those gates remain
open, global promotion is invalid.

Status: `proved_local` by gate logic.

## 11. Tool-Design Lessons

The BGS run teaches that prompt discipline is not enough. A future AI-postdoc toolchain needs
objects that make research state explicit and hard to misuse.

A frontier queue is needed because the agent otherwise treats the next plausible action as a
comment rather than as work to execute. Each unresolved equation, data question, or implementation
gate should become a queue item with allowed actions, required artifacts, and a budget.

A branch/world ledger is needed because the right research object is often not one model but a
small family of plausible worlds. For example, C.57 has typo, hidden-normalization, and source-layer
worlds; C.77 has bank-held, aggregate, shortcut, and source-generation worlds. A ledger prevents
the agent from collapsing those worlds too early.

A stop certificate is needed because "next best move" is not a valid stop reason. If frontier
nodes remain, allowed actions exist, and budget remains, stopping is a control error. The system
should be able to say whether it stopped because the budget was exhausted, the frontier was empty,
a permission or safety veto fired, or a final claim would be unsupported.

A stale-acceptance detector is needed because older acceptance matrices can quietly become wrong
after later research. The authoritative state should be recomputed from the latest round closes,
convergence reports, and current research-node ledger.

A claim-status registry and proof-obligation ledger are needed because academic writing fails when
claims blur together. The system should know whether each sentence is proved locally, cited to a
witness, diagnostic only, conjectural, review debt, or blocked from final promotion.

For implementation, a Dynare branch-promotion ladder and data/likelihood readiness contracts are
needed. A diagnostic `.mod` file should not become a production implementation because it parses or
passes a placeholder residual smoke. A final CSV should not become likelihood readiness because it
has no blanks. Each promotion needs its own gate.

Status: `proved_local` as process evidence from the Trial-2 failure-and-remedy loop; `review_debt`
for actual implementation.

Next research/tool node:

- `RQ-TOOL-01`: implement or specify the controller tick, stop certificate, and stale-acceptance
  detector.

## 12. Chapter-Depth Gap Atlas

| Candidate chapter | Current substance | Thesis-grade gap | Reader-facing status | Next research node |
| --- | --- | --- | --- | --- |
| Model overview | frontier mechanism and atlas exist | full self-contained original model exposition | frontier summary only | `RQ-ATLAS-01` |
| Notation/timing | partial dictionaries exist | unified notation/timing/units table | blocked pending synthesis | `RQ-NOTE-01` |
| Household | local habit and portfolio subclaims | full C.52-C.57 primitive derivation and C.57 adjudication | local proof only | `RQ-HH-01`, `RQ-HH-02` |
| Banking | C.71/C.76 local proofs | C.75/C.77 settlement and entry law | local proof only | `RQ-BANK-01`, `RQ-BANK-02` |
| Real side | effective capital, production, and capital identities | investment and Calvo coefficient packets | blocked pending derivation | `RQ-REAL-01`, `RQ-REAL-02` |
| Policy/OBC | max/complementarity semantics | runtime OBC fixture validation | blocked pending runtime validation | `RQ-OBC-01` |
| Data/measurement | final CSV and static script facts | raw parity, missingness, covariance, observables | blocked pending data contract | `RQ-DATA-01`, `RQ-DATA-02` |
| Dynare | diagnostic branch portfolio | steady-state/determinacy/OBC/data gates | diagnostic evidence only | `RQ-DYN-01` |
| TFP/likelihood | readiness contract | transition, observation, covariance, reference target | contract only | `RQ-TFP-01` |
| Tool design | controller requirements | implemented controller and regression fixtures | design requirement only | `RQ-TOOL-01` |

## 13. Research Queue Seed

This seed is intentionally not the final fifteen-node queue. It is the material to be audited into
that queue.

| Node | Research question | Expected artifact |
| --- | --- | --- |
| `RQ-HH-01` | Can the full household block be derived from explicit utility/budget/SDF/portfolio primitives? | household primitive derivation packet |
| `RQ-HH-02` | Which C.57 world survives source, normalization, and equation tests? | C.57 adjudication packet |
| `RQ-BANK-01` | Which C.75 sign/settlement world is internally consistent? | C.75 proof packet |
| `RQ-BANK-02` | Which C.77 entry asset-base world is defensible? | C.77 entry-law packet |
| `RQ-REAL-01` | Which investment adjustment-cost coefficient world matches BGS notation? | C.58 coefficient packet |
| `RQ-REAL-02` | Which price/wage Calvo coefficient worlds survive derivation? | C.67/C.68 packet |
| `RQ-OBC-01` | What typed OBC runtime fixture is needed? | OBC runtime contract |
| `RQ-DATA-01` | What raw-source parity evidence is missing? | source-vintage parity docket |
| `RQ-DATA-02` | What measurement covariance/missingness contract is needed? | measurement contract packet |
| `RQ-DYN-01` | What diagnostics could promote or prune each `.mod` branch? | branch-promotion ladder |
| `RQ-TFP-01` | What state-space contract is required before TFP work? | likelihood readiness packet |
| `RQ-TOOL-01` | What controller operations must be implemented? | AI-postdoc controller specification |
| `RQ-ATLAS-01` | How can the original BGS model be reconstructed as a self-contained equation atlas for readers? | reader-facing original-model atlas |
| `RQ-NOTE-01` | What unified notation, timing, units, and normalization dictionary spans all blocks? | typed notation/timing/measurement dictionary |
| `RQ-CITE-01` | Which source witness supports each substantive claim in the frontier and later thesis chapters? | source-to-claim citation map |
| `RQ-SYN-01` | How should local chapter packages be integrated without promoting them to a corrected singleton model? | synthesis dependency and promotion-boundary map |
| `RQ-SYN-02` | Which candidate worlds are rejected, surviving, or merely ranked across the full package set? | unified branch-state ledger |
| `RQ-WRITE-01` | What prose expansion is needed for a thesis-grade reader-facing chapter draft? | chapter writing expansion plan |
| `RQ-REVIEW-01` | What independent review gates are needed before any thesis-grade label? | chapter-level Claude review protocol |
| `RQ-TOOL-02` | What reusable templates or schemas should future AI-postdoc runs use? | research-agent template backlog |
| `RQ-QUEUE-01` | How should the current seed nodes become a governed fifteen-node Phase 10a budget? | fifteen-node queue and budget file |

## 14. Final Boundary

The current frontier document is useful because it is criticizable. It gives Claude and future
agents a concrete target. It should now be audited chapter by chapter. Audit failures should be
converted into a fifteen-node Phase 10a research queue. Only after the queue adds real derivations,
evidence, or diagnostic tests should a new monograph candidate be assembled.
