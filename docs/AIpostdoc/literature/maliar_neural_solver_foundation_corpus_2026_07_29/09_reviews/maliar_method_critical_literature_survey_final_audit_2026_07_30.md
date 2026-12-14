# Maliar Method Critical Literature Survey: Final Author Audit

Date: 2026-07-30

Status: `CRITICAL_SURVEY_CANDIDATE_HUMAN_READER_PENDING`

## Outcome

The rejected 28-page tutorial has been reconstructed as a separate 40-page
critical literature survey:

- TeX: `10_synthesis/maliar_method_critical_literature_survey_2026_07_30.tex`
- PDF: `10_synthesis/maliar_method_critical_literature_survey_2026_07_30.pdf`
- source book: `05_pi_reading_notes/maliar_critical_survey_central_source_book_2026_07_30.md`

The new report does not use a long reconstruction of Maliar, Maliar, and
Winant (2021) as a substitute for a literature survey. It begins from the
computational problem, develops the classical lineages, reconstructs the seed
paper, teaches six competing neural designs, synthesizes five unresolved
questions, and only then derives six improvement priorities. Search scope,
irrelevant records, and access limitations appear after the conclusion.

This is an author-audited candidate. Compilation, source counts, validated
process ledgers, and the author's continuous reading cannot establish that a
human reader finds the survey adequate. R1 therefore remains unaccepted.

## Gap-To-Repair Result

| Rejected-survey gap | Reader-facing repair | Final author verdict |
| --- | --- | --- |
| No scientific opening | Part I defines the dynamic solution as a rule and separates representation, domain, integration, constraints, and validation | repaired |
| No intellectual development | Part II moves from parameterized expectations to projection, simulation, sparse domains, and Bellman methods through limitation-to-response transitions | repaired |
| Thin paper discussion | The source book and Parts II--IV give sustained readings of the central classical and neural papers | repaired with stated access limits |
| Comparison before teaching | Every central method is explained before the two comparison tables on page 32 | repaired |
| No common dimensions | The report compares learned object, state construction, integration, constraints, update, evidence, and comparison limits | repaired |
| Weak critical evaluation | Reported results are separated from what they establish; unequal models, targets, budgets, hardware, and diagnostics are not ranked | repaired |
| No cumulative synthesis | Each method family closes with a bounded update; Part V states five conclusions that survive non-comparability | repaired |
| Generic improvement list | Each priority states a literature finding, candidate, criterion and veto, and falsifier | repaired |
| Equations insufficiently taught | The running household, conditional residual, AiO identity, complementarity, Bellman route, and state-coverage equations are introduced and interpreted before reuse | repaired at author-review level |
| Search accounting displaced scholarship | Search scope and explicit irrelevance are confined to Appendix A after the conclusion | repaired |

## Reader-Comprehension Ledger

| Question | Evidence in the final PDF | Verdict |
| --- | --- | --- |
| Is the motivating problem clear before method names accumulate? | Pages 5--7 define the numerical object and the five distinct difficulties | pass in author read |
| Does the history explain why methods changed? | Pages 8--11 connect PEA, projection, simulation, anisotropy, adaptive domains, and value methods to prior limitations | pass in author read |
| Can Maliar et al. be understood without reopening the paper? | Pages 12--22 derive the household problem, three learning routes, AiO, training data, source experiments, and two mathematical qualifications | pass in author read |
| Are competing methods taught as different methods rather than architectures? | Pages 22--26 treat DEQN, DeepHAM, neural PEA, HDMR, homotopy, and Deep-MacroFin by learned object and algorithm | pass in author read |
| Does synthesis follow rather than precede exposition? | Pages 27--31 develop five questions; both comparison tables remain on page 32; the cumulative conclusions follow on page 33 | pass after float-order repair |
| Does the agenda follow from the review? | Pages 33--36 derive six priorities with criteria, vetoes, and falsifiers | pass in author read |
| Does the conclusion answer the opening question? | Pages 36--37 identify AiO's precise contribution, bound the evidence, and order the next tests | pass in author read |

The author read all 40 pages in seven ordered segments of no more than six
pages. The segment records carry the reader's exit state into the next segment
and bind one normal-resolution render per page. The final cold-reader test is
Appendix B, not this ledger.

## Mathematical-Integrity Ledger

| Claimed target | Quantity or relation checked | Verdict and boundary |
| --- | --- | --- |
| Squared conditional residual | `E[f_1 f_2 | s] = E[f_1 | s] E[f_2 | s]` | correct under a common current state, conditional independence, integrability, and the stated linear expectation form |
| Finite squared sample mean | target plus `Var(f|s)/N` | wrong relative to the squared-conditional-mean target unless the conditional variance is zero |
| Off-diagonal estimator | average of `f_i f_j` for `i != j` | unbiased under the stated conditional-IID and moment conditions; no universal variance or cost superiority is claimed |
| Exact Fischer--Burmeister equation | `sqrt(a^2+b^2)-a-b=0` | correct complementarity zero set under the survey sign convention, but not classically differentiable at the origin |
| Smooth Fischer--Burmeister variant | positive smoothing inside the square root | changes exact complementarity to a perturbed product condition; a limiting argument is required |
| Bellman policy first-order condition | derivative of `w'=R(w-c)+exp(y)` | requires the gross return `R`; the paper's displayed equations (31)--(32) are wrong relative to that transition unless an unstated redefinition is made |
| Small residual as solution evidence | fitted residual under a training distribution | insufficient by itself; fresh integration, state stratification, invariants, references, and derivative checks are separate validation objects |

The hash-bound whole-document ledger classifies all 43 displayed equations as
mechanism-bearing and records definitions, assumptions, meaning, supported
conclusion, unsupported conclusion, source anchor, intuition, and next
connection. That classification is an author process record, not an
independent mathematical proof.

## Source-Fidelity Ledger

| Source class | Inspection status | Use boundary |
| --- | --- | --- |
| Maliar, Maliar, and Winant (2021) | published article inspected through the method, experiments, and relevant equations; notebook used only as a code witness | supports the reconstructed method and the two source-level mathematical findings; notebook behavior is not generalized to the paper |
| Judd, Maliar, and Maliar (2011); Judd et al. (2014) | full technical texts inspected | supports simulation, integration, stable fitting, anisotropy, and adaptive-domain discussion |
| DEQN, DeepHAM, neural PEA, HDMR, homotopy, Deep-MacroFin | full author, working-paper, arXiv, or repository versions inspected with version boundaries | supports method-specific descriptions and bounded demonstrations, not cross-paper rankings |
| Rainforth et al.; Pascal | technical texts inspected | supports nested-Monte-Carlo bias and off-diagonal correction under their assumptions |
| Sobolev training, GradNorm, PCGrad | technical cross-domain papers inspected | conditional mechanisms only; no direct evidence of a Maliar-solver improvement |
| Den Haan and Marcet (1990); Judd (1992); Duffy and McNelis (2001); main Judd et al. (2017) article | lawful public full text unavailable in this campaign | historical, identity, or abstract-supported claims only; no unchecked theorem or numerical result is reproduced |

The complete search surface retains 986 dispositions, including 661 explicit
irrelevance reasons, three unavailable records, and 22 unresolved identities.
Those counts support screening coverage only. They do not establish source
truth, universal completeness, or survey quality.

## Typography And Navigation Ledger

| Check | Result |
| --- | --- |
| Build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` succeeded |
| Citation/reference integrity | no undefined citations or references |
| Overflow | no overfull boxes and no clipped content observed |
| Underfull warnings | four underfull table-cell warnings on page 32; visual inspection shows readable cells and no overlap |
| Page count | 40 pages |
| Sequential rendering | 40 normal-resolution PNGs at 1275 by 1651 pixels |
| Table order | comparison tables are fixed on page 32 before the page-33 synthesis and Part VI |
| Ending order | conclusion on pages 36--37, search appendix on page 37, human-reader questions on page 38, bibliography on pages 38--40 |

The repository hierarchy helper traverses the included TeX files but currently
misattributes several later included-file heading ranges to page 40. The final
TOC and rendered PDF give the correct page sequence. The completed audit uses
those rendered pages and records this parser limitation rather than treating
the inaccurate generated ranges as scholarly evidence.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | What is not concluded |
| --- | --- | --- | --- | --- | --- |
| Present the reconstruction as the survey candidate | self-contained historical development, paper-level teaching, common comparison, cumulative synthesis, and literature-derived agenda are present | no author-side source, mathematical, order, or rendering veto remains | actual comprehension and scholarly adequacy for a human reader | PI reads the PDF and answers the Appendix B questions | R1 acceptance, publication readiness, solver superiority, or an implemented improvement |
| Keep the old survey as a rejected baseline | body and argument structure are materially different | no destructive replacement occurred | none | use only for before/after comparison | the old tutorial is not rehabilitated as a literature survey |
| Keep implementation closed | this campaign answered a literature question | no scientific experiment was authorized or needed | empirical performance of proposed improvements remains unknown | implementation may begin only under a separate human scope after survey acceptance | no training, HMC, likelihood, posterior, default, or product claim |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at audit | `362344505461a4b2dbbceef85de23f1da0b0c5a8` |
| Environment | repository Python, Latexmk 4.88, pdfTeX 1.40.29, CPU-only document work |
| GPU/network/model execution | not used |
| Canonical build command | `latexmk -pdf -interaction=nonstopmode -halt-on-error maliar_method_critical_literature_survey_2026_07_30.tex` |
| PDF SHA-256 | `0ede887d493624143811f89a081cc81aacfbc4ea8bdebfb74f083000e03d8e8c` |
| master TeX SHA-256 | `a5d144951cc7e5e8c97bb2f7ff5c661e65aa91604e78a79b73963e60649f615d` |
| whole-document ledger SHA-256 | `9aaf8a1af9406bfe3d3ca853cdee24cf6c2dcbd248b5dd6ce824c993a729d0bf` |
| hierarchy ledger SHA-256 | `ffd7fd73e1986a8d38490958ba38b5babdbe511c7d7d446653cfafe67e77d646` |
| Plan | `docs/plans/maliar_method_critical_literature_survey_reconstruction_2026_07_30.md` |
| Result | this audit |

## Final Boundary

Author-side execution is complete. The candidate is ready for the user's
continuous read. Its status remains
`CRITICAL_SURVEY_CANDIDATE_HUMAN_READER_PENDING` until that reading produces an
explicit verdict.
