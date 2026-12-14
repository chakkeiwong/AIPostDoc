# D16 Scaled Path Reread

Date: 2026-06-18

Summary table:

```text
run/scaled_path_group_summary.tsv
```

## Group Reread

| group | D16 read | blocker status |
| --- | --- | --- |
| policy/ZLB | The saved D12 paths have coherent binding classification: `m140` nonbinding, `m145/m150` one binding period, `m175` three binding periods. Clamp errors are numerical zero when binding. | no local repair blocker |
| macro/rule inputs | Macro maxima rise smoothly with shock size: about `11.34`, `11.74`, `12.08`, and `13.67` for `m140`, `m145`, `m150`, and `m175`. These are large because the shocks are large, but no discontinuity or sign-flip diagnostic appears in D12 summaries. | no immediate model repair blocker; still diagnostic-only |
| financial | D15 explains the previous D12 financial magnitude blocker: `mu/abs(shock)` is constant in the nonbinding region and tapers smoothly after binding. | magnitude blocker narrowed to scaling/normalization issue |
| QE/CBL guards | QE/CBL max absolute values remain near numerical zero, about `2.85e-14` to `3.10e-14`, under `e_r`-only shocks. | no QE/CBL blow-up in this diagnostic |
| growth helpers | Growth-helper maxima rise smoothly from about `4.81` to `5.85`. This is diagnostic evidence of nonzero helper movement, not an observable validation claim. | no guard blocker; still diagnostic-only |

## Path Shape Decision

The D12 paths are now readable enough to choose a next debug boundary. D16 does
not find a remaining same-candidate path-shape defect that justifies another
single-candidate no-runtime reread before branch comparison.

The main remaining scientific issue is not whether `cand_l64a_l68a_eq8a` can
produce an isolated OccBin path. It can. The issue is whether its path
signature is branch-specific or robust to the retained branch alternatives.

## Comparator Scope

D16 recommends a one-branch-away comparator first, not an all-eight full ladder
as the first next runtime step.

| comparator | branch isolated relative to lead | reason |
| --- | --- | --- |
| `cand_l64a_l68a_eq8b` | EQ8 only | tests BGS capital-law factor against SW/Pfeifer no-factor executable comparator. |
| `cand_l64a_l68b_eq8a` | L68 only | tests bank-held entrant asset base against YAML total `k,b` witness. |
| `cand_l64b_l68a_eq8a` | L64 only | tests code/Euler negative lagged `rd(-1)` branch against printed C.75 positive-sign witness. |

If one-branch comparators reveal a decisive or problematic signature, the next
step can be targeted. If they do not, a later all-eight interaction-corner
ladder can be justified.

## Boundary

D16 therefore recommends:

```text
BGS_CAND_L64A_L68A_EQ8A_D17_ONE_BRANCH_AWAY_OCCBIN_COMPARATOR_PREFLIGHT_AND_TINY_RUNTIME
```

D17 should preserve all eight candidates and must not promote one-branch
diagnostics to branch truth.
