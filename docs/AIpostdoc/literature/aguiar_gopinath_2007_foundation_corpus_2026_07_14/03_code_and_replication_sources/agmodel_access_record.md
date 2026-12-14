# Historical `agmodel.mod` Access Record

Date: 2026-07-14

Status: `AGTREND_RECOVERED_AGMODEL_FILENAME_UNRESOLVED`

The header of commit-pinned `Aguiar_Gopinath_2007.mod` explicitly contrasts
itself with an `agmodel.mod` distributed with Dynare. The comparison says the
Pfeifer file analytically calibrates debt/GDP to exactly 0.1. This makes
`agmodel.mod` part of the code identity tree even though it is not author code.

The bounded search recovered `agtrend.mod` from the Dynare 5.3 Debian source
examples. That file identifies itself as an illustration of the 2004 NBER
working-paper model, defaults to GHH utility, and explicitly says it is not a
full replication of the published JPE model. It is therefore a real historical
comparator but not the selected published-paper runtime object.

Bounded checks performed:

| Check | Result |
| --- | --- |
| repository-wide local filename/text search | neither file was installed locally before durable capture |
| Debian `dynare` installed-file list and `/usr/share/dynare`, `/usr/lib/dynare` search | not installed |
| `https://raw.githubusercontent.com/DynareTeam/dynare/master/examples/agmodel.mod` | HTTP 404 |
| `https://git.dynare.org/Dynare/dynare/-/raw/master/examples/agmodel.mod` | HTTP 404 on first access; later host lookup was DNS-unavailable |
| unauthenticated GitHub code-search API | HTTP 401 |
| current Pfeifer directory listing at commit `b5e36c09...` | only `Aguiar_Gopinath_2007.mod` present |
| Pfeifer file history | initial file commit located as `4f4f1ce2f759c7c75e9e9d559dded8c2f737c58a` (2015-08-21), but it does not recover the referenced Dynare file |
| Debian source releases and Dynare 5.3 example listing | recovered `agtrend.mod`; `agmodel.mod` is not listed in the inspected 5.3 example directory |

Recovered comparator:

- local path: `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/03_code_and_replication_sources/agtrend_dynare_5_3.mod`;
- SHA-256: `e026cc5984188df93ea9e8a112edadab413c142eefbc44954a2408604c5adf3a`;
- source record: `agtrend_dynare_source_record.md`;
- execution status: not executed.

The `agmodel.mod` phrase may be a stale filename or may identify another
historical object; neither interpretation is proven. This is now a bounded
lineage ambiguity rather than a blocker to the selected published-paper
diagnostic because the recovered `agtrend.mod` is demonstrably a different
working-paper/GHH target and is excluded. Runtime must not treat Pfeifer's file,
`agtrend.mod`, and the unresolved `agmodel.mod` name as identical.
