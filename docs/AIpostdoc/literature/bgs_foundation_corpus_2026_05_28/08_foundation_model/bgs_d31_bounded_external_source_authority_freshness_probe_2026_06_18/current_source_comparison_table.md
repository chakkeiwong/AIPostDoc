# D31 Current Source Comparison Table

Date: 2026-06-18

## Comparison To Prior External Retrieval

| target | current result | comparison to 2026-06-10 retrieval | branch consequence |
| --- | --- | --- | --- |
| official public YAML | line 64 is negative `-rd(-1)*OM`; line 68 uses total `k(-1),b(-1)`; lines 45 and 104 include the investment-shock factor | YAML hash unchanged and `cmp` with prior downloaded YAML exits 0 | strengthens current witness preservation but does not demote printed/source or comparator branches |
| official README | identifies `bgs_rnk_exo.yaml` as model specification | hash unchanged | confirms YAML witness class, not branch rationale |
| repository code listing | contains `bgs_rnk_exo.yaml` and related Python files | API listing hash unchanged | no new source-generation file or equation rationale found in listing |
| repository commit metadata for YAML | one generic commit message, `add final replication files for bgs`, dated 2022-03-21 | commit JSON hash unchanged and `cmp` exits 0 | no line-level sign/asset-base/factor rationale |
| author page | links BGS ungated paper and replication | hash unchanged | no current erratum/source note found on page |
| public BGS PDF | hash unchanged | same as prior retrieval | no revised paper evidence in current target |
| IMFS working-paper PDF | hash unchanged | same as prior retrieval | no revised working-paper evidence in current target |

## Branch-Relevant Current YAML Lines

| branch family | current public YAML line | implication |
| --- | --- | --- |
| EQ8 | line 45 and line 104 include `(1+betabar*gamma)` in sticky/flex capital law | preserves EQ8-A as BGS target/code witness |
| L64 | line 64 contains `-rd(-1)*OM` | preserves L64-A as official-code witness |
| L68 | line 68 uses total `k(-1)` and `b(-1)` in new-bank net worth | preserves L68-B as YAML implementation witness |

## Direct Source Authority Test

| required evidence type | found in D31? | consequence |
| --- | --- | --- |
| source TeX/source-generation evidence | NO | cannot demote L64-B/L64-C/L68-B/EQ8-B |
| author erratum or official note | NO | cannot demote printed/source or comparator branches |
| repository history with line-level rationale | NO | commit metadata remains generic |
| official revised equation source | NO | public PDFs and YAML hashes unchanged |
| public author-code explanation adjudicating branch | NO | no branch-specific rationale found |

## Verdict

```text
NO_EXTERNAL_SOURCE_AUTHORITY_RESOLUTION_FOUND
CURRENT_PUBLIC_ARTIFACTS_MATCH_PRIOR_RETRIEVAL
FINITE_FAMILY_ENDPOINT_NOW_JUSTIFIED_WITH_LIMITS
```
