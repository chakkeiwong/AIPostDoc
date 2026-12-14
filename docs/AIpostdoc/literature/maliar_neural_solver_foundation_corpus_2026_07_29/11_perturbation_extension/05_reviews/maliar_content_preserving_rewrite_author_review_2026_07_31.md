# Maliar Content-Preserving Rewrite: Author Review

Date: 2026-07-31

Status: `PROVISIONAL_LONG_FORM_CANDIDATE_HUMAN_READER_PENDING`

## Outcome

The 24-page summary-substitution attempt has been superseded by a 55-page
content-preserving candidate. The replacement starts from all eight frozen
scientific components, retains every protected heading, equation label, and
citation family, and adds reader bridges without moving required mathematics
to an appendix.

Candidate TeX:
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_content_preserving_linear_survey_2026_07_31.tex`

Candidate PDF:
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_content_preserving_linear_survey_2026_07_31.pdf`

- TeX SHA-256: `9d23e745bb7480391b72bcf2c2ac21e7d09307282f7f7441db57cb00ee6a2484`
- PDF SHA-256: `fd57af5ff9112bf5a36587003d6093acaa4c8b763135b0ef4fe6cfef8061465d`
- Bibliography SHA-256: `498eaff7c9ef9683157bfc895438a4c48ddc6e12fa7f2a267d204f1106ba0da5`

## Reader-Facing Changes

- The front matter now provides a one-page Part-level reading route, so the
  household begins on page 3 instead of page 6.
- Part I states the household question before the general computational
  taxonomy.
- Part II presents classical methods as successive answers to the object,
  domain, integration, and algebra bottlenecks.
- Part III states why a smooth growth laboratory is temporarily needed,
  distinguishes its shock-scale path `lambda` from household volatility
  `sigma`, and returns explicitly to the borrowing kink at regimes.
- Part IV stages the lifetime, Euler, AiO, constrained Euler, and Bellman routes
  without compressing their derivations.
- Part V introduces each neighboring method by the unresolved question it
  answers, without forcing materially different economies into household
  notation.
- Part VII retains every finding, candidate, criterion, veto, and falsifier but
  removes the repeated visible report-form labels.
- Repeated callout titles such as “What the literature changes” and “What the
  evidence does not establish” no longer interrupt the prose; their substantive
  statements remain in untitled, visually restrained callouts.

The `write-linear-scholarly-narrative` skill determined the cumulative
household-centered route and equation staging. The
`repair-scholarly-readability` skill determined the separate preservation,
mathematics, source, and typography evidence ledgers and the human-review
boundary.

## Four Ledgers

| Ledger | Author verdict | Evidence and remaining limit |
|---|---|---|
| Reader comprehension | Improved, human verdict pending | Full page-order read; Parts now have explicit entry questions and handoffs; formal checks cannot establish pleasure or effortless reconstruction |
| Mathematical integrity | Protected relations retained; bounded editorial corrections only | All 64 protected equation labels remain; shock-scale notation renamed consistently; `\lambda_k` typo repaired; one estimator newly labeled; no fresh MathDevMCP rederivation was needed because no claimed mathematical target changed |
| Source fidelity | Preserved within the frozen source boundary | All 38 citation families, source experiments, full-text/access qualifications, irrelevance dispositions, and search limits retained; no unavailable source upgraded |
| Typography and rendering | Pass with minor table warnings | 55 pages rendered and inspected; no clipping, undefined references, undefined citations, or overfull boxes; six underfull warnings occur in two legible narrow-column retrieval tables |

## Tool Results And Limits

| Check | Result | What it establishes |
|---|---|---|
| `latexmk -pdf -interaction=nonstopmode -halt-on-error` | Pass | Build and reference integrity only |
| Whole-document initialization | 95 units, 58 displays, 55 pages | Complete navigation inventory only |
| Hierarchy initialization | 154 nodes: 7 Parts, 53 argument sections, 35 support sections, 58 equations, one document node | Structural coverage only |
| Heading comparison | 135 of 135 retained in order | No structural content deletion |
| Equation-label comparison | 64 of 64 retained; one added | No labeled mathematical object deleted |
| Citation comparison | 38 of 38 retained | No cited literature family deleted |
| Surface audit | 58 displays, zero unlabeled displays | Display labeling and surface diagnostics only |
| Contact sheet and full-page checks | All 55 pages rendered; key pages 11, 17, 27--28, 43--45, 47, and 51 inspected at full resolution | Typography and navigation only |

The hierarchical tool misattributes some later nested-input units to page 55.
Those page fields are not used as continuous-read evidence. Actual PDF page
order and full-resolution images control the rendering review.

## Scientific Verdict

The Maliar target, the quantity computed by AiO, the conditional-independence
requirements, and the Bellman gross-return correction are unchanged. The
perturbation atlas remains `heuristic only`: it is a literature-derived design
hypothesis and not an implemented solver, convergence result, global solution,
or demonstrated improvement.

The candidate is `correct` as a preservation of the frozen report's checked
scientific content, subject to its existing source-access boundaries. Final
readability is `not checked by an independent human`.

## Decision Table

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
|---|---|---|---|---|---|
| Present the 55-page candidate for human reading | Complete frozen structural, mathematical, citation, method, improvement, and search content retained | No preservation, build, clipping, citation, reference, or source-boundary veto | Whether a prepared reader can reconstruct the whole argument without interruption | Obtain a prepared human's page-anchored reading verdict and repair only actual interruption points | R1 acceptance, publication readiness, solver correctness, implementation readiness, global accuracy, superiority, or downstream HMC validity |

## Human Reader Questions

The candidate remains open until a prepared reader can answer, without the
source paper, at least these cumulative questions:

1. Why is the solution a policy function, and which five numerical problems
   remain after choosing a flexible representation?
2. What did parameterized expectations, projection, simulation, sparse
   domains, and value methods each change?
3. Why is the perturbation derivation temporarily conducted in a smooth model,
   and exactly what fails at the household's borrowing kink?
4. Why does first order omit risk-level effects, what does second order add,
   and why is pruning not a broad-accuracy result?
5. Why does AiO use two conditionally independent draws, and why can its sample
   product be negative even though its population target is nonnegative?
6. How are constrained Euler AiO and Bellman AiO constructed, and what is wrong
   with the paper's displayed Bellman ratio relative to its transition?
7. Which design choice does each neighboring method change?
8. What is already implemented, merely documented, or absent in `dsge_hmc`?
9. Why do the seven improvement hypotheses occur in their stated order, and
   what would falsify each of the first three?

No author or automated review can answer this acceptance question on the
human reader's behalf.

