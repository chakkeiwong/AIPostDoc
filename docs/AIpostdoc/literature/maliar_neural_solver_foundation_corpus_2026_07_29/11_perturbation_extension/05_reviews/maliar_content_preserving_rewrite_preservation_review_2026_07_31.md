# Maliar Content-Preserving Rewrite: Preservation Review

Date: 2026-07-31

Status: `AUTHOR_PRESERVATION_PASS_HUMAN_READER_PENDING`

## Compared Artifacts

The protected comparator is the frozen 56-page report under
`frozen_56_page_pre_narrative_rewrite/`. Its root TeX hash is
`aeb3260415300c7b362b6bff13e903931556d7a37d557d0d37694cf91227770f`
and its PDF hash is
`76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`.

The candidate is
`10_synthesis/maliar_content_preserving_linear_survey_2026_07_31.tex`.
Its root TeX hash is
`9d23e745bb7480391b72bcf2c2ac21e7d09307282f7f7441db57cb00ee6a2484`
and its PDF hash is
`fd57af5ff9112bf5a36587003d6093acaa4c8b763135b0ef4fe6cfef8061465d`.

The earlier 24-page candidate is excluded from this comparison. It is a failed
reader-route prototype, not the content baseline.

## Exact Structural Regression

| Item | Frozen | Candidate | Verdict |
|---|---:|---:|---|
| PDF pages | 56 | 55 | Diagnostic only; no compression veto |
| PDF-extracted words | 21,964 | 21,864 | Front matter is shorter; all body components grew |
| Parts | 7 | 7 | Exact set retained |
| Part/section/subsection headings | 135 | 135 | Exact ordered set retained |
| Hierarchical nodes | 154 | 154 | Exact inventory size retained |
| Argument sections | 53 | 53 | Exact set retained |
| Support sections | 35 | 35 | Exact set retained |
| Detected displayed-equation nodes | 58 | 58 | Exact inventory size retained |
| Protected equation labels | 64 | 64 | Every protected label retained |
| New equation labels | 0 | 1 | Sample-mean-square estimator now labeled |
| All labels, including figures/tables/sections | 75 | 76 | Every protected label retained plus one |
| Citation families | 38 | 38 | Exact set retained |

The component sources all grew rather than collapsed:

| Component | Frozen words | Candidate words | Editorial disposition |
|---|---:|---:|---|
| Part I: numerical problem | 1,054 | 1,272 | Retained; added immediate household motivation and comparison bridge |
| Part II: classical literature | 1,510 | 1,818 | Retained; added successive-bottleneck transitions |
| Part III: perturbation | 4,844 | 5,001 | Retained; clarified model switch and notation, returned to the kink |
| Part IV wrapper | 590 | 677 | Retained; added perturbation-to-Maliar bridge |
| Maliar self-contained core | 3,440 | 3,563 | Retained; staged AiO and Bellman transitions |
| Part V: competing methods | 2,016 | 2,294 | Retained; introduced papers by unresolved design question |
| Part VI: unresolved questions | 2,263 | 2,340 | Retained; added cumulative synthesis opening and one missing label |
| Part VII: improvements | 2,534 | 2,685 | Retained; converted repeated form labels into natural prose |

The 100-word difference in extracted PDFs is attributable to the shorter
abstract and Part-level contents page. The eight scientific body components
gain 1,799 source words in total. Page and word counts are corroborating
diagnostics, not the basis of the preservation verdict.

## Equation Disposition

All 64 protected equation labels remain in the candidate. The following 55
labels retain the same mathematical object and notation:

`eq:aio-identity`, `eq:aio-loss`, `eq:aio-reprise`,
`eq:bellman-aio-objective`, `eq:bellman-realized-residual`,
`eq:borrowing-limit`, `eq:chart_correction_loss`, `eq:classical-bellman`,
`eq:conditional-residual`, `eq:constrained-euler-aio`,
`eq:coverage-nonimp`, `eq:deepham-moment`, `eq:diagonal-bias`,
`eq:distribution-state`, `eq:general-markov-model`, `eq:hdmr`,
`eq:household-bellman`, `eq:household-budget`,
`eq:household-complementarity`, `eq:household-fb`,
`eq:household-objective`, `eq:income-law`, `eq:interior-euler`,
`eq:lifetime-route`, `eq:local_teacher_target`,
`eq:mean-square-not-square-mean`, `eq:normalized-slack-return`,
`eq:offdiagonal`, `eq:pea-policy`, `eq:pea-target`,
`eq:perturb_equilibrium`, `eq:perturbation_atlas`, `eq:policy-output`,
`eq:policy-state-loop`, `eq:population-loss`, `eq:positive-output`,
`eq:projection-basis`, `eq:projection-operator`,
`eq:q-regression-residual`, `eq:q-target`, `eq:slack-gap`,
`eq:state-mixture`, `eq:survey-bellman-r`, `eq:survey-euler`,
`eq:survey-fb`, `eq:survey-feasible`, `eq:survey-shock`,
`eq:survey-transition`, `eq:synthesis-loss`, `eq:synthesis-residual`,
`eq:taylor_projection_conditions`, `eq:transformed_decay`,
`eq:transformed_policy`, `eq:value-derivative-target`, and
`eq:value-output`.

Eight protected perturbation displays use one consistent symbol change:

| Label | Frozen notation | Candidate notation | Disposition |
|---|---|---|---|
| `eq:perturb_policy` | shock-scale path `sigma` | shock-scale path `lambda` | Same path and calibrated endpoint; renamed to avoid collision with household volatility |
| `eq:perturb_residual_map` | `R(x,sigma;...)` | `R(x,lambda;...)` | Same residual identity under the stated renaming |
| `eq:first_order_policy` | `g_sigma`, `h_sigma` | `g_lambda`, `h_lambda` | Same first derivative with respect to the shock-scale path |
| `eq:certainty_equivalence` | `g_sigma=h_sigma=0` | `g_lambda=h_lambda=0` | Same certainty-equivalence result |
| `eq:second_order_policy` | `g_{sigma sigma} sigma^2` | `g_{lambda lambda} lambda^2` | Same second shock-scale derivative and one-half Taylor coefficient |
| `eq:naive_quadratic_recursion` | innovation multiplied by `sigma` | innovation multiplied by `lambda` | Same order-contamination example |
| `eq:pruned_recursion` | first-order innovation and `sigma^2` forcing | first-order innovation and `lambda^2` forcing | Same order-consistent recursion |
| `eq:pathwise_expansion` | expansion in `sigma` | expansion in `lambda` | Same deterministic-path perturbation series |

The code-boundary display `eq:local_teacher_target` deliberately retains the
implementation's `g_{sigma sigma}` name. Its surrounding prose now maps that
code convention to the survey's `g_{lambda lambda}` notation.

The remaining protected display, `eq:sgd-update`, received a typographical
mathematical repair: literal text `lambda_k` is now the intended symbol
`\lambda_k`. The update target and meaning are unchanged.

The previously unlabeled sample-mean-square display now has
`eq:sample-mean-square-estimator`. It is mechanism-bearing because the next
equation derives its conditional-variance term. No display was removed.

## Required Content Regression

| Protected content family | Candidate location and disposition |
|---|---|
| Household objective, timing, transition, shock law, and feasibility | Parts I and IV, especially equations (1)--(4) and (28)--(31); retained in full |
| Euler, Bellman, Kuhn--Tucker, and complementarity derivations | Part IV, equations (32)--(37); retained in full |
| Exact Fischer--Burmeister relation and origin nondifferentiability | Part IV, equations (35)--(36), and Section 27; retained in full |
| Bellman gross-return omission relative to the source transition | Part IV, equations (49), (50), and (58); retained with direct `wrong relative to the transition` verdict |
| Lifetime, Euler, Bellman, and AiO objectives | Part IV, Sections 23.1--23.3; retained in full |
| Conditional independence and finite-sample AiO interpretation | Part IV, equations (39)--(47), including the `-1`/`3` numerical example; retained in full |
| Source experiments and numerical boundaries | Part IV, Section 25; household and Krusell--Smith evidence retained |
| Parameterized expectations, projection, simulation, Smolyak, value methods, and endogenous grids | Part II; all source and access qualifications retained |
| First-, second-, and higher-order perturbation | Part III, Sections 11.1--11.4; retained and model switch clarified |
| Pruning and transformed perturbation | Part III, Section 12; retained with stability versus accuracy distinction |
| Risky center, deterministic path, bounded variables, and extended perturbation | Part III, Section 13; retained with smooth-ZLB model-change boundary |
| OccBin and Markov switching | Part III, Section 14; retained and reconnected to the household kink |
| Heterogeneous-agent directions and Taylor projection | Part III, Sections 15--16; retained with locality qualifications |
| Exact `dsge_hmc` implemented/documented/absent boundary | Part III, Section 17; retained without any new implementation claim |
| Perturbation atlas, chart admission, correction loss, and chart selection | Part III, Sections 18--20; retained as heuristic synthesis only |
| DEQN, DeepHAM, neural PEA, HDMR, homotopy, and Deep-MacroFin | Part V; all six method discussions and version boundaries retained |
| Integration, state coverage, constraints, representation, and validation | Part VI; all five unresolved questions retained |
| Seven improvement families | Part VII, Sections 42--48; findings, candidates, criteria, vetoes, and falsifiers retained in natural prose |
| Parameter-conditioned maps and research order | Part VII, Sections 49--50; retained as separate evidence burden |
| Exhaustive relevance, irrelevance, access, and search limitations | Appendix A; counts, provider failures, excluded fields, and bounded exhaustiveness retained |

## Continuous Reader Regression

The frozen PDF was read in ordered segments no longer than six pages. The
candidate was then read in page order by extracted text, with full-resolution
checks at the principal formal and density points.

| Ordered unit | Entry question | Exit state and next question | Author verdict |
|---|---|---|---|
| Part I, pages 3--5 | Why is a dynamic solver more than a function approximator? | Reader has five distinct numerical problems and needs to see earlier answers | Pass after household-first opening and comparison bridge |
| Part II, pages 6--10 | Which bottleneck does each classical method remove? | Reader sees object, domain, integration, and algebra choices; local derivatives remain untreated | Pass after successive-bottleneck bridges |
| Part III, pages 10--23 | What can a local Taylor solution teach, and where does it fail? | Reader distinguishes coefficient accuracy, simulation stability, and broad accuracy; returns to neural objectives | Pass after explicit smooth-model switch and kink return |
| Part IV, pages 23--33 | Which economic characterization becomes which stochastic objective? | Reader can derive AiO and identify both source qualifications; needs neighboring answers to remaining choices | Pass in author read; human reconstruction still pending |
| Part V, pages 34--38 | Which design choice does each neighboring method change? | Reader sees six different targets or mechanisms, not one architecture contest | Pass after question-led transitions |
| Part VI, pages 39--45 | Which open questions remain after method comparison? | Reader has five separable design questions and a non-ranking synthesis | Pass; comparison tables legible at full resolution |
| Part VII and appendices, pages 46--55 | Which improvements follow, in what order, and what would falsify them? | Reader receives a controlled research order plus source/search boundaries | Pass after removal of repeated visible template labels |

Cumulative regressions were read after Parts II, IV, and VI. The final
introduction/conclusion regression passes at author level: the opening asks
what Maliar adds and what improvements follow; the conclusion answers with the
AiO contribution, the unresolved design questions, and a controlled research
order. No implementation or global-solution claim enters between them.

## Boundary

This review establishes a content-preserving author candidate, not final human
readability. The initialized whole-document and hierarchy JSON files remain
`not_reviewed`; they are exact navigation inventories but have not been filled
with synthetic stock judgments. A prepared human must still read the 55-page
artifact and identify actual interruption points before R1 can be accepted.

