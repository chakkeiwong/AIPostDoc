# Exact-Same-Object Public Search Record

Date: 2026-07-15 Asia/Shanghai

Status: `BOUNDED_SEARCH_COMPLETE_AUTHOR_RUNTIME_UNRECOVERED`

## Question

Does a current or historical public Dynare source recover author code or an
exact Table 5 theoretical-moment implementation, and what public software
documentation constrains the proposed spectral bridge?

## Durable Access Rows

| Evidence ID | Stable URL or identifier | Retrieval/access result | Hash or access-hash | Role | Non-claim |
| --- | --- | --- | --- | --- | --- |
| `AG07-DYNARE-MASTER-TREE` | Dynare GitLab project ID 26 repository tree, master | API tree captured temporarily; current tree contains `examples/stochastic_simulations/aguiar_gopinath_2007_trend.mod` | temporary response SHA-256 `86c7d88e09b3c9860429b93c82870934e1f7929909c64f4b00d71f4bcc8c1204`; stable access record is this file | Current official-tree path discovery | A current tree listing does not establish historical absence. |
| `AG07-DYNARE-MASTER-TREND` | `https://git.dynare.org/Dynare/dynare/-/raw/master/examples/stochastic_simulations/aguiar_gopinath_2007_trend.mod` | Raw source retrieved and fully inspected; it identifies itself as a 2004 working-paper illustration, defaults to GHH, and disclaims full published-paper replication | retrieved bytes SHA-256 `c5d26ff40131c7c74f6bc143d7bae5e1552961503c06df2250461432238af97c`; durable related historical source is `agtrend_dynare_5_3.mod` | Official current code-lineage witness | It is not published-JPE Table 5 code or author code. |
| `AG07-DYNARE-HISTORY` | `https://git.dynare.org/Dynare/dynare/-/commits/master?format=atom` | Public commit feed retrieved; relevant entries identify `agtrend.mod` history and later example reorganization, but no recovered `agmodel.mod` or Table 5 author runtime | temporary response SHA-256 `8db26cc3b1d863c4d767a55001b5ede9c2c88f6527a459c4fd90dfaada6c620d`; stable access record is this file | Historical search branch | Feed inspection is bounded and cannot prove no older/private source exists. |
| `DYNARE-MANUAL-HP` | Dynare model-file manual, options `hp_filter` and `filtered_theoretical_moments_grid` | Manual states theoretical HP moments filter the model spectrum following Uhlig (2001), with a default inverse-FFT grid of 512 that may need increasing for persistent processes | retrieved HTML SHA-256 `65dbd764133cbe2093ec3577d4619a5c4cec9266f286226849dd0bc47849cd85`; stable access record is this file | Independent software-method witness | Dynare's implementation/default is not proof of the paper's historical algorithm or scientific sufficiency. |

The temporary byte captures remain under `/tmp` only and are not treated as
durable corpus files. This record durably preserves their stable URLs,
retrieval outcomes, hashes, inspected scope, and non-claim boundaries. The
already corpus-local `agtrend_dynare_5_3.mod` preserves the same working-paper
lineage class as a hash-bound tractable code artifact.

## Search Routes And Outcomes

- Official Dynare GitLab project discovery resolved the live project as ID 26.
- Current repository-tree inspection found only the renamed trend example in
  the relevant family.
- Current raw source inspection confirmed working-paper/GHH scope and a
  stated non-replication boundary for the published JPE model.
- Public commit-feed inspection found `agtrend.mod` history but did not recover
  the historical `agmodel.mod` named by Pfeifer.
- Several guessed obsolete raw/API endpoints returned HTTP 404. These are
  failed paths, not evidence of nonexistence.
- DuckDuckGo presented an automation challenge and was not used as absence
  evidence.
- No credentials, private source, paid service, package install, broad clone,
  or retrieved-code execution was used.

## Result

Historical author runtime remains unrecovered. The search strengthens the
classification of the official Dynare example as a working-paper illustration
and supplies an independent spectral-HP software witness. It does not displace
the source-faithful spectral bridge and does not establish that author code is
absent, private, or impossible to recover later.
