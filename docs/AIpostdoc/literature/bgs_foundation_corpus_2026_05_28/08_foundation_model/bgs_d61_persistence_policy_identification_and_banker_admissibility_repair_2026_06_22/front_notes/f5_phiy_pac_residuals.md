# F5 `phi_y` And `pac`

## `phi_y`

D61 repaired the active `phi_y` front under source support:

```text
d61c_phiy_active_sbri_rw_rzfix
```

The mode passes finite/PD covariance with no nonfinite Hessian entries. This
is a real phase result, but not final BGS code.

## `pac`

PAC remains blocked. Under source banker, source `rho_i`, source `rootb2`,
source `phi_y`, and source `rho_w`, active `pac` collapses to the lower bound:

```text
pac ~= 0.1000000089
full pac Hessian row
```

Conclusion:

`phi_y` is repaired under source support. `pac` needs a separate
source-derivation/support investigation; it should not be patched by another
blind runtime tweak.
