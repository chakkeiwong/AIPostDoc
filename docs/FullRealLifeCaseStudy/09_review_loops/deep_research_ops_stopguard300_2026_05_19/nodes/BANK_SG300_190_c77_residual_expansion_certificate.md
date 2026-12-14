# BANK-SG300-190: C.77 Residual Expansion Certificate

Date: 2026-05-20
Operation id: `OP-190`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `mathdev_proof_obligation_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

What residual appears if aggregate C.77 replaces bank-held C.77?

## Residual Definition

Ignoring the common `omega/gamma` and lag notation, the aggregate-minus-bank-held asset residual is:

```text
KB_Y*(k-kb) + QB*BB_Y*(b-bb)
```

Using market clearing:

```text
k = KH/K*kh + KB/K*kb + eps_qe_k
b = BH/B*bh + BB/B*bb + eps_qe_b
```

the residual expands to:

```text
KB_Y*(KH/K)*kh + KB_Y*(KB/K - 1)*kb + KB_Y*eps_qe_k
+ QB*BB_Y*(BH/B)*bh + QB*BB_Y*(BB/B - 1)*bb + QB*BB_Y*eps_qe_b
```

## MathDevMCP Certificate

In-run MathDevMCP/SymPy check certified:

```text
KB*(KH_K*kh + KB_K*kb + epsk - kb)
+ QB*BB*(BH_B*bh + BB_B*bb + epsb - bb)
=
KB*KH_K*kh + KB*(KB_K - 1)*kb + KB*epsk
+ QB*BB*BH_B*bh + QB*BB*(BB_B - 1)*bb + QB*BB*epsb
```

Status: `equivalent`.

## Claim Delta

The aggregate C.77 world is not generically identical to the bank-held C.77 world. It requires
household holdings, QE wedges, and sector shares to satisfy an offset restriction.
