# L64C Fallback Boundary

Date: 2026-06-12

Branch:

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

Status:

```text
RETAINED_UNRESOLVED_PLACEHOLDER_BRANCH
```

## Why L64C Remains Live

L64A is coherent under the deposit Euler reconstruction and official/local YAML. L64B preserves the
visible printed-positive C.75 witness. Neither branch is source-certified because no source TeX,
source-generation path, author note, erratum, or line-level repository explanation has adjudicated
the conflict.

L64C therefore remains the fallback branch for a future no-run or runtime entry gate that cannot
choose a sign without crossing a scientific judgment boundary.

## Placeholder Representation

The conservative branch can be represented as:

```text
OM * omeg_t
= s64 * OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t),

s64 in {-1, +1}.
```

where:

```text
s64 = -1  -> L64A official-code/Euler branch
s64 = +1  -> L64B printed-positive stress branch
```

## When To Use L64C

Use L64C instead of promoting either sign when:

- a candidate surface would otherwise hide the C.75 conflict;
- a downstream authoring plan cannot carry branch metadata;
- a reviewer asks whether line 64 is source-certified;
- new source material confirms the conflict exists but does not adjudicate it;
- runtime/model-file work is proposed before branch metadata can survive.

## What Would Demote L64C

L64C can be demoted only if a stronger artifact resolves the conflict, for example:

- source TeX/source-generation evidence showing the printed sign is a typographic error;
- author erratum or official note explaining the sign;
- repository history with line-level sign rationale;
- a reviewed derivation showing the positive printed sign is compatible with the Euler identity
  under a stated normalization;
- an authorized runtime/model-file gate that carries both branches and shows one is infeasible for
  a reason that is not merely solver/debugging noise.

## Boundary Verdict

```text
L64C_RETAINED_AS_FALLBACK_BOUNDARY
L64C_NOT_SELECTED_FOR_FIRST_EXPANSION_AFTER_THIS_PACKAGE
L64C_REQUIRED_FOR_NON_OVERCLAIMING_UNTIL_SOURCE_OR_AUTHORIZED_RUNTIME_GATE_ADJUDICATES
```
