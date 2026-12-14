# Maliar Survey Linear-Narrative Reconstruction

Date: 2026-07-31

Status: `BOUNDED_OPENING_PILOT_HUMAN_READER_PENDING`

## Purpose

Rewrite the Maliar--Maliar--Winant literature survey under the updated
reader-facing prose policy and the updated linear-scholarly-narrative skill.
The current 56-page document is scientifically useful but fails as sustained
scholarly writing. It remains the protected content baseline, not the
structural template for the rewrite.

This is literature and document work only. It does not authorize solver
implementation, training, GPU work, likelihood or HMC execution, default
changes, publication, commit, or push. The no-build gate remains active.

## Human Contract

The reader is a macroeconomist who understands dynamic programming and a Taylor
expansion but has not studied neural solution methods or higher-order
perturbation. The running case is the borrowing-constrained household used by
Maliar, Maliar, and Winant. Its recurring decision is how much cash to consume
today when tomorrow's income is uncertain.

From the bounded opening alone, the reader should be able to explain:

1. why the solution is a policy function rather than one optimal number;
2. why the borrowing limit creates two economic regimes;
3. what perturbation expands and what the deterministic steady state supplies;
4. why first order is certainty equivalent and what second order adds;
5. how recursive substitution contaminates a higher-order truncation and why
   pruning repairs the recursion rather than the off-center approximation;
6. why a local polynomial can be excellent near its center and wrong in a
   constraint region; and
7. why this failure motivates a flexible residual correction without yet
   establishing that a neural network is accurate.

The reader should not need the Maliar paper or an appendix to recover any of
those premises.

## Argument Spine

The household begins with a simple recurring choice. At first it is tempting to
look for a formula for consumption. The borrowing limit shows that one smooth
formula must already negotiate two regimes. Uncertainty then places tomorrow's
policy inside today's Euler equation, so the unknown is a function fixed point.

Perturbation offers a disciplined local answer: solve the deterministic steady
state, differentiate the equilibrium conditions, and obtain the nearby shape
of the policy. First order gives the slope but no risk-induced displacement;
second order gives curvature and the leading volatility correction. A small
geometric example then reveals the central obstacle: a polynomial can match a
policy and its derivatives at one point while crossing feasibility or bending
the wrong way farther out. Pruning prevents the polynomial from manufacturing
terms outside the retained order during simulation, but it cannot move the
Taylor center or cure a kink.

That leaves a precise question for the next unit: should the solver move the
local approximation, use several local descriptions, or let a flexible
function learn the remaining correction from the equilibrium equations?

## Updated-Policy Diagnosis Of The Failed Baseline

The 56-page baseline has several material prose defects:

- the household is introduced, set aside, and reconstructed after two Parts;
- a complete Part uses paper or method names as the load-bearing outline;
- routine callouts titled `What the literature changes` and `What the evidence
  does not establish` turn qualifications into a visible template;
- the final agenda repeats `Literature finding`, `Candidate`, `Criterion and
  veto`, and `Falsifier` seven times;
- workflow nouns such as `gate`, `veto`, `candidate`, `status`, `baseline`, and
  `promotion` leak into reader-facing economics;
- tables and enumerations summarize distinctions that should first be learned
  through the running household; and
- frequent defensive sentences obscure positive results before naming a
  specific mistaken inference.

Text counts support the diagnosis but do not establish it: the rendered
baseline contains 48 instances of `does not`, 19 of `cannot`, 15 of `veto`,
seven repeated improvement templates, eight takeaway boxes, and six boundary
boxes. The defect is the repeated rhetorical function observed in the PDF, not
the counts themselves.

## Baseline

- root TeX SHA-256:
  `aeb3260415300c7b362b6bff13e903931556d7a37d557d0d37694cf91227770f`
- perturbation Part SHA-256:
  `532afcd1579ed3d5ada847e35e862642a9cebaf95f33507f3fea8275b78260cf`
- PDF SHA-256:
  `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`
- rendered length: 56 pages
- disposition: `FAILED_READER_FACING_WRITING_BASELINE_CONTENT_PRESERVED`

The frozen copy lives under
`11_perturbation_extension/05_reviews/frozen_56_page_pre_narrative_rewrite/`.

## Content Preservation

The rewrite may reorder, merge, restage, or move material to source sidecars,
but it may not silently delete:

- the household timing, feasibility, Euler, complementarity, and Bellman
  derivations;
- the AiO two-draw identity and its conditional-independence requirements;
- the direct finding that exact Fischer--Burmeister is not classically
  differentiable at the origin;
- the direct finding that the displayed Bellman ratio omits the gross return
  implied by the paper's transition;
- the perturbation distinctions among order, pruning, basis transformation,
  center/path/regime movement, and Taylor projection;
- the exact `dsge_hmc` implemented/documented/absent boundary;
- the access limits and explicit irrelevant-source dispositions; or
- the evidence required before a future perturbation-informed neural method
  could be compared scientifically.

Every removed equation, citation, assumption, or material qualification must
be accounted for before a final whole-document candidate can replace the
baseline.

## Bounded Pilot

The first rewrite covers one 8--12 page narrative unit only. It will contain:

1. the household's recurring choice and timing picture;
2. the borrowing-limit kink and the Euler/complementarity relation;
3. the unknown policy as a function fixed point;
4. first- and second-order perturbation in the household's notation;
5. a geometric picture comparing a local polynomial with a kinked feasible
   policy;
6. the recursive-substitution problem and pruning; and
7. the open question that motivates broader local information and neural
   residual correction.

Papers will appear as evidence at the point where their idea changes the
household explanation. The prose will not use routine nonclaim boxes, visible
review templates, or project-management vocabulary.

## Pilot Criterion

Author review passes only if the rendered unit lets a prepared reader retell
every turn in the argument, interpret each displayed equation in the household
case, and explain why the next question follows. Compilation, page count,
source count, equation count, or reduced warning-word counts are typography or
style diagnostics only.

The pilot remains `HUMAN_READER_PENDING` even after author review. Under the
updated skill, a failed bounded unit blocks expansion. The full survey will not
be rewritten until the user or another prepared human has judged the pilot's
actual reader path.

## Skeptical Plan Audit

### Wrong baseline

The former plan treated the 56-page survey as a successful structure needing a
perturbation extension. Human feedback rejects that assumption. The protected
baseline now preserves scientific content only; its outline, callout system,
and improvement template have no default authority.

### Proxy criteria

Fewer caveats, fewer sections, shorter length, a clean build, and a validated
structure inventory cannot pass the pilot. The primary criterion is the
reader's reconstruction of the causal and mathematical sequence.

### Stop conditions

Expansion stops if the pilot still reads as a taxonomy, introduces formal
objects before the household creates their need, relies on later explanation,
uses generic teaching language in the manuscript, or loses a checked
scientific/source boundary. A human failure triggers repair of the same unit,
not expansion.

### Hidden assumptions

The running household is selected because it is the source paper's own
pedagogical model and supports timing, constraints, perturbation, residual
learning, and validation in one case. It is not assumed to represent every
DSGE or heterogeneous-agent model; generalizations enter only where a cited
method requires them.

### Commands and artifacts

TeX editing, compilation, page rendering, and a bounded source check answer the
writing question. Solver execution, new literature campaigns, and code changes
would not. The final human judgment cannot be supplied by the authoring agent.

### Verdict

`PASS_AFTER_REJECTING_EXISTING_OUTLINE_AS_DEFAULT`. The bounded pilot may be
written. Full-document expansion remains locked behind human feedback on the
pilot.

## Execution Order

1. freeze the failed 56-page baseline;
2. create the bounded opening TeX using the preserved bibliography;
3. compile and render every pilot page;
4. repair all author-detected scientific, narrative, equation, and typography
   defects in the pilot;
5. bind the pilot hashes and four-ledger author review; and
6. stop at `BOUNDED_OPENING_PILOT_HUMAN_READER_PENDING`.

## Pilot Close

The bounded opening was compiled and read in order on 2026-07-31. Its final
TeX SHA-256 is
`dd7c2801af19dc35e253c0abe1c448bb0711b35d0fcd7ae18b595fe9c1587302`;
its eight-page PDF SHA-256 is
`87c490aea2da95109c6b82b20faf296fecefec7fd1fc0bec697fd036b4a08d36`.
The author review repaired one float that separated the recursive-transition
sentence from its equation. All pages were reread after the repair. The result
is recorded in
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/11_perturbation_extension/05_reviews/maliar_linear_narrative_opening_author_review_2026_07_31.md`.

No further Parts were rewritten. Expansion remains blocked on human feedback
about the reader path of this exact PDF.
