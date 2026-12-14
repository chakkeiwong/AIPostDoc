# D416 Appendix L Boundary-Geometry Blocker Integration Result

Date: 2026-07-04 HKT

Verdict:

```text
D416_APPENDIX_L_BOUNDARY_GEOMETRY_BLOCKER_INTEGRATED
```

D416 integrated the D412--D415 Appendix L evidence into the master program and
committee report. The Appendix L status is no longer the earlier coarse
``no-run seed'' statement. The branch now has a finite package-local
source-preferred borrowing-household/private-loan approximation, but proposal
and mode work are blocked by monotone boundary geometry.

Key evidence:

```text
D411 lprob = -11192.523839860285
D411 diagonal finite = 56/56
D411 Appendix L parameters = ppremium negative, chi negative
D412 selected precision min eigenvalue = -254972.61838689444
D412 regularized proposal finite rate = 0.9285714285714286
D412 regularized proposal improving rate = 0.4358974358974359
D412 regularized proposal best gain = 34.20045658329764
D413 lprob = -11005.593512865174
D414 lprob = -10956.812133817963
D415 post lprob = -10945.249655621996
D415 monotone profile count = 10/10
D415 profile best label = theta:plus:8
D415 profile best gain = 57.09469038561292
D415 best small-cloud finite rate = 1.0
D415 best small-cloud improving rate = 0.5
D415 best small-cloud best gain = 1.7665326782371267
```

Interpretation:

- Appendix L is not ready for sampler smoke.
- The current blocker is source-sensitive monotone boundary geometry, not
  merely the absence of a captured author file.
- The next legitimate frontier, if pursued, is a source-led revision of the
  borrower-household and private-loan model contracts around \(\theta\),
  borrower-share/private-loan, and persistence geometry.

Patched reader-facing artifacts:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex
```

Nonclaims: D416 does not establish posterior convergence, a certified
posterior mode, posterior covariance, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
