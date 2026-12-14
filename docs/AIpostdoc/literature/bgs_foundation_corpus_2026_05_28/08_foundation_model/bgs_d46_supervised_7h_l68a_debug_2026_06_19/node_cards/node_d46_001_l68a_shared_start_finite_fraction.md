# D46 Node Proposal Card: L68-A Shared-Start Finite Fraction

Date: 2026-06-19

Work order ID: `BGS-D46-SUPERVISED-7H-L68A-PYDSGE-DEBUG`

Node proposal ID: `D46-NODE-001`

Worker: Codex local bounded worker

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | `run/d46_setup_loglike_short_mcmc_result.json`; `run/d46_prior_start_logprob_comparison.tsv` |
| exact line/equation/code anchor | package-local YAML line 68: L68-A replaces `k(-1), b(-1)` with `kb(-1), bb(-1)` |
| command or reading step that found it | `timeout 25200 conda run -n bgs-pydsge-py38 python .../run/d46_l68a_setup_loglike_and_short_mcmc.py` |

## Proposed Node

| field | value |
| --- | --- |
| node title | L68-A has lower finite likelihood fraction on the same 108 prior draws |
| affected model/equation/code area | pydsge L68-A package-local variant; new-bankers net worth equation |
| why it matters for the current endpoint | The initial D46 gate required at least 100 finite shared-start likelihoods for L68-A. L68-A produced 87/108 finite shared-start likelihoods, while official L68-B produced 107/108. |
| branch options or hypotheses | H1: L68-A is still executable under finite-start filtering, analogous to D43; H2: L68-A materially worsens likelihood geometry enough to block short mechanics; H3: lower finite fraction is a branch-discriminator but not an executable blocker. |
| current evidence for each branch | Setup contract matches: same 54 dimensions, same 11 observables, same prior contract as loaded by pydsge. Shared-start finite fraction differs: L68-A 80.6%, L68-B 99.1%. |
| smallest diagnostic or derivation needed | Run direct finite-start filtering on L68-A until 108 finite starts or max attempts, then bounded 5-step sampler if starts are collected. |

## Relevance Gate

| gate question | answer |
| --- | --- |
| directly blocks current work-order objective? | yes |
| affects L64/L68/EQ8/OBC/QE/CBL or other named live branch/guard? | yes, L68 |
| can falsify or repair the current active branch? | yes |
| requires source/model edit, external disclosure, or PI judgment? | no, if limited to package-local finite-start filtering and short mechanics |

## Worker Recommendation

```text
EXPAND_NOW
```

Worker rationale: The node directly blocks the D46 work-order objective and is inside the same
evidence contract. The repair is bounded and uses the already authorized finite-start filtering
mechanism rather than changing source files or branch truth.

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW
```

Supervisor rationale: The initial shared-start finite threshold was useful as a diagnostic but too
strict as an executable-viability gate for a branch whose pydsge geometry may differ. A bounded
finite-start L68-A mechanics check is the smallest endpoint-relevant repair.

## Non-Claims

This node card does not establish L68-A truth, L68-B falsehood, final-model
status, posterior validity, model correctness, or permission to edit source/model files.
