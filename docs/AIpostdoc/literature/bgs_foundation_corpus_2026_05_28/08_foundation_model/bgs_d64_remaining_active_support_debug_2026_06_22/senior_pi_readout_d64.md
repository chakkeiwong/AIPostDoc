# Senior PI Readout: D64

Date: 2026-06-22

D64 made a real debugging advance beyond D63.

Best new code artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod
```

What it does:

```text
active: pac, theta
fixed: phi_y, LEV, lamb_cbl, zeta_w, rho_i, rho_w, rho_z
```

Key values in the finite/PD D64-H mode:

```text
pac   ~= 0.00811
theta ~= 0.81655
```

Mechanics evidence:

```text
finite/PD mode: pass
40-draw Dynare mechanics: x2 1720/1720 finite, logpo2 40/40 finite
```

What we learned:

| front | D64 verdict |
| --- | --- |
| `pac` | salvageable when `LEV` is fixed; active PAC alone pulls `LEV` into a boundary |
| `theta` | salvageable when `phi_y` is fixed; active theta alone pulls `phi_y` into a boundary |
| `lamb_cbl` | still hard blocked; low-support active probe collapses to zero with full Hessian row |

So the live candidate set is now two finite/mechanics-passing families:

| candidate | active | fixed |
| --- | --- | --- |
| D63 | `phi_y`, `LEV` | `lamb_cbl`, `pac`, `theta` plus source persistence/stickiness restrictions |
| D64 | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl` plus source persistence/stickiness restrictions |

This is not a final BGS model. It is a better forensic map: the remaining
problem is not “everything fails,” but a small set of joint identification
conflicts plus the hard `lamb_cbl` boundary.

Recommended next step: write the candidate-family report comparing D63 and
D64, then decide whether to pursue a source-backed `lamb_cbl` identification
repair or stop at an honest finite-family report.
