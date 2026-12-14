# D344 Node 001: Appendix I/K QE Root Geometry

Date: 2026-07-02

Node type: source/code-root parameterization audit.

Question: Are the repeated `rootb1/rootb2` and `rootk1/rootk2` directions in
D341/D343 a source formula problem, a legitimate paper-implied tied-root model,
or a package-local search-geometry problem?

Evidence:

- The package-local YAML uses the standard AR(2) root mapping:
  `rho_qe_*1 = root*1 + root*2` and `rho_qe_*2 = -root*1*root*2`.
- The D341 Appendix I center has `rootb1 = rootb2 = 0.588859739912` and
  `rootk1 = rootk2 = 0.589690550343`; the root-to-coefficient Jacobian
  determinant is zero for both pairs.
- The D341 Appendix K center has `rootb1 = rootb2 = 0.587441247292` and
  `rootk1 = rootk2 = 0.588508050131`; the root-to-coefficient Jacobian
  determinant is zero for both pairs.
- The official published tables do not imply tied roots. Main Table 2 reports
  `rootb,1 = 0.883`, `rootb,2 = 0.899`, `rootk,1 = 0.891`,
  `rootk,2 = 0.872`. Appendix K extracted text reports `rootb1 = 0.896`,
  `rootb2 = 0.892`, `rootk1 = 0.899`, `rootk2 = 0.886`.
- D343 one-step gains are identical within each root pair and point upward.

Verdict: `package_local_repeated_root_search_geometry_not_source_tie`.

Next justified action: create a bounded successor plan to test ordered or
asymmetric Appendix I/K root initializations. Do not tie the root pairs; that
would contradict the published-table evidence. Do not edit source YAMLs. Treat
the test as a package-local mode-readiness diagnostic only.

Nonclaims: this node does not certify Appendix I/K posterior modes, covariance,
sampler readiness, Appendix I/K replication, OBC validity, effect-size validity,
or a paper error.
