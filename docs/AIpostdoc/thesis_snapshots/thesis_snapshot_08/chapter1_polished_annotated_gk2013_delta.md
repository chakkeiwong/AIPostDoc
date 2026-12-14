# Chapter 1 Polished Annotated GK2013 Delta

Date: 2026-06-03

Micro-step:

```text
MS08_CHAPTER1_POLISHED_ANNOTATED_GK2013_RECONSTRUCTION
```

Target:

```text
thesis_snapshot_08.tex
```

## Delta Summary

The existing Chapter 1 was revised in place. No new Snapshot 08 directory was created.

Material Chapter 1 changes:

- added the household objective/budget/labor/SDF setup from GK2013 eqs. (1)-(4);
- added private-security and long-bond return equations before the bank balance sheet;
- expanded bank net-worth timing and banker franchise-value explanation;
- clarified the incentive constraint as a depositor participation constraint;
- expanded the bank-adjusted SDF and spread interpretation, including the `\lambda_t/(1+\lambda_t)` term;
- added binding/slack cases and the `\phi_t` adjusted leverage formula;
- explicitly showed the substitution behind the QE purchase-effect inequality;
- expanded household arbitrage limits with market clearing and the modified bank constraint;
- added minimal DSGE closure equations for production/capital, investment/Tobin's Q, Calvo pricing,
  Taylor/Fisher policy, LSAP shares, resource allocation, and asset supplies;
- added a short handoff section explaining that BGS extends the GK2013 foundation rather than
  replacing it.

Round 2 scope-contamination repair:

- replaced frontmatter status/controller language with a short academic preface;
- removed broad Snapshot/controller/product-governance lessons from reader-facing prose;
- collapsed later material into one short BGS handoff and open-frontiers chapter;
- removed local workflow residue such as YAML-witness and AI-PostDoc benchmark-lane phrasing from
  the rendered body and bibliography note.

## Render Evidence

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error thesis_snapshot_08.tex
```

Build result:

```text
exit code 0
PDF: 12 pages, 214138 bytes
rendered text: 610 lines
```

Warning status:

```text
only duplicate frontmatter/mainmatter page-anchor warning observed
no undefined references after final pass
no fatal/emergency build errors
```

Rendered Chapter 1 evidence:

```text
1.2 Households And The Safe Benchmark
1.3 The Two Returns Banks Hold
1.6 Adjusted Leverage And Aggregate Capacity
1.8 Household Arbitrage Limits
1.9 Minimal DSGE Closure
1.10 How This Foundation Hands Off To BGS
```

Rendered contamination scan:

```text
No rendered hits for: AI-PostDoc, product, controller, snapshot, Snapshot, pydsge, MCMC, HMC,
source_id, code_alignment, foundation_equation_id, governance, capability, YAML,
Status And Reader Contract, Executive Academic Summary, Benchmark Lessons.
```

## Non-Claims

This delta does not certify:

```text
thesis_progress
Snapshot_08_final
executable_validation_passed
BGS_empirical_replication_started
posterior_likelihood_MCMC_HMC_authorized
AI_PostDoc_product_capability
```
