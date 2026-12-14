# AI Junior PI R1 M17 Review

Date: 2026-07-23

Status: `M17_REVIEWED_R1_ACCEPTANCE_NOT_ESTABLISHED`

## Review Scope

This review evaluates the full-content M17 candidate against the active
`R1_HUMAN_READABLE_LITERATURE_SURVEY` standard. The industry-DSGE dossier is a
developmental regression fixture; it is not the AI Junior PI mission. The
review therefore asks whether M17 provides evidence for a generic
research-autonomy and human-readable-authoring capability.

Reviewed artifacts:

- `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.tex`
- `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.pdf`
- `docs/AIpostdoc/results/r1_hierarchical_m17_manifest.json`
- `docs/AIpostdoc/results/ai_junior_pi_r1_m17_generic_hierarchical_authoring_result_2026_07_23.md`

The mission-control validator passes, the no-build gate remains active, and no
benchmark, model, calibration, simulation, estimation, or research-question
promotion was performed.

## Standard Applied

R1 requires one rendered report that lets a prepared reader:

1. understand the phenomenon, stakes, blind spot, and answer target;
2. see serious competing explanations before formal machinery;
3. follow cumulative questions, evidence, and belief updates rather than a
   sequence of papers;
4. understand why each important equation or object is introduced, what it
   establishes, and what it cannot establish;
5. distinguish robust, model-dependent, empirical, and source-local claims;
6. understand how each Part advances the whole and why the next Part is needed;
7. see the research program emerge from the survey; and
8. recover the main argument without sidecars or primary papers.

The process standard additionally requires exhaustive ordered coverage,
unit-specific semantic judgments, equation classifications, complete-Part
regressions, cumulative regressions after Parts II, IV, and VI, a complete
document regression, and independent-reader and PI verdicts. These controls are
evidence requirements; they do not mechanically certify readability.

## Findings

### P0: R1 acceptance is not supported by the M17 evidence

`docs/AIpostdoc/results/r1_hierarchical_m17_manifest.json` is still at
`stage: diagnosis` and `claim_scope: not_reviewed`. Its document contract is
empty, all six Part reviews are unresolved, all 36 argument-section reviews are
unresolved, all 148 support rollups are unresolved, and all 118 equation
classifications are unresolved. The validator correctly rejects it with 1,756
semantic obligations.

The manifest also contains no Part regressions, no cumulative regressions, no
complete-document regression, no global-audit verdicts, no independent-reader
verdict, and no PI verdict. The artifact delta is real, but the
`reader_facing_delta` field is empty. Therefore compilation, hierarchy counts,
and the author's bounded inspection cannot support a whole-document R1 claim.

Classification: `acceptance_blocker`, not a defect in the PDF itself.

### P1: The reader-facing M17 change is local, not exhaustive

The M16-to-M17 TeX diff is exactly 25 inserted teaching lines around the
Part-VI “Twenty-eight disagreements” inventory. No other body material changed:
no equation, table, source qualification, disagreement item, or scientific
conclusion was edited.

The local change is useful regression evidence. It gives the dense inventory a
four-pass route (mechanism, object, identification, and cross-source
measurement), identifies it as a set of failure tests rather than a second
catalogue, and explains why the comparator lesson follows. It demonstrates a
generic density-routing capability, but it does not demonstrate that the same
reader standard was applied across all six Parts, 36 argument sections, 148
support sections, and 118 displays.

Correct classification:

```text
generic hierarchical tool regression: positive
whole-document R1 acceptance: not established
```

### P1: Part VI still imposes source-roll-call cognitive load

The rendered Part-VI route is materially clearer than the unstructured
inventory, but the synthesis still carries many mechanisms, evidence roles,
source limits, and contribution claims in single paragraphs. The most visible
anchors are:

- `industry_dsge_full_content_hierarchical_m17_2026_07_23.tex:6284`, a 95-word
  “Closest papers” paragraph;
- `industry_dsge_full_content_hierarchical_m17_2026_07_23.tex:6398`, a 95-word
  timing-literature roll call;
- `industry_dsge_full_content_hierarchical_m17_2026_07_23.tex:6530`, a
  multi-source uncertainty comparison.

The problem is not abbreviated author names or excessive page count. It is
that several reader belief updates are deferred until after a long list of
source roles. This remains a significant R1 interface risk. The material must
be taught as a causal comparison, not merely retained in a better-labelled
catalogue. It is not a reason to delete the source-rich content.

### P1/P2: Equation exposition and interface audit remain open

The deterministic surface audit finds 118 displayed equation environments, of
which 10 are unlabeled and 97 labels are not referenced through ref-like
commands. The 10 unlabeled displays occur at source lines 439--443, 1699--1711,
1892--1898, 1921--1923, 1959--1961, 2368--2371, and 2569--2571.

These are inspection candidates, not automatic mathematical defects. Each
display still needs a role classification (mechanism-bearing or support), an
introduction and plain-language interpretation, assumptions/timing, source
anchor, limiting-case or sign intuition where relevant, and a next-connection
judgment. The manifest currently records none of those classifications. The
review therefore makes no claim about mathematical correctness or source
equivalence.

The unlabeled displays at lines 1699--1711 (durability stock-flow), 1892--1923
(durability and mobility), and 2368--2371 (heterogeneous-firm production) are
especially important because they carry mechanism interpretation even though
they are not later referenced by labels. They should be reviewed first.

### P2: Surface typo and punctuation candidates remain unresolved

The surface audit reports four repeated-word candidates and three
space-before-punctuation candidates. The candidates include `Ramey Ramey`,
`equation Equation`, two `value value` instances, and source lines 1705, 2761,
and 3924. These may be macro, mathematical, or extraction false positives, so
they must be checked beside the rendered PDF before any edit. They are not an
R1 verdict by themselves, but leaving them unclassified means the human
interface audit is incomplete.

## Positive Evidence

- The opening states the phenomenon, aggregate blind spot, competing mechanisms,
  exact answer target, framework payoff, and no-build boundary before the
  technical route (`...hierarchical_m17_2026_07_23.tex:173-217`).
- Part I moves from exposure to equilibrium behavior, rigidity, shock origins,
  and price/factor incidence rather than presenting those sources as an
  undifferentiated bibliography.
- Parts II--V generally distinguish treatment, outcome, timing, source object,
  and identification limits, and their headings reveal an argument.
- Part VI explicitly says why the retained technical corpus is evidence rather
  than an archive (`...hierarchical_m17_2026_07_23.tex:5400-5421`).
- The final pages return to the opening public-order puzzle and leave the
  remaining research choice to the PI (`...hierarchical_m17_2026_07_23.tex:6636-6662`).
- The PDF compiles to 118 pages with 178 headings, 118 displays, 115 unique
  labels, zero duplicate labels, zero missing reference targets, and zero
  placeholder markers.
- The focused engineering tests pass: 23 tests in the hierarchical,
  whole-document, and surface-audit suites.

These are positive reader-facing and engineering observations, not a positive
independent-reader verdict.

## Standards Matrix

| Standard | Verdict | Basis and limit |
| --- | --- | --- |
| Mission alignment | `pass` | The change tests generic authoring capability; the topic remains a fixture. |
| No-build gate | `pass` | No model-building or scientific execution occurred. |
| Content preservation | `pass` for this delta | The diff adds teaching prose and deletes no technical content. |
| Opening motivation | `author evidence positive` | The opening answers the motivation contract; independent reading is pending. |
| Local Part-VI route | `bounded positive` | The dense inventory has a clearer entry and exit. |
| Cumulative whole-document spine | `not established` | The only reader-facing delta is local and no semantic coverage ledger is complete. |
| Equation exposition | `not reviewed` | All 118 displays are inventoried, but none has a completed semantic classification in M17. |
| Source fidelity | `not certified` | Source boundaries are carefully written; source truth and mathematical correctness were not independently rechecked. |
| Rendering and surface | `pass with candidates` | Build and structural references are clean; typo/interface candidates remain. |
| Part/cumulative/document regression | `not validator-certified` | Required regression rows are absent from the manifest. |
| Independent reader | `pending` | No low-context independent verdict is recorded. |
| PI verdict | `pending` | No PI acceptance or research-question decision is recorded. |
| R1 milestone | `in progress` | M17 is developmental evidence, not an accepted literature survey. |

## Decision

M17 is a useful, content-preserving local regression of the generic hierarchical
authoring program. It is not a whole-document R1 acceptance candidate in the
evidentiary sense required by mission control. The correct milestone state is

```text
R1_IN_PROGRESS
M17_GENERIC_HIERARCHICAL_REGRESSION_POSITIVE
WHOLE_DOCUMENT_ACCEPTANCE_NOT_ESTABLISHED
```

No repair to M17 is authorized by this review. The report should not advance to
R2 or cross the no-build gate on the basis of this artifact.

## Required Next Evidence

If the program continues toward R1, the next artifact should be a genuine
semantic ledger, not another local prose patch:

1. freeze the current M17 TeX/PDF hashes and document contract;
2. read the PDF sequentially in ordered segments of at most six pages, with
   rendered evidence for every page and prior-segment exit state carried into
   the next segment;
3. complete the six Part judgments, 36 argument judgments, 148 support
   rollups, 118 equation classifications, and global contradiction,
   terminology, promise, and introduction/conclusion audits;
4. record Part regressions in document order, cumulative regressions after
   Parts II, IV, and VI, and one complete-document regression;
5. obtain an independent low-context reader verdict using the R1 questions;
6. obtain the PI verdict; and
7. only then decide whether a generic authoring failure warrants a new
   content-preserving candidate.

The semantic ledger must remain unit-specific and evidence-based. Generated
stock sentences, page counts, contact sheets, compilation, and density metrics
must not be used to fill it or to certify readability.

## Verification

The review reran:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 /home/chakwong/.codex/skills/repair-scholarly-readability/scripts/scholarly_surface_audit.py \
  docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.tex \
  --pdf docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.pdf
python3 scripts/scholarly_hierarchical_readability.py validate \
  docs/AIpostdoc/results/r1_hierarchical_m17_manifest.json
pytest -q tests/scholarly_harness/test_hierarchical_readability.py \
  tests/scholarly_harness/test_whole_document_audit.py \
  tests/scholarly_harness/test_scholarly_surface_audit.py
```

Results: mission control accepted; surface build and structural checks passed;
the hierarchical manifest was rejected as incomplete with 1,756 unresolved
obligations; and the focused test suite passed 23 tests.
