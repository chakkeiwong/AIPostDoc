# Born-Pfeifer Technical Reading And Alignment Plan

Date: 2026-07-13

Status: `TABLE2_RECONSTRUCTION_COMPLETE_COMPOSITE_DEFINITION_AUDIT_IN_PROGRESS_NO_RUNTIME`

Lane: `audit_replicate_controller`

Milestone: `arc_milestone_07_second_paper_generalization_pilot`

## Objective

Build the source, derivation, default, and code-alignment contract for the
selected Born-Pfeifer second pilot, independently reconstruct the paper's
Calvo-to-Rotemberg Table 2 mapping, and resolve the source-level definition
conflict exposed by Gali (2015) Chapter 6 before designing a welfare-table
runtime. Do not execute retrieved MATLAB/Dynare code in this phase.

## Entry Conditions

- Hansen is reviewed complete with limits.
- Born-Pfeifer won the three-candidate selection on information gain and a
  bounded falsifiable route.
- The durable corpus contains the full working paper, supplement, corrigendum,
  current and pre-correction code, and dedicated mapping code.
- Tier A/Tier B local reading, bounded retrieval, independent code, tests, and
  short CPU diagnostics are authorized. Retrieved-code execution remains Tier
  C.

## Skeptical Plan Audit

The attractive corrigendum could bias the lane toward code-error archaeology
while neglecting the paper's scientific mechanism. That would yield a strong
diff but a weak replication. The phase therefore has two ordered obligations:

1. reconstruct the first-order wage-Phillips-curve slope mapping and Table 2;
2. only then freeze the correction-specific Table 4 experiment contract.

Wrong-baseline risks are the EHL/SGU insurance distinction, fixed-cost
definition, labor-tax wedge, and hard-coded `lambda_w`. Proxy risks are static
code agreement and successful formula output being treated as welfare-table
replication. Environment risk is that current code requires Dynare 5+ and the
future order-2 model may behave differently across versions. The audit passes
for reading, derivation, and independent formula reconstruction only.

The smallest veto diagnostic has now run: all 28 printed Table 2 cells match
at two-decimal precision and the largest reconstructed slope-identity residual
is `1.734723475976807e-18`. It also exposed a material calibration-label
inconsistency: Table 2 prints `alpha=0.3`, while its values, the declared labor
share `2/3`, and the dedicated code use `alpha=1/3`. This is retained as a
two-branch result, not silently repaired or promoted to an author-intent claim.

The source audit also found metadata/route hazards before closure: an initial
SGU DOI resolved to a comment rather than the cited model paper, and multiple
metadata-provided or guessed Federal Reserve PDFs resolved to unrelated
papers. They are rejected identities, not evidence inputs. The audit therefore
still passes, but title-page and hash validation are explicit citation vetoes.

### Reopened Audit After The Composite-Definition Finding

The initial Table 4 handoff treated the corrigendum/current-code exponent
assignment as scientifically correct because it matched the corrigendum. That
was a material category error: static alignment to a source does not validate
the source's mathematical definition. Direct inspection of Gali (2015),
Chapter 6, equations (18), (20), and (36), gives the composite log-inflation
measure

```text
[lambda_w * pi_price + lambda_p * pi_wage] / (lambda_p + lambda_w).
```

Those cross-weights cancel the real-wage-gap terms in equations (18) and (20)
exactly. The corrigendum and current code instead use same-slope weights,
which leave normalized real-wage-gap coefficient `lambda_p-lambda_w` whenever
the slopes differ. The historical/pre-fix code matches Gali's cross-weight
definition, while the current code matches the corrigendum.

This finding does not overturn the independent Table 2 result. It does veto
the one-definition Table 4 plan and all unqualified `correct`/`erroneous`
labels. The audit passes only for a source-neutral definition diagnostic,
durable result closeout, and a two-definition runtime design. It does not pass
for retrieved-code execution or for a claim that the corrigendum is wrong;
the published article equation remains unavailable as a durable PDF through
the inspected public publisher route.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Do the paper's mapping equations reproduce Table 2, and which of the Gali cross-weight and corrigendum/current same-slope definitions has the claimed Phillips-curve cancellation property? |
| Baseline | Direct source derivation from WP51 equations (2.14), (2.20)-(2.23), and (3.5), not output from retrieved code. |
| Comparator | Pinned `wage_pc` formula implementation and reported Table 2; current/pre-fix welfare code only for static alignment. |
| Primary criterion | Independent implementation reproduces the declared Table 2 cells after each source/default row is resolved, with formula-identity checks at machine precision and reported-value checks at their printed precision. |
| Vetoes | wrong EHL/SGU factor, wrong fixed-cost base, wrong tax sign, unresolved Table 2 calibration, formula residual above tolerance, source/code version conflation, normative definition labels, or a Table 4 plan that tests only one definition. |
| Explanatory only | citations, code comments, repository provenance, and successful static parsing. |
| Not concluded | which definition the inaccessible published article actually prints beyond the corrigendum's report, whether the corrigendum is wrong, welfare validity, Table 4 reproduction, runtime compatibility, global Calvo/Rotemberg equivalence, exact replication, or product capability. |
| Artifact | PI reading note, equation/default/code inventory, independent mapping code/tests/results, and a separate runtime plan or blocker. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| `theta_w=0.75` | paper Table 2 and dedicated code | four-quarter expected-duration benchmark under `1/(1-theta_w)` | duration/probability convention reversed | source-anchor and duration test | reviewed baseline |
| `beta=0.99` | paper/code Table 2 baseline | quarterly benchmark | annual/quarterly mismatch | reproduce printed baseline | baseline |
| `tau_n=0.21` | paper numerical section/code | stated mean U.S. effective labor tax | gross/net wedge sign reversed | monotonicity test and source algebra | reviewed Table 2 baseline; empirical construction not re-estimated |
| EHL elasticity factor | paper eqs. (2.14), (2.23) | central insurance distinction | EHL/SGU labels swapped | analytic ratio test | primary mechanism |
| fixed-cost branch | paper eq. (2.21) | changes wage-bill share | goods/wage elasticity subscript ambiguity | two-branch unit test | reviewed mapping branch with ambiguity logged |
| `lambda_w` in welfare code | current code | links later model variants at fixed WPC slope | inherited magic constant inconsistent with declared calibration | independently compute it | derived match; absolute residual `4.53e-16` |
| Gali cross-weight definition | Gali (2015), Chapter 6, eqs. (18), (20), (36) | exact cancellation benchmark for the cited model | source notation or sign copied incorrectly | symbolic coefficient check plus exact source anchors | reviewed mathematical comparator |
| corrigendum/current same-slope definition | 2025 corrigendum eq. (5.6) and current code | required source/result-alignment branch | mistaken promotion from source agreement to mathematical correctness | compare its residual to the Gali cancellation identity | source-defined comparator, not a correctness default |
| future Table 4 scope | reopened audit | four wage-setting/insurance blocks times strict/flexible targeting for each definition | one definition or weak invariant controls predetermine the answer | static 16-case graph plus price/wage invariants before runtime | planned two-definition diagnostic, not authorized runtime |

## Required Work

1. [complete] Finish depth-1 citation closure only for imported mapping and
   welfare blocks, with rejected-identity rows for false metadata routes.
2. [complete] Complete stable equation, notation, derivation-obligation, and
   code-block rows for the primary questions.
3. [complete] Implement the mapping independently in repository-local Python
   without calling retrieved MATLAB code.
4. [complete] Test formula identity, EHL/SGU ratios, labor-tax monotonicity,
   fixed-cost branches, and printed Table 2 values.
5. [complete] Compute the current code's exact `lambda_p`, `lambda_w`, and
   composite weights from declared inputs.
6. [in progress] Derive Gali equations (18), (20), and (36), replace normative
   target labels with source-neutral identifiers, and preserve the original
   Table 2 run unchanged while creating a version-2 definition-audit run.
7. [pending] Complete the corpus manifest, citation/default/notation and
   derivation ledgers, and write one consolidated result with separate
   engineering, numerical, and scientific ledgers.
8. [pending review] Obtain one bounded read-only material review of the
   derivation and result; repair only concrete scientific or correctness
   findings.
9. [pending] Draft the later Table 4 runtime plan with both target definitions,
   16 composite cases, price/wage invariants, environment, expected wall time,
   and an explicit Tier C approval boundary.

## Version-2 Diagnostic Command

```bash
CUDA_VISIBLE_DEVICES=-1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/born_pfeifer_table2_mapping.py \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table2_mapping_v2_definition_audit_2026_07_13/full
```

This is deterministic repository-local Python. It must not import or invoke
MATLAB, Octave, Dynare, or any retrieved runner. The prior `full/` run and its
three hashes are immutable evidence and must remain byte-identical.

## Pre-Mortem

- The diagnostic could pass because code and tests repeat the same swapped
  labels. The defense is an explicit coefficient derivation from signed Gali
  equations, not string matching alone.
- The run could preserve Table 2 while silently changing its comparator. The
  defense is all 28 printed cells plus the old artifact hashes.
- A future runtime could reproduce corrected Table 4 merely because it runs
  current code. That would establish source/result alignment only; the two
  definitions and Gali cancellation veto remain separate.
- Failure under one target could be a Dynare-version or second-order solver
  issue. Price/wage invariants and a one-case preflight must classify those
  failures before expanding the graph.

## Checks

- source anchors resolve to the captured PDFs/text;
- current and pre-fix code hashes remain unchanged;
- independent mapping tests pass without MATLAB/Dynare imports;
- the Gali cross-weight residual is zero and the same-slope residual equals
  `lambda_p-lambda_w` at machine precision;
- the original durable Table 2 artifacts retain their recorded hashes;
- every reported number records formula inputs and printed-precision rule;
- Audit-Replicate mission control validates;
- focused frontier tests and `git diff --check` pass;
- one material review is used before promoting the technical alignment result.

## Forbidden Claims And Actions

- Do not run retrieved `.m` or `.mod` files in this phase.
- Do not install packages, use GPU, run a broad sweep, or start a command
  expected to exceed 15 minutes.
- Do not call static code agreement replication or welfare validation.
- Do not claim the corrigendum proves all qualitative conclusions unchanged.
- Do not call either target `correct` or `erroneous` without a qualified source
  prefix, and do not claim the corrigendum is wrong from this static audit.
- Do not edit another lane, publish, commit/push, or promote product/default
  claims.

## Handoff And Stop Conditions

Hand off to the bounded Table 4 runtime decision only when the Table 2 result
passes, both target definitions are source-bound, the 16-case graph is
complete, and invariant/veto diagnostics are predeclared. Stop only for a
material source ambiguity that prevents a source-neutral experiment, a failed
mapping that cannot be classified after bounded repair, an overlapping
concurrent edit, or a Tier C action. A Tier C stop must preserve the finished
independent result and ask only for the specific runtime authority still
needed.
