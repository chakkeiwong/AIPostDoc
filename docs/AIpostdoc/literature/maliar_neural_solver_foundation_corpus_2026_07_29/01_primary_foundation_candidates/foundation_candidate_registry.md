# Foundation Candidate Registry

Date: 2026-07-30
Status: `ROLE_SEPARATED_CANDIDATES_INSPECTED`

## Why The Candidates Need Different Roles

The research program asks two different questions. First, can we reproduce the
published Maliar--Maliar--Winant method closely enough to know that later
changes are genuine extensions? Second, do those changes help a neural solver
that will eventually sit inside a DSGE likelihood and HMC calculation? No
single inspected model answers both questions well. Selecting one model for
every purpose would either weaken source fidelity or weaken downstream
relevance.

## Candidate Evidence

| Candidate | Economic object | Source and code evidence | Independent accuracy object | Main limitation | Candidate role |
| --- | --- | --- | --- | --- | --- |
| Maliar consumption-saving model | One-agent consumption-saving problem with four exogenous AR(1) shocks and an occasionally binding cash-on-hand constraint | Maliar, Maliar, and Winant (2021), Sections 2--4 and equations (9)--(12), (20)--(25); captured companion notebook `pablo_winant-dl_notebook.ipynb` | Paper reports accurate quadrature-based residual checks; notebook exposes the complete Euler/AiO/FB training path | No local executable adapter or independent policy solution has been prepared; notebook swaps permanent and transitory innovation arguments in the objective calls | Primary source-faithful reproduction benchmark |
| DEQN analytical model | Finite-life heterogeneous-agent model based on Krueger--Kubler (2004) and Huffman (1987) | Azinovic, Gaegauf, and Scheidegger working paper plus author repository at commit `6b34fad66f3300a20bd97a715bd00428394d3ac1` | Author code contains an analytical saving rule and compares it with DEQN predictions | Different economic model, residual construction, TensorFlow generation, and shock integration from Maliar; author code not executed locally | Direct neural-solver accuracy control |
| Local SmallNK | Reduced three-equation New Keynesian system with output-gap, inflation, and Taylor-rule equations plus two AR(1) states | `dsge_hmc` local code and target-reconciliation records; official Dynare `gali_2015.mod` provides a related source-led NK family at Dynare commit `03c0610fb0c51ea45005539c048ec00d69c04b32` | Local perturbation/canonical residual path and downstream filter/HMC interfaces | Not the same model as official Galí/Dynare: natural-rate, natural-output, shock, and Taylor-rule definitions differ; the shared checkout advanced concurrently and is not a stable Maliar-lane baseline | Secondary downstream relevance benchmark, not canonical source replication |
| DEQN benchmark model | Finite-life heterogeneous-agent general-equilibrium benchmark with borrowing constraints and four discrete aggregate shocks | Working paper Sections 3--7 and author benchmark source/weights at the immutable DEQN commit | Reported residuals and stored weights, but no simple independent solution | Large and expensive; confounds method, model, architecture, and state-distribution changes | Later stress comparator only |

## Exclusions From Primary Selection

- Kase, Melosi, and Rottner (2022) remains a downstream
  parameter-conditioned solver and likelihood-network comparator. It does not
  reproduce the Maliar method and its deterministic learned likelihood is not
  an exact pseudo-marginal likelihood estimator.
- Frenzel--Ferrari Minesso remains a promising direct-solver nomination, but
  only metadata and abstract text were available in this pass.
- Shiono remains unresolved title-level evidence and cannot enter a technical
  benchmark choice.

## Evidence Boundary

This registry chooses roles from inspected source and code structure. It does
not report a runtime comparison, method ranking, trained-solver result, or
publication conclusion.
