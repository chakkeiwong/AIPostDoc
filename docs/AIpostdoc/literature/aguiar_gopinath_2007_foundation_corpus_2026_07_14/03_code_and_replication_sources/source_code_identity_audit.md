# Source And Code Identity Audit

Date: 2026-07-14

Status: `PUBLISHED_TARGET_AND_THIRD_PARTY_CODE_HASH_BOUND_HISTORICAL_SCOPE_SPLIT`

## Paper Identity

Crossref, OpenAlex, Harvard DASH, title, authors, journal, year, volume, issue,
pages, and DOI agree on the selected work. The local PDF is SHA-256
`ddd00c11e7ae0ab60d5a9bbee0b6092b2df53d0e76a406343e1816148b33d21d`.

The local PDF has 236,227 bytes and MD5
`bf46b25d279a1a884cda2b85f8ed8f47`. The captured DASH ORIGINAL-bundle
metadata advertises 218,121 bytes and MD5
`06e806710fa283df88f1246d498e2ee2`. The content is usable and matches the
bibliographic object, but byte identity to the advertised bitstream is not
certified. The likely repository/access transformation remains an explanation,
not a proven cause.

## Code Identity

The code witness is `Aguiar_Gopinath_2007.mod` at commit
`b5e36c09cc7058a92cf9efea0b929716e4922971`, Git blob
`75bd68610f7c49b7e9e67801de450d80b58bac0d`, local SHA-256
`4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07`.
The file attributes implementation authorship to Johannes Pfeifer. It is not
code released by Aguiar or Gopinath.

The pinned commit adds Dynare 6 array preallocation and is unsigned in the
captured GitHub record. That is version provenance, not evidence of scientific
error or correctness.

## Historical Comparator Resolution

Dynare 5.3 source contains `agtrend.mod`, captured at SHA-256
`e026cc5984188df93ea9e8a112edadab413c142eefbc44954a2408604c5adf3a`.
Its own header targets the 2004 NBER working paper, defaults to GHH utility, and
states that it is not a full replication of the published JPE model. It is
excluded from the selected published Table 5 panel A specification-1 runtime.

The separate `agmodel.mod` filename in Pfeifer's header remains unresolved and
may be stale, but absence is not established. That ambiguity is retained as a
lineage limit rather than allowed to contaminate the selected target.

## Identity Gaps That Matter Scientifically

1. The historical Dynare `agtrend.mod` working-paper comparator is recovered;
   the separate `agmodel.mod` filename remains unresolved.
2. The paper says theoretical moments are computed from the linearized
   solution. The `.mod` instead simulates one 100,000-period sample and applies
   an HP filter with lambda 1600.
3. The file covers Figure 3 and Table 5 specification 1. It does not implement
   the paper's GMM estimation, standard errors, J-test, empirical Solow-residual
   construction, Figure 5 validation, or Figure 6 Kalman-smoother exercise.
4. The paper prints quarterly `beta=0.98`; the file uses `beta=1/1.02`, which is
   approximately `0.980392`. That may encode a two-percent interest convention,
   but it is a real comparator difference until justified.
5. The code sets country-specific mean growth values not listed in Table 3 and
   switches Mexico/Canada with a preprocessor flag.

## Verdict

Paper identity, one third-party published-paper reconstruction, and one
historical working-paper comparator are durable. Same-object scientific
replication identity is not complete. The selected comparator is suitable for
a future runtime ladder because the analytical-versus-simulated moment change,
discount-factor branches, random seed/Monte Carlo uncertainty, country flag,
and missing GMM/data blocks are explicit in the frozen evidence contract.
