# D419 Appendix L Contract Sensitivity Follow-Up Result

Date: 2026-07-04 HKT

Verdict: `D419_APPENDIX_L_PUBLIC_CONTRACT_OMISSION_BLOCKER`.

D419 continued the D418 Appendix L audit using bounded package-local variants.
It tested private-loan stock scale and borrower-debt stabilizer sensitivities because those are the source-backed underclosed contracts identified by D391.

Key result:

- finite variants: 7 / 12;
- repair threshold: 9.480010140842447;
- best center variant: `scale_0050` with lprob `-10934.149727385708`;
- best profile variant: `scale_0150` with max tracked gain `26.334914146933443`;
- repair candidate count: 0.

Interpretation:

The public Appendix L source remains underclosed for exact posterior/output replication unless a source-backed repair candidate passes the recorded threshold.
A better center likelihood by itself is not enough, because the known monotone profile geometry must also be reduced.

Nonclaims: no posterior mode, no covariance, no sampler, no Table L.8 replication, no Figures L.16-L.17 replication, no exact author code, no paper-error claim, and no overall BGS completion.

D419 is a phase result only. It must not be treated as final project completion.

## Report Integration Addendum

After the bounded diagnostic, the committee report was patched so Appendix L is
not described as merely a stale no-run/no-runtime object. The report now states
that Appendix L has a finite package-local borrowing-household approximation,
but the D418--D419 source-contract sensitivity evidence does not repair the
monotone geometry. It names the four public-source omissions that block exact
same-object Appendix L posterior/output replication:

- private-loan quantity or bank private-loan balance-sheet scale;
- patient/borrower aggregation for consumption and labor observables;
- borrower-debt stabilizer calibration;
- BAA/private-loan measurement and covariance route.

The committee PDF was rebuilt successfully:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf
pages = 287
file size = 6437844 bytes
```

The refreshed PDF text confirms the reader-facing D419 language, including the
`0.05` scale result, the `26.33` remaining profile gain, the `9.48` repair
threshold, and the four public-source omissions. A text scan found no remaining
Appendix-L-specific stale `no-runtime` or `no-run` status phrase.
