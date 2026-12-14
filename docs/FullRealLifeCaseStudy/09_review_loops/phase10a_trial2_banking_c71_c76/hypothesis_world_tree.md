# Trial-2 Banking C.71/C.76 Hypothesis World Tree

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Research-Salvage Question

Can the BGS banking mechanism be represented as a ranked family of candidate worlds, with local
propositions admitted where they are proved and parent-block claims blocked only from final
promotion?

## Top-Level Candidate Worlds

| World | Choices | Main witnesses | Status |
| --- | --- | --- | --- |
| `BANK-W1-DOMINANT-LOCAL` | C.71 locally derived; C.76 locally derived; C.75 negative-sign primitive; C.77 paper bank-held assets | rendered C.71/C.76/C.77 crops, YAML lines 56/64/66, diagnostic branches | `surviving_local_dominant_world` |
| `BANK-W2-YAML-LITERAL` | C.71 YAML; C.76 YAML; C.75 YAML negative sign; C.77 YAML aggregate assets | YAML lines 56/64/66/68; branch iter02-b | `survives_as_implementation_witness_not_primitive_truth` |
| `BANK-W3-PAPER-SIGN` | C.71 derived; C.76 visual; C.75 rendered positive sign; C.77 paper bank-held assets | rendered page 57; branch iter03-c | `review_debt_or_paper_sign_world` |
| `BANK-W4-AGGREGATE-ALIAS` | C.77 aggregate variables are aliases for bank-held variables | YAML line 68 plus imposed alias restrictions | `special_case_only` |
| `BANK-W5-MARKET-CLEARING-SUBSTITUTED` | C.77 aggregate variables arise by substituting market clearing into a bank-held entry law | YAML lines 68, 76, 77 | `survives_only_with_explicit_residual_terms_or_restrictions` |
| `BANK-W6-CBL-SCALE-FORK` | C.71/C.76 CBL variables have hidden scale conventions | rendered C.71 note; YAML lines 56/66 | `review_debt` |

## World Details

### `BANK-W1-DOMINANT-LOCAL`

Assumptions:

- use rendered page crops over lossy text extraction;
- use output-normalized steady-state stocks for YAML coefficients;
- treat CBL in C.71 as an absolute deviation because the paper states its steady state is zero;
- treat C.76 as current realized returns on lagged bank asset positions;
- use the primitive SDF identity to rank the negative C.75 sign above the rendered positive-sign
  reading;
- use bank-held C.77 assets as the primitive new-banker entry law.

Pros:

- C.71 and C.76 have explicit local derivations.
- C.76 `theta/gamma` is visually witnessed and matches YAML.
- C.77 bank-held variables match the page-rendered primitive.
- C.75 negative sign follows from the SDF identity under the local convention.

Cons:

- does not settle the rendered C.75 sign conflict as a final paper typo;
- does not admit global CBL scale and state-space timing;
- does not prove the full model closure, steady state, determinacy, likelihood, or TFP contract.

Status: strongest local candidate, not a corrected banking block.

### `BANK-W2-YAML-LITERAL`

Assumptions:

- YAML lines are treated as the literal implementation witness;
- C.77 aggregate `k,b` are used as written;
- no claim is made that YAML equals the paper primitive.

Pros:

- directly executable as a diagnostic branch source object;
- aligns with the published public YAML file.

Cons:

- YAML C.77 aggregate variables are not generically equivalent to paper bank-held variables;
- YAML may be an implementation shortcut, source-generation artifact, or bug;
- no runtime pydsge validation has been performed.

Status: survives as an implementation witness and diagnostic branch, not as primitive truth.

### `BANK-W3-PAPER-SIGN`

Assumptions:

- rendered paper C.75 positive sign is taken literally;
- C.71 and C.76 use the same local derivations as `BANK-W1`;
- C.77 uses paper bank-held assets.

Pros:

- respects the visible page crop for C.75.

Cons:

- conflicts with the primitive identity `Lambda_t/Lambda_{t-1} * R^d_t = 1`, which implies a
  negative deposit-rate contribution under log deviations;
- requires a hidden sign convention, OCR/rendering issue, or paper typo explanation.

Status: review debt. It is not rejected until all sign-convention worlds are checked, but it is
not the dominant mathematical branch.

### `BANK-W4-AGGREGATE-ALIAS`

Assumptions:

- aggregate variables `k,b` can be read as bank-held variables in the C.77 implementation.

Pros:

- makes YAML C.77 visually close to the paper primitive.

Cons:

- contradicts YAML market clearing unless household and QE residual restrictions are imposed;
- therefore not generic.

Status: special-case world only.

### `BANK-W5-MARKET-CLEARING-SUBSTITUTED`

Assumptions:

- substitute market-clearing equations into C.77 and carry residual terms.

Pros:

- explains exactly what additional terms are needed to turn aggregate variables into bank-held
  variables.

Cons:

- YAML line 68 does not carry those residual terms;
- equivalence requires explicit restrictions on household holdings and QE residuals.

Status: useful diagnostic world; not a literal equivalence proof.

### `BANK-W6-CBL-SCALE-FORK`

Assumptions:

- CBL may be absolute, output-normalized, or data-scaled depending on equation context.

Pros:

- explains why C.71 can use an absolute deviation while C.76 uses `(R-RCBL)/Y*cbl(-1)`.

Cons:

- still needs a global data/measurement contract and variable-scale ledger.

Status: review debt, but not a reason to stop local C.71/C.76 derivation.

## Rejected Or Demoted Worlds

| World | Decision | Reason |
| --- | --- | --- |
| `BANK-C76-GAMMA-THETA-TEXT` | rejected for leading-factor conflict | rendered crop shows `theta/gamma`, so the earlier `gamma*theta` conflict is a text-extraction artifact for the tested sub-block |
| `BANK-C77-GENERIC-EQUIVALENCE` | rejected | aggregate and bank-held C.77 worlds differ by household and QE residuals under market clearing |
| `BANK-C71-ACCOUNTING-ONLY` | demoted | C.71 is not merely accounting; it is a linearized incentive-constraint FOC under the page/YAML witnesses |

## Surviving Worlds For Next Iteration

1. `BANK-W1-DOMINANT-LOCAL`: best local chapter package candidate.
2. `BANK-W2-YAML-LITERAL`: useful implementation witness and possible branch for diagnostic
   `.mod` work.
3. `BANK-W3-PAPER-SIGN`: unresolved C.75 sign node.
4. `BANK-W6-CBL-SCALE-FORK`: unresolved scale/data node.

## Model-Portfolio Implication

The correct output is not one banking model. It is a small portfolio:

- a paper-primitive bank-held branch;
- a YAML-literal implementation branch;
- a sign-convention branch for C.75;
- a CBL-scale branch for C.71/C.76;
- a market-clearing-substituted C.77 branch with explicit residual terms.

Future `.mod` candidates should be named and documented by these branch decisions rather than by a
single "corrected BGS" label.
