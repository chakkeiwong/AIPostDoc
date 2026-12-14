# D29 L68 Source Versus YAML Intent Test

Date: 2026-06-18

## Question

Can local source authority promote:

```text
L68-A_BANK_HELD_KB_BB
```

over:

```text
L68-B_YAML_TOTAL_K_B
```

for a final BGS model claim?

## Evidence Supporting L68-A

The L68 witness package favors L68-A for source-static planning:

- C.25 and C.77 point to banking-sector holdings and C.77 bank-held bases.
- Adjacent YAML line 66 uses bank-held `kb(-1)` and `bb(-1)` for old-bank net
  worth.
- YAML lines 76-77 distinguish total `k,b` from holder-specific and QE
  quantities, so total and bank-held quantities are not generic aliases.
- The static diagnostic says the bank-held versus total branch difference is
  generally nonzero.
- D17/D21/D23 show L68-B has modest/material runtime signatures, especially in
  QE/asset-base related mechanism probes.

## Evidence Preventing Demotion Of L68-B

L68-B cannot be demoted locally because YAML line 68 explicitly uses total
`k(-1)` and `b(-1)`, and the local package does not adjudicate whether this is
an implementation intent, a source-generation artifact, or an error. The
line-68 package forbids a YAML bug claim and keeps L68-B as a YAML-faithful
comparator.

## Verdict

```text
FAIL_TO_DEMOTE_L68B
L68A_REMAINS_SOURCE_STATIC_PLANNING_LEAD
L68B_RETAINED_YAML_TOTAL_ASSET_COMPARATOR
NO_YAML_BUG_CLAIM
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
```

## Consequence

L68-A can remain the planning-leading branch, but a singleton final BGS model
cannot delete L68-B without stronger implementation-intent/source-generation
evidence or an explicit scientific decision to publish a finite-family endpoint.
