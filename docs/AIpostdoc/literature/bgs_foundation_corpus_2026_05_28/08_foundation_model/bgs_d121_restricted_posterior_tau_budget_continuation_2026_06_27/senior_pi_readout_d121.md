# D121 Senior PI Readout

Date: 2026-06-27

D121 answered the immediate question after D119: how much posterior runtime is
actually needed to clear the restricted-candidate tau gate?

The answer is concrete. D119's worst bottleneck is `rho_lk`. From the completed
D119 backends, D121-A1 estimates that the reportable threshold needs up to about
`7520` total steps, and the stronger threshold would need about `15039` total
steps. Therefore a fresh `64 x 8192` run is the right next report-bearing
diagnostic if tau stays stable.

I tried to start that as D121-A2. The wrapper works, and the early backend was
finite/moving, but the run did not complete in the interactive window. The HDF
file is preallocated to `8192` rows, but its metadata records only `109` real
iterations. That partial file must not be treated as a posterior result.

Recommended next block:

```text
D122_DEDICATED_RESTRICTED_POSTERIOR_LONG_RUNTIME_PROTOCOL
```

Run two independent `64 x 8192` restricted fixed-low-`lamb_cbl` replicates under
a dedicated long-running mechanism. One completed replicate can nominate the
second; two compatible completed replicates are needed before any restricted
posterior report claim. This still does not repair active `lamb_cbl`, full-54
BGS, shock/counterfactuals, or final BGS truth.
