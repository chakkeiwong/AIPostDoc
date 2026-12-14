# Proposition Packet: Household Block C.52-C.57

Date: 2026-05-16T15:10:00+08:00
Dossier ID: `household_c52_c57`
Objective class: `research_salvage`
Admission consequence: selected propositions are usable as local subclaims; the full household
chapter remains `blocked_pending_derivation` and `blocked_docket_only`.

## Reader Setup

The household block anchors consumption, habit, labor, deposits, and portfolio choices. In a
Dynare/TFP reconstruction it is not enough to match a few YAML equations: the household objective,
budget constraint, growth normalization, and portfolio adjustment costs must all be explicit. The
subclaims below are useful because they sharpen two disputed objects without pretending the whole
household problem has been derived.

## Proposition 1: C.56 Has A YAML Counterpart Under The Portfolio-Adjustment-Cost Mapping

### Economic Object

C.56 is the household government-bond portfolio condition. Earlier ledger text classified it as
missing a YAML counterpart. Later static witness search found a candidate counterpart in YAML line
35.

### Witnesses

- Paper Appendix C.5 C.56 transcription.
- YAML line 35:
  `pac*BH*bh = (RB/R)*(rb(+1)-rd)`.
- Phase 4 derivation frontier report, task `deriv-c56-household-bond-foc-001`.

### Assumptions And Symbol Mapping

```text
paper kappa       -> YAML pac
paper B_h         -> YAML BH
paper b_{h,t}     -> YAML bh
paper R^b         -> YAML RB
paper R           -> YAML R
paper r^b_{t+1}   -> YAML rb(+1)
paper r^d_t       -> YAML rd
```

### Proposition

Under the mapping above, the C.56 paper-side residual and YAML line 35 residual are the same local
linear equation.

### Proof

The mapped paper expression is

```text
pac * BH * bh = (RB/R) * (rb(+1) - rd).
```

This is syntactically the YAML line 35 witness. Subtracting the mapped paper residual from the YAML
residual gives zero. Therefore the old "no YAML counterpart" classification is rejected for this
specific mapping.

### Conclusion

C.56 can be treated as a mapped household portfolio subclaim. This is not a full household
optimization proof because the primitive budget constraint and portfolio adjustment-cost object have
not yet been derived.

## Proposition 2: The C.57 `h*gamma` And `h/gamma` Readings Are Not Generically Equivalent

### Economic Object

C.57 involves habit or labor normalization. The forensic issue is whether two plausible readings of
the habit-growth term can be treated as the same object.

### Witnesses

- Phase 3d mathematical validation report.
- Phase 3b transcription ledger for C.57.

### Assumptions

1. `h` is a habit parameter or habit-related steady object.
2. `gamma` is the growth normalization object.
3. The two candidate readings are `h*gamma` and `h/gamma`.

### Proposition

The two readings are not generically equivalent.

### Proof

Subtract the second reading from the first:

```text
h*gamma - h/gamma = h*(gamma^2 - 1)/gamma.
```

This expression is zero only under special cases such as `h=0` or `gamma^2=1`. Those are not generic
macro-finance model conditions. Therefore the two readings cannot be silently interchanged.

### Conclusion

The C.57 object remains a normalization/timing branch node. A future derivation must start from
household primitives and growth normalization rather than paper/YAML string matching.

## Why The Household Dossier Remains Blocked

The packet admits C.56 mapping and C.57 non-equivalence as local subclaims, but the household chapter
still lacks:

1. primitive utility and budget-constraint derivation for C.52-C.57;
2. page-crop source packets for C.52-C.57;
3. a resolved habit-growth normalization for C.57;
4. complete portfolio-adjustment-cost derivation and timing.

## Tool-Design Lessons

1. Problem cards must be revisable: C.56 moved from "missing counterpart" to "mapped counterpart"
   after static witness search.
2. MathDevMCP should automatically create non-equivalence certificates for notation/timing
   alternatives like `h*gamma` versus `h/gamma`.
3. ResearchAssistant should attach page crops to every habit/growth equation because one symbol can
   change the model object.
