# Node Report: CH-BANK-FULL-01

Node: `CH-BANK-FULL-01`
Primary family: Banking/QE mechanism
Target chapter: Banking and intermediary balance-sheet block
Target class: `chapter_package`
Disposition: `expanded_with_admitted_subclaims`

## Research Question

Can the local C.75/C.76/C.77 banking propositions be deepened into a clearer chapter package while
remaining honest about unresolved C.71 and full old-banker derivation debt?

## Source Witnesses

1. YAML banking lines include C.71-like incentive/supply equation, C.75 banker SDF, C.76 old-banker
   net-worth law, and C.77 new-banker entry law.
2. The prior proposition packet
   `/tmp/dynaremcp_bgs_real_test/04_model_note/research_dossiers/banking_c71_c75_c76_c77/proposition_packet.md`
   admits three local subclaims while keeping the full banking chapter blocked.
3. The diagnostic portfolio includes banking sub-block candidates `bgs-branch-iter02-*` and
   `bgs-branch-iter03-*`.
4. MathDevMCP live check for `theta/gamma*A = gamma*theta*A` returned an unverified equality with
   residual `A*theta*(1 - gamma**2)/gamma`.
5. MathDevMCP live check for the aggregate C.77 residual returned a nonzero symbolic expression,
   confirming the need for restrictive conditions.

## Artifact Deltas

### BANK-DELTA-01: C.75 Sign World Is A Primitive-Derived Ranking, Not A Typo Claim

The deposit-return identity `X_t R^d_t = 1` implies `hat X_t = - r^d_t` under first-order log
deviations. This ranks the YAML-minus world above the extracted plus world, but does not prove a
paper typo because the paper-side witness may still involve notation or extraction ambiguity.

### BANK-DELTA-02: C.76 Leading Factor Is Closed Only For The Tested Sub-Block

The `theta/gamma` versus `gamma*theta` conflict is narrowed to a witness-quality issue for the
tested leading factor. MathDevMCP reports a residual proportional to `A*theta*(1 - gamma**2)/gamma`,
so the two factors are not generically equivalent. The full C.76 term-by-term law remains open.

### BANK-DELTA-03: C.76 Full Law Requires Old-Banker Balance-Sheet Primitive

The old-banker law combines returns on capital, long bonds, liquidity injections, deposits, lagged
net worth, survival, and growth normalization. A chapter proof must derive each term from the
old-banker's beginning-of-period balance sheet and survival rule, not only compare a leading
factor.

### BANK-DELTA-04: C.77 Aggregate YAML World Is Not Generic Alias

Substituting market clearing into the YAML aggregate-entry world leaves a residual containing
household-bank holding wedges and QE shocks. Therefore bank-held and aggregate worlds are not
generic aliases.

### BANK-DELTA-05: C.77 Surviving Worlds

The C.77 YAML aggregate branch survives as one of four explicit worlds:

1. special-case alias under restrictive household/bank/QE conditions;
2. source-generation shortcut;
3. implementation approximation;
4. possible code/source issue.

The node does not choose among these without runtime/source-generation evidence.

### BANK-DELTA-06: C.71 Is The Chapter Gate

C.71 remains the most important banking chapter gate. It links the incentive constraint,
divertibility terms, asset quantities, shadow values, and liquidity injections. The chapter cannot
be accepted until C.71 receives a coefficient-level derivation or a precise blocked proof.

### BANK-DELTA-07: Timing Convention Table

The banking chapter now distinguishes:

| Object | Timing issue | Current status |
| --- | --- | --- |
| `q(-1)+kb(-1)` | beginning-of-period capital holdings | supported in C.76/C.77 witnesses |
| `qb(-1)+bb(-1)` | beginning-of-period bond holdings | supported in C.76/C.77 witnesses |
| `rk`, `rb`, `rd` | realized returns/deposit cost | still needs full old-banker derivation |
| `eps_qe_k`, `eps_qe_b` | QE wedges in aggregate clearing | blocks C.77 generic equivalence |

### BANK-DELTA-08: Diagnostic `.mod` Implication

The dominant banking diagnostic branch remains `bgs-branch-iter03-a` for C.75 minus sign and
paper-bank-held C.77. It is a microscope for the banking mechanism, not a full model.

### BANK-DELTA-09: Rejected World

The generic equivalence world "YAML aggregate C.77 equals paper bank-held C.77 without restrictions"
is rejected. It can only survive under explicit restrictions.

### BANK-DELTA-10: Chapter Package Status

The banking chapter is stronger but not accepted. It has admitted local propositions for C.75,
tested C.76 leading factor, and C.77 non-equivalence, but lacks full C.71 and C.76 primitive
derivations.

## Child Nodes

| Child | Purpose |
| --- | --- |
| `CH-BANK-C71-PROOF-01` | coefficient-level derivation of C.71 from incentive constraint |
| `CH-BANK-C76-OLD-BANKER-01` | term-by-term old-banker balance-sheet derivation |
| `CH-BANK-C77-SOURCE-RUNTIME-01` | explain YAML aggregate C.77 source/runtime behavior |
| `CH-BANK-MOD-03A-BADGES-01` | rank branch `iter03-a` against banking-specific badges |

## Claim Status Changes

- C.77 generic alias world is demoted to rejected unless restrictions are declared.
- C.76 leading-factor conflict is narrowed, but the full C.76 proof remains blocked.
- Banking chapter remains `partial_chapter_package_stronger_but_not_final`.

