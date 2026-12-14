# MS07 Model Reconstruction From Accepted Substrate

Date: 2026-06-01
Micro-step: `MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE`
Primary foundation: `PF-BGS-001` / `SRC-BGS-001` / GK2013 two-asset LSAP benchmark
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

This is a model reconstruction artifact. It is not thesis prose, not reader-facing foundation
prose, not a literature review, not Snapshot material, not executable validation, not empirical
replication, and not AI-PostDoc product-capability evidence.

The accepted input substrate is:

```text
68 base source-grounded units
+ 38 accepted GK2013 explanatory delta units
= 106 accepted source-grounded equation/derivation units
```

The point of MS07 is to turn that substrate into a coherent benchmark mechanism map. The point is
not to add new counted equations, pad the ledger, or authorize downstream prose.

## Reconstruction Decision

The reconstructed benchmark model is:

```text
GK2013 two-asset LSAP model with constrained banks and household arbitrage limits
```

This is the primary economic benchmark for BGS because it supplies the bank balance-sheet
constraint, private-security and long-government-bond return wedges, central-bank purchase
channel, and limits-to-arbitrage logic that BGS later embeds in a SW-style empirical DSGE and ZLB
estimation environment.

Boundary:

| layer | status in MS07 | evidence |
| --- | --- | --- |
| GK2013 | primary foundation | `selected_primary_foundation.md`; `SEQ-GK2013-001` through `SEQ-GK2013-043`; `SEQ-GK2013-D069` through `SEQ-GK2013-D106` |
| SW2007 | extension macro backbone | `EXT-SW-001`; `SEQ-SW2007-001` through `SEQ-SW2007-009` |
| BGS | target extension | `EXT-BGS-001`; `SEQ-BGS-001` through `SEQ-BGS-009`; BGS YAML static witness |
| GI/Boehl/OBC/EnKF/pydsge | method/no-run boundary | `SEQ-GI2015-001`; `SEQ-BS2020-001`; `SEQ-BS2020-002`; `SEQ-BOEHL2021-001`; `SEQ-CODE-001` |

## Mechanism Skeleton

The model has one central economic chain:

```text
household SDF
-> bank balance sheet and retained net worth
-> banker value and incentive constraint
-> bank-adjusted SDF and spread FOCs
-> adjusted leverage/portfolio restriction
-> aggregate net-worth dynamics
-> central-bank asset purchases and market clearing
-> QE purchase-effect inequality
-> household arbitrage limits
-> capital, pricing, policy, resource, and market-clearing closure
```

If any link is missing, the BGS foundation is not reconstructible. The accepted MS06D delta was
needed because the earlier substrate named many links but did not make the chain retellable.

## Block A: Household SDF And Safe-Rate Pricing

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| household utility, budget, labor FOC | `SEQ-GK2013-001` to `SEQ-GK2013-003` | `DER-DU-003` to `DER-DU-005` | no direct GK code |
| household SDF and safe Euler | `SEQ-GK2013-004` | `DER-DU-006` | `ALIGN-007` |

Reconstruction:

The household supplies the stochastic discount factor used by both ordinary asset pricing and the
banker objective. The safe asset satisfies the household Euler condition, while the bank's risky
asset FOCs will use a bank-augmented SDF once continuation value matters. This separation is
important: spreads in GK2013 are not introduced by assuming an exogenous wedge; they come from the
banking constraint after the household SDF has already priced the safe return.

Minimal reconstruction equations:

```text
E_t Lambda_{t,t+1} R_{t+1} = 1
Lambda_{t,t+1} = beta u_{C,t+1}/u_{C,t}
```

These equations anchor the safe-rate benchmark against which the bank spread equations are later
measured. They do not by themselves produce QE non-neutrality.

## Block B: Bank Balance Sheet, Returns, And Net-Worth Timing

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| private-security return | `SEQ-GK2013-005`; `SEQ-GK2013-D102` | `DER-DU-007`; `DER-DU-102` | `ALIGN-004` |
| long-government-bond return | `SEQ-GK2013-006` | `DER-DU-008` | `ALIGN-006` |
| individual bank balance sheet | `SEQ-GK2013-007` | `DER-DU-009` | `ALIGN-002` |
| individual net-worth law | `SEQ-GK2013-008` | `DER-DU-010` | `ALIGN-010` |
| banker value recursion and timing | `SEQ-GK2013-009`; `SEQ-GK2013-D069` to `SEQ-GK2013-D071` | `DER-DU-011`; `DER-DU-069` to `DER-DU-071` | `ALIGN-003` plus no direct GK code rows |

Reconstruction:

A bank holds private securities and long-term government bonds. It funds them with internal net
worth and deposits. Net worth is not a passive stock: it is the accumulated result of past risky
asset returns net of deposit repayments. This timing is why a bad asset-return realization tightens
future intermediation capacity.

Core identities:

```text
Q_t s_t + q_t b_t = n_t + d_t
n_t = R^k_t Q_{t-1}s_{t-1} + R^b_t q_{t-1}b_{t-1} - R_t d_{t-1}
```

The banker objective is expected terminal wealth:

```text
V_t = E_t sum_{i>=1} (1-sigma) sigma^{i-1} Lambda_{t,t+i} n_{t+i}
```

The survival and exit weights are not decorative. They are the source of franchise value: a
continuing banker values one more unit of net worth because it relaxes future portfolio capacity,
while an exiting banker pays net worth back to the household.

## Block C: Incentive Constraint, Bank SDF, And Spread FOCs

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| incentive constraint | `SEQ-GK2013-010`; `SEQ-GK2013-D072` | `DER-DU-012`; `DER-DU-072` | `ALIGN-003` |
| augmented bank SDF | `SEQ-GK2013-011`; `SEQ-GK2013-D073` | `DER-DU-013`; `DER-DU-073` | `ALIGN-009` |
| Omega and marginal value of net worth | `SEQ-GK2013-017`; `SEQ-GK2013-D074` to `SEQ-GK2013-D076` | `DER-DU-019`; `DER-DU-074` to `DER-DU-076` | `ALIGN-009` |
| spread FOCs | `SEQ-GK2013-012`; `SEQ-GK2013-013`; `SEQ-GK2013-D077`; `SEQ-GK2013-D078` | `DER-DU-014`; `DER-DU-015`; `DER-DU-077`; `DER-DU-078` | `ALIGN-004`; `ALIGN-005` |
| relative return relation | `SEQ-GK2013-014`; `SEQ-GK2013-024`; `SEQ-GK2013-D079` | `DER-DU-016`; `DER-DU-026`; `DER-DU-079` | `ALIGN-005` |
| slack/binding cases | `SEQ-GK2013-025`; `SEQ-GK2013-D080`; `SEQ-GK2013-D081` | `DER-DU-027`; `DER-DU-080`; `DER-DU-081` | no direct GK code; `ALIGN-004`; `ALIGN-016` |

Reconstruction:

Depositors will fund the bank only if the banker's continuation value is at least the value the
banker can divert:

```text
V_t >= theta Q_t s_t + Delta theta q_t b_t
```

Private securities are easier to divert than government bonds. The parameter `Delta` therefore
scales the government-bond term. When the incentive constraint binds, a multiplier `lambda_t`
appears in the bank's asset FOCs. The bank prices risky assets with:

```text
tilde Lambda_{t,t+1} = Lambda_{t,t+1} Omega_{t+1}
Omega_{t+1} = 1 - sigma + sigma partial V_{t+1}/partial n_{t+1}
```

The key spread restrictions are:

```text
E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1}) =
  [lambda_t/(1+lambda_t)] theta

E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1}) =
  Delta [lambda_t/(1+lambda_t)] theta
```

Thus:

```text
E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1}) =
  Delta E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})
```

Common-sense interpretation: if the bank constraint is slack, `lambda_t=0` and discounted excess
returns vanish. If it binds, both spreads are positive, but the government-bond spread is smaller
by `Delta`. This relation is the reason a bond purchase is not mechanically equivalent to a
private-security purchase in the GK2013 benchmark.

## Block D: Leverage Restriction And Aggregate Bank Net Worth

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| individual adjusted portfolio restriction | `SEQ-GK2013-015`; `SEQ-GK2013-D082` | `DER-DU-017`; `DER-DU-082` | `ALIGN-003` |
| maximum adjusted leverage | `SEQ-GK2013-016`; `SEQ-GK2013-D083` | `DER-DU-018`; `DER-DU-083` | `ALIGN-003` |
| aggregate bank constraint | `SEQ-GK2013-018`; `SEQ-GK2013-D084` | `DER-DU-020`; `DER-DU-084` | `ALIGN-003`; `ALIGN-012` |
| aggregate net-worth motion and amplification | `SEQ-GK2013-019`; `SEQ-GK2013-D085`; `SEQ-GK2013-D086` | `DER-DU-021`; `DER-DU-085`; `DER-DU-086` | `ALIGN-010` |

Reconstruction:

The incentive constraint can be rewritten as an adjusted portfolio restriction. When binding:

```text
Q_t s_t + Delta q_t b_t = phi_t n_t
```

with:

```text
phi_t =
E_t tilde Lambda_{t,t+1} R_{t+1}
/
[theta - E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})]
```

Aggregation gives:

```text
Q_t S^p_t + Delta q_t B^p_t <= phi_t N_t
```

This is the model's balance-sheet capacity constraint. It says the banking sector's ability to
hold adjusted assets depends on total bank net worth and the endogenous leverage multiplier. Net
worth evolves with levered returns and entrant transfers:

```text
N_t =
sigma[(R^k_t-R_t)Q_{t-1}S^p_{t-1}/N_{t-1}
     +(R^b_t-R_t)q_{t-1}B^p_{t-1}/N_{t-1}
     +R_t]N_{t-1}+X_t
```

Mechanism implication: asset-return losses lower `N_t`; lower `N_t` tightens the aggregate
portfolio constraint; tighter capacity raises excess returns; higher excess returns raise the cost
of capital and depress investment. This is the financial accelerator part of the benchmark.

## Block E: Central-Bank LSAP Mechanism

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| central-bank balance sheet | `SEQ-GK2013-020`; `SEQ-GK2013-D087` | `DER-DU-022`; `DER-DU-087` | `ALIGN-012` |
| asset market clearing without household holdings | `SEQ-GK2013-021`; `SEQ-GK2013-022`; `SEQ-GK2013-D088` | `DER-DU-023`; `DER-DU-024`; `DER-DU-088` | `ALIGN-012` |
| purchase-effect inequality | `SEQ-GK2013-023`; `SEQ-GK2013-D089` | `DER-DU-025`; `DER-DU-089` | `ALIGN-012` |
| slack and binding purchase cases | `SEQ-GK2013-025`; `SEQ-GK2013-D090`; `SEQ-GK2013-D091` | `DER-DU-027`; `DER-DU-090`; `DER-DU-091` | no direct GK code; `ALIGN-012`; `ALIGN-004` |
| asset-type potency | `SEQ-GK2013-024`; `SEQ-GK2013-D092` | `DER-DU-026`; `DER-DU-092` | `ALIGN-005`; `ALIGN-012` |

Reconstruction:

The central bank can buy private securities and long-term government bonds and issue safe short
liabilities:

```text
Q_t S^g_t + q_t B^g_t = D^g_t
S_t = S^p_t + S^g_t
B_t = B^p_t + B^g_t
```

Substituting these market-clearing conditions into the aggregate bank constraint yields the central
purchase-effect inequality:

```text
Q_t S_t <= phi_t N_t + Q_t S^g_t + Delta(q_t B^g_t - q_t B_t)
```

This is the core QE benchmark for BGS. It says central-bank purchases can support total demand for
private securities when the banking system is balance-sheet constrained. The coefficients also
explain asset-type potency:

- a private-security purchase enters directly through `Q_t S^g_t`;
- a government-bond purchase frees bank capacity only through the `Delta q_t B^g_t` term;
- if `Delta=0`, bond purchases do not free private intermediation capacity in this channel;
- if bank constraints are slack, private intermediation adjusts and purchases are neutral except
  for intermediation costs.

This is a mechanism reconstruction, not a welfare or empirical claim. The artifact does not run a
model, compute impulse responses, or validate magnitudes.

## Block F: Household Direct Holdings And Limits To Arbitrage

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| household transaction-cost budget terms | `SEQ-GK2013-D093` | `DER-DU-093` | `ALIGN-011`; `ALIGN-013` |
| household private-security demand | `SEQ-GK2013-026`; `SEQ-GK2013-D094` | `DER-DU-028`; `DER-DU-094` | `ALIGN-013` |
| household bond demand | `SEQ-GK2013-026`; `SEQ-GK2013-D095` | `DER-DU-028`; `DER-DU-095` | `ALIGN-013` |
| markets with household holdings | `SEQ-GK2013-027`; `SEQ-GK2013-D096` | `DER-DU-029`; `DER-DU-096` | `ALIGN-012` |
| bank constraint net of household holdings | `SEQ-GK2013-028`; `SEQ-GK2013-D097` | `DER-DU-030`; `DER-DU-097` | `ALIGN-012` |
| arbitrage elasticity limits | `SEQ-GK2013-D098` | `DER-DU-098` | `ALIGN-013` |

Reconstruction:

GK2013 does not require households to be completely absent from security markets. It allows direct
holdings subject to convex transaction costs. The resulting demands are:

```text
S^h_t = S^h + E_t Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})/kappa
B^h_t = B^h + E_t Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})/kappa
```

Total markets become:

```text
S_t = S^p_t + S^h_t + S^g_t
B_t = B^p_t + B^h_t + B^g_t
```

and the bank-capacity restriction is rewritten net of household holdings:

```text
Q_t(S_t-S^h_t) <= phi_t N_t + Q_t S^g_t + Delta q_t[B^g_t-(B_t-B^h_t)]
```

Common-sense role: if households can arbitrage freely, central-bank purchases are offset by
household portfolio responses. If household arbitrage is very costly, the banking constraint
matters more. Thus QE non-neutrality requires limited arbitrage by both banks and households.

## Block G: Minimal DSGE/NK Closure

Accepted substrate:

| function | source-equation IDs | derivation IDs | alignment |
| --- | --- | --- | --- |
| production, labor demand, capital payoff | `SEQ-GK2013-029` to `SEQ-GK2013-031`; `SEQ-GK2013-D102` | `DER-DU-031` to `DER-DU-033`; `DER-DU-102` | `ALIGN-004`; `ALIGN-014` |
| capital accumulation and capital producer | `SEQ-GK2013-032` to `SEQ-GK2013-034`; `SEQ-GK2013-D099` to `SEQ-GK2013-D101` | `DER-DU-034` to `DER-DU-036`; `DER-DU-099` to `DER-DU-101` | `ALIGN-015`; `ALIGN-016` |
| Calvo pricing | `SEQ-GK2013-035`; `SEQ-GK2013-D103` | `DER-DU-037`; `DER-DU-103` | `ALIGN-017` |
| fiscal and conventional monetary policy | `SEQ-GK2013-036` to `SEQ-GK2013-038`; `SEQ-GK2013-D104` | `DER-DU-038` to `DER-DU-040`; `DER-DU-104` | `ALIGN-018`; `ALIGN-019`; `ALIGN-007` |
| LSAP rule, resource constraint, market clearing | `SEQ-GK2013-039` to `SEQ-GK2013-043`; `SEQ-GK2013-D105`; `SEQ-GK2013-D106` | `DER-DU-041` to `DER-DU-045`; `DER-DU-105`; `DER-DU-106` | `ALIGN-012`; `ALIGN-014`; `ALIGN-020` |

Reconstruction:

The financial block becomes a DSGE benchmark only after it is closed with production, capital
accumulation, investment adjustment costs, price rigidity, policy, resource allocation, and market
clearing. The closure is minimal relative to BGS: it is sufficient to connect spreads to investment,
output, inflation, and policy, but it does not include the full SW/BGS empirical medium-scale
machinery.

Core closure roles:

```text
K_{t+1}=xi_{t+1}[I_t+(1-delta)K_t]
Q_t = marginal investment cost plus dynamic adjustment terms
retail CES and Calvo pricing generate nominal rigidity
Taylor/Fisher equations define conventional policy baseline
S^g_t = phi^s_t S_t, B^g_t = phi^b_t B_t define LSAP shares
Y_t = C_t + [1+f(I_t/I_{t-1})]I_t + G + Phi_t
S_t = I_t + (1-delta)K_t, B_t = B
```

This closure is what keeps the reconstruction from being merely a partial-equilibrium banking
story. It also marks where BGS later swaps in a richer SW-style macro block.

## BGS Extension Boundary

BGS should be read as an extension of the reconstructed benchmark, not as the benchmark itself:

```text
GK2013 constrained-bank two-asset QE mechanism
+ SW2007 medium-scale macro frictions
+ BGS liquidity injections and Fed balance-sheet observables
+ ZLB/OBC solution and Bayesian estimation machinery
```

Accepted extension evidence:

| extension | evidence rows | status |
| --- | --- | --- |
| SW macro backbone | `SEQ-SW2007-001` to `SEQ-SW2007-009` | extension backbone, not primary |
| BGS bank/policy/nonfinancial/financial blocks | `SEQ-BGS-003` to `SEQ-BGS-009` | target extension, not primary |
| OBC/EnKF/pydsge/posterior methods | `SEQ-GI2015-001`; `SEQ-BS2020-001`; `SEQ-BS2020-002`; `SEQ-BOEHL2021-001`; `SEQ-CODE-001` | method/no-run boundary |

Static code evidence exists through BGS YAML and replication files, but MS07 does not run them.
`executable_code_registry.md` and `foundation_to_code_alignment.md` remain static/no-run
witnesses only.

## Retellability Check

A junior PI should now be able to explain the benchmark as follows:

1. The household SDF prices the safe return.
2. Banks hold private securities and long-term government bonds using net worth and deposits.
3. Depositors limit funding because bankers can divert a fraction of assets.
4. The incentive constraint gives net worth franchise value and introduces the bank-adjusted SDF.
5. When the constraint binds, private-security and government-bond spreads become positive.
6. Government-bond spreads are smaller by `Delta` because bonds are less divertible.
7. The bank's adjusted asset capacity is bounded by `phi_t N_t`, so losses to net worth reduce intermediation capacity.
8. Central-bank purchases can relax the effective private intermediation shortage because the central bank is not balance-sheet constrained.
9. Private-security purchases act more directly than bond purchases; bond purchases work only through the `Delta` channel.
10. Household arbitrage can offset purchases; QE has force only when both bank and household arbitrage are limited.
11. The capital, pricing, policy, resource, and market-clearing blocks transmit financing conditions to macro outcomes.
12. BGS adds empirical SW-scale frictions, ZLB/OBC methods, liquidity injections, observables, and posterior machinery on top of this mechanism.

This is the common-sense model spine needed before reader-facing foundation exposition.

## Internal Consistency Checks

| check | verdict | evidence |
| --- | --- | --- |
| exactly one primary foundation controls the reconstruction | PASS | `PF-BGS-001`, GK2013 |
| accepted 106-unit substrate used | PASS | base MS04-MS06 plus accepted MS06D delta rows are cited by block |
| source registry substituted for reconstruction | BLOCKED | blocks reconstruct mechanism dependencies, not only rows |
| equation count padding | BLOCKED | no new unit count is claimed in MS07 |
| SW/BGS/method rows replacing GK2013 primary mechanism | BLOCKED | extension rows are boundary-mapped only |
| static code alignment overclaimed as executable validation | BLOCKED | no-run certificate remains binding |
| thesis or foundation prose started | BLOCKED | this markdown is local reconstruction/audit substrate |

## MS07 Verdict For Review

```text
MS07_MODEL_RECONSTRUCTION_READY_FOR_REVIEW
```

Acceptance of this artifact, if granted, may mean only:

```text
MS07_MODEL_RECONSTRUCTION_ACCEPTED_LOCAL_MICRO_STEP_ONLY
```

It may not mean:

```text
reader_facing_foundation_ready
literature_review_ready
foundation_chapters_ready
thesis_progress
Snapshot_08_authorized
executable_validation_passed
posterior_likelihood_MCMC_HMC_authorized
benchmark_completion_claim
product_capability_acceptance
```

Candidate next frontier after MS07 acceptance:

```text
MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_FROM_ACCEPTED_RECONSTRUCTION
```

That next frontier is not authorized by this file alone. It requires the MS07 review close record.
