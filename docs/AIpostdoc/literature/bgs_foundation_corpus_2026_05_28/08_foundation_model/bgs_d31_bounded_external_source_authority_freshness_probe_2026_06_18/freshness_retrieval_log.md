# D31 Freshness Retrieval Log

Date: 2026-06-18

## Retrieval Summary

| retrieval_id | URL | output path | status | branch-authority relevance |
| --- | --- | --- | --- | --- |
| `D31-RET-001` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/readme.md` | `downloads/projectlib_qe_bgs_readme.md` | downloaded | current official replication README; identifies YAML as model specification but no branch rationale |
| `D31-RET-002` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/bgs_rnk_exo.yaml` | `downloads/projectlib_qe_bgs_bgs_rnk_exo.yaml` | downloaded | current official YAML branch lines for EQ8/L64/L68 |
| `D31-RET-003` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs?ref=master` | `downloads/github_api_qe_bgs_contents.json` | downloaded | current folder listing |
| `D31-RET-004` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master` | `downloads/github_api_qe_bgs_code_contents.json` | downloaded | current code listing; confirms YAML path |
| `D31-RET-005` | `https://api.github.com/repos/gboehl/projectlib/commits?path=qe_bgs/code/bgs_rnk_exo.yaml&per_page=20` | `downloads/github_api_qe_bgs_commits_bgs_rnk_exo.json` | downloaded | current commit metadata for YAML; same generic message as prior package |
| `D31-RET-006` | `https://gregorboehl.com/` | `downloads/gregorboehl_home.html` | downloaded | current author page; links BGS ungated paper and replication |
| `D31-RET-007` | `https://gregorboehl.com/papers/qe_bgs.pdf` | `downloads/gregorboehl_qe_bgs.pdf` | downloaded | current public BGS PDF; hash matches prior retrieval |
| `D31-RET-008` | `https://gregorboehl.com/papers/IMFS_WP_142.pdf` | `downloads/gregorboehl_IMFS_WP_142.pdf` | downloaded | current working-paper comparator PDF; hash matches prior retrieval |

## Extraction Checks

Branch-relevant YAML lines:

```text
45:  ~ k  =  (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
64:  ~ omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
68:  ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
104: ~ kf  =  (1-k_1)*kf(-1)+k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
```

Commit metadata:

```text
message: add final replication files for bgs
commit date: 2022-03-21T18:02:11Z
```

No branch-adjudicating line-level rationale, erratum, source-generation note,
or correction marker was found in the downloaded target set.

## Non-Claims

```text
NO_RUNTIME_IN_D31
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH_WITHOUT_DIRECT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
```
