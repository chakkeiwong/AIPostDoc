# Scholarly Readability M1 Network-Rigidity Pilot Result

Date: 2026-07-19

Status: `COMPLETED_BOUNDED_PASS_TRANSFER_NOT_YET_ESTABLISHED`

## Decision

M1 passes as one bounded argument-first literature-synthesis pilot.  The final
13-page artifact is organized by four necessary revisions to the reader's
explanation rather than by paper summaries:

```text
network exposure is not behavior
-> a complete equilibrium reveals hidden composition but bundles mechanisms
-> state selection makes average rigidity insufficient
-> heterogeneous rigidity changes the propagation operator itself
-> a nested research comparison follows
```

This is a body and reader-path result, not a clean-build or sidecar result.  It
does not establish transfer, whole-dossier readability, general writing ability,
scientific correctness, or authority to build a model.

## Artifacts

- argument state:
  `docs/AIpostdoc/readability_mission/m1_network_rigidity_argument_state_2026_07_19.md`
- TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_network_rigidity_argument_pilot_m1_2026_07_19.tex`
- PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_network_rigidity_argument_pilot_m1_2026_07_19.pdf`
- final TeX SHA-256:
  `0bdbd9b11ff95b29ec35b6b2f3f65c9ac814eb6e00ccec933b3272127ea6d78c`
- final PDF SHA-256:
  `09278142cf3092df7b686fbaa97f416f7656f11af2e6af351bb4b2cee73ee8d5`

The 102-page dossier and earlier comparator artifacts were not modified.

## Frozen Reader-Test Answers

| Question | Answer available from final PDF | Verdict |
| --- | --- | --- |
| What is the live puzzle and why does it matter? | A fixed network plus average price rigidity cannot determine why equally exposed industries expand or contract; using that shortcut can reproduce a ranking without identifying its mechanism. | pass |
| What explanation is live before this part? | The tempting account is exposure plus one sectoral rigidity statistic. | pass |
| What evidence changes that explanation? | The accounting inverse lacks behavior; BCRM bundles nominal, network, investment, and mobility margins; Nakamura--Steinsson show selection and distribution dependence; Rubbo puts rigidity inside the propagation operator. | pass |
| Which source or equation is decisive, and what does it not establish? | Rubbo's `(I-Omega Theta)^{-1}` is the decisive interaction object.  It does not establish the result under state-dependent pricing, immobile labor, or dynamic capital. | pass |
| Why is the next part necessary? | Each belief-update box names the remaining insufficiency: accounting needs equilibrium, bundled equilibrium needs nominal isolation, symmetric nonlinear pricing needs a detailed network, and the interaction result needs a common-object test. | pass |
| What remains unresolved? | A common identified shock, production-industry definition, bilateral network, observable contract, pricing regime, and factor closure have not yet been held fixed together; source numerical results are not locally reproduced. | pass |
| What research action follows, and what would falsify it? | Compare homogeneous Calvo, heterogeneous Calvo, and state-dependent pricing under fixed shock/network/observables/factors; the interaction is weakened if the response vector is unchanged or disappears under a common object. | pass |

The answers were checked from the final extracted PDF text, not from the
argument-state sidecar.

## Four-Ledger Decision

| Ledger | Verdict | Evidence and remaining limit |
| --- | --- | --- |
| Reader comprehension | `bounded_pass` | Headings express explanatory turns; four belief updates state why the next part is necessary; the final research action follows from the sequence.  This does not certify the full dossier. |
| Mathematical integrity | `correct_relative_to_frozen_dossier_slice` | All 24 displayed source units match dossier Sections 2--6.  Equation roles, convergence, timing, equality status, and major assumptions are explained.  No independent source re-derivation or numerical execution was added. |
| Source fidelity | `pass_with_existing_source_limits` | Reported figures and vetoes match the frozen dossier; source results, cross-source inferences, and unresolved questions are separated.  Working-paper/final-version and code-execution limits remain. |
| Typography and rendering | `pass` | All 13 pages were rendered and inspected.  The final build has no LaTeX warnings, overfull/underfull boxes, duplicate labels, missing targets, or punctuation-space candidates.  One tool-reported repeated-word candidate was not reproduced by direct PCRE inspection. |

## Content Preservation

The artifact retains the selected slice's accounting equations, BCRM model and
estimation blocks, Nakamura--Steinsson nonlinear pricing and comparison table,
Rubbo network-Phillips and welfare blocks, reported quantitative results,
assumptions, empirical failures, and non-reproduction boundaries.  It does not
use deletion or fewer pages as the repair mechanism.  Section headings no
longer use the three paper names as the load-bearing outline.

## Method Evidence

The useful components were:

- freeze the reader task and source boundary before prose;
- keep competing explanations live;
- state reader belief before and after each evidence turn;
- require a reason why the next part is necessary;
- preserve separate source, inference, unresolved-question, mathematics, and
  rendering ledgers;
- end with a falsifiable research action rather than a summary inventory.

No PI intervention supplied the M1 section order or argument spine after the M0
contract.  There was one self-detected interface repair after rendering: the
contents page was separated from the title page, a verb typo was fixed, and
source-line hyphen breaks were removed.  This is ordinary artifact repair, not
method redesign.

## Next Decision

Proceed to M2 using the unchanged argument-state method on the preselected
13-page AI Postdoc Workbench product-design proposal.  The target was rechecked
immediately before M2: it remained clean in the shared worktree and retained the
M0 hashes.  M2 must create a separate TeX/PDF and must fail rather than redesign
the method if a PI-supplied global spine becomes necessary.
