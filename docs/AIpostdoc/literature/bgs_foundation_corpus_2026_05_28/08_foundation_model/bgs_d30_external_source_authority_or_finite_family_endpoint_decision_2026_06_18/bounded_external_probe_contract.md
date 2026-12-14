# D30 Bounded External Probe Contract

Date: 2026-06-18

## Decision

D30 authorizes one bounded public/external freshness probe before accepting the
finite-family non-identifiability endpoint.

The probe is justified because D29 says local source authority cannot demote
the retained branches, and the only remaining path to singleton promotion is
direct external/source-generation/erratum/repository evidence.

## Probe Target

```text
BGS_D31_BOUNDED_EXTERNAL_SOURCE_AUTHORITY_FRESHNESS_PROBE
```

## Exact Targets

The probe must inspect only primary/public source-authority targets:

| target | purpose |
| --- | --- |
| official/public `qe_bgs` repository or project page | check whether source files, README, history, or current code add line-level rationale |
| official/public `bgs_rnk_exo.yaml` | verify current L64/L68/EQ8 witness lines and whether they changed since the local download |
| author or paper page | check for errata, revised source, or source-generation notes |
| current public paper/working-paper record if accessible | check whether a revised C.75/C.77/C.59 source has appeared |

## Promotion Evidence Required

Only direct source-authority evidence can change D29:

```text
source TeX/source-generation evidence;
author erratum or official note;
repository history with line-level sign/asset-base/factor rationale;
official revised equation source;
public author-code explanation that explicitly adjudicates the branch.
```

Search hits, mirrors, citations, generic README text, or unchanged YAML do not
demote retained branches.

## Stop Conditions

Stop after the exact targets above. If no direct source-authority evidence is
found, D31 must close as:

```text
NO_EXTERNAL_SOURCE_AUTHORITY_RESOLUTION_FOUND
FINITE_FAMILY_ENDPOINT_NOW_JUSTIFIED_WITH_LIMITS
```

Bounded absence is not proof that no private source exists.

## Non-Claims

```text
NO_RUNTIME_IN_D31
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH_WITHOUT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
