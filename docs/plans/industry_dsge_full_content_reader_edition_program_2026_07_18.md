# Industry-DSGE Full-Content Reader Edition Program

Date: 2026-07-18

Status: `COMPLETE_WITH_LIMITS_FULL_CONTENT_ADDITIVE_READER_ACCEPTED_NO_BUILD`

## Correction

The preceding spine-rebuild program used the wrong objective.  It replaced the
102-page dossier with a 21-page synthesis and treated compression as a
readability improvement.  That was wrong relative to the user's request.  The
technical content of the original dossier is valuable; the problem is that the
reader must infer the intellectual spine from a sequence of source units.

The corrected objective is additive:

```text
preserve every line of the original dossier
-> add motivation and a visible causal story
-> group the complete technical readings into mechanism-led parts
-> explain why each source enters at that point
-> synthesize what each group teaches before moving on
-> retain every equation, qualification, access boundary, and nonclaim
```

The 21-page synthesis remains an orientation experiment.  It cannot serve as
the canonical reader or as evidence that the complete literature work became
readable.

## Reader Intent

The target reader is a macroeconomist or advanced doctoral student who knows
standard DSGE notation but has not read the 35-source corpus.  After reading the
full edition, the reader should be able to:

1. follow one story from the broad industry-response problem to the procurement
   sign puzzle and final PI choice;
2. understand why the next source or model family is introduced, rather than
   meeting it as an isolated paper summary;
3. distinguish exposure, behavioral propagation, identification, measurement,
   and decision evidence;
4. learn the role and limitations of every retained technical source;
5. recover the complete original equations, assumptions, results, disputes,
   source-version boundaries, and nonclaims; and
6. explain what each part adds, what it fails to settle, and why the next part
   is necessary.

## Frozen Baseline And Scope

| Item | Contract |
| --- | --- |
| Exact content baseline | `industry_dsge_literature_dossier.tex`, SHA-256 `f08e8ce3017e695b56171d78be80de1e6839a774b456399d1edd25608b51547b` |
| Baseline PDF | 102 pages, SHA-256 `7444f6daf3c3f53ca11ec74789259d60e325f7896954788c295b67904054342b` |
| New artifact | `industry_dsge_full_content_reader_edition.tex/.pdf` |
| Content rule | Every original TeX line must remain unchanged and in order; additions only |
| Scientific rule | No new source, result, ranking, benchmark, or research conclusion |
| No-build rule | No model/Dynare authoring, derivation program, calibration, simulation, estimation, or benchmark selection |
| Shared worktree | Do not edit mission-control state or other lanes |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the complete 102-page technical dossier be taught as one cumulative argument without deleting or weakening its content? |
| Comparator | The original full dossier, not the 21-page abridgment |
| Primary pass criterion | A reader can state the story, the purpose of each part, why each source follows the preceding one, and how the evidence narrows the PI decision while all original content remains present |
| Content-preservation veto | Any original TeX line is deleted, altered, reordered, or hidden from the compiled edition |
| Architecture veto | Additions are only an opening summary; the paper-by-paper body still lacks bridges and part-level synthesis |
| Teaching veto | Added prose merely announces paper titles, repeats abstracts, or supplies generic textbook motivation detached from the technical content |
| Source-fidelity veto | Added synthesis promotes a source result, removes a qualification, or changes the L4 ranking |
| Mathematical veto | Added explanation changes an equation's target, assumption, timing, dimension, or equality status |
| Interface veto | Added hierarchy or boxes produce clipping, unreadable density, broken references, or incoherent page breaks |
| Explanatory diagnostics | Page count, added-line count, headings, boxes, surface warnings, and PDF size |
| Not concluded | Scientific correctness, exhaustive coverage, benchmark/model readiness, novelty, causal validity, or PI selection |

## Skeptical Preflight

| Failure mode | Why the plan could pass while misleading | Control |
| --- | --- | --- |
| Shorter treated as clearer | This caused the failed prior result | No maximum page target; exact additive-content gate; page count has no promotion role |
| Original content nominally preserved but buried | Appending a summary before the same source pile would not repair the reading path | Insert mechanism-led part openers, source-to-source bridges, and part synthesis inside the complete document |
| Decorative navigation | Part titles and colored boxes could add appearance without teaching | Every addition must answer: what was learned, what remains unresolved, why this source comes next, and how it changes the decision |
| Unsupported synthetic story | Cross-source prose can become stronger than the underlying evidence | Reuse only claims already present in the dossier's L3/L4 synthesis; label source result, cross-source inference, and open question |
| Repetition creates fatigue | Adding all of the 21-page synthesis verbatim would duplicate technical content | Use concise teaching bridges and checkpoints; do not paste the abridgment wholesale |
| Part grouping implies model ranking | Visual order can be mistaken for benchmark choice | State that parts are pedagogical and preserve the no-benchmark boundary |
| Bulk editing corrupts equations | A large rewrite can alter math silently | Copy the baseline mechanically, then make insertion-only patches at section anchors; verify the original is an exact ordered subsequence |
| Page-level defects escape global checks | A clean log does not show dense or broken pages | Render all pages as contact sheets and inspect every added page plus representative technical pages at readable resolution |

The plan passes preflight because content preservation is machine-checkable,
the intervention occurs throughout the document rather than only at the front,
and comprehension is judged through cumulative teaching questions rather than
length or typography.

## Default And Assumption Audit

| Choice | Provenance | Status | Failure mode | Early diagnostic |
| --- | --- | --- | --- | --- |
| Separate full reader edition | Shared-worktree safety and historical preservation | Reviewed default | Competing canonical artifacts | Reset memo will distinguish full reader, original technical baseline, and abridged orientation experiment |
| Six mechanism-led parts | Existing L3/L4 synthesis and source order | Editorial hypothesis | Parts feel arbitrary or imply a benchmark | Each opener states its question, source roles, and transition; each close states the cumulative finding |
| Original source order within parts | Source dependencies already embedded in the dossier | Reviewed default | Chronology remains dominant | Add explicit source-to-source bridges; part questions, not author names, control the reader's mental model |
| Additive boxes and interludes | Readability skill's layered-document pattern | Editorial hypothesis | Decoration without comprehension | Cold-reader test asks for the function of the addition, not recall of its color or label |
| No equation rewriting | Editorial scope and mathematical-risk control | Reviewed default | Existing opaque equations remain uneven | Add explanation only where part-level mechanism needs it; retain equation audit limits honestly |
| No new search | Existing L4 closure | Reviewed boundary | A missing source is concealed | Preserve blocker wording and defer conditional source recovery to L5 |

## Full Reader Architecture

### Prologue: The puzzle and the route

- retain the existing abstract and reader guide;
- add a concrete running example following a public order through recipient,
  suppliers, customers, prices, wages, and measurement;
- add a visual story map showing how the six parts answer successive questions;
- state how to read a technical source unit: question, object, equation,
  discriminator, result, limit, handoff.

### Part I: From connection to behavioral propagation

Complete original units: common network language; BCRM; Nakamura--Steinsson;
Rubbo; Pasten--Schoenle--Weber; Foerster--Sarte--Watson; AOT; Baqaee--Farhi;
Barsky--House--Kimball; Cantelmo--Melina.

Teaching purpose: start with accounting exposure, then add dynamics, pricing,
shock origins, factor incidence, durability, and labor mobility.  Close by
showing why no single model family determines the industry response.

### Part II: From model mechanisms to empirical objects

Complete original units: Nekarda--Ramey; Ramey; Ottonello--Winberry; global
networks; Bloom; BEA measurement.

Teaching purpose: show how treatment, timing, unit of heterogeneity, dynamic
path, and accounting construction constrain what a model can claim.

### Part III: The fiscal sign puzzle and its closest explanations

Complete original units: procurement network; aggregate fiscal comparator;
sector origin; Big G; allocation/rationing; recipient firm growth.

Teaching purpose: build the recipient--supplier--customer puzzle as a sequence
of increasingly discriminating comparators, not six unrelated papers.

### Part IV: The hidden clock behind procurement responses

Complete original units: public procurement clock; fiscal foresight; contractor
returns; maximum-FEVD news; large-information factor methods.

Teaching purpose: explain why timing is a gate inside the fiscal mechanism
question and why no statistical proxy supplies a contract event clock by label.

### Part V: The strongest alternative and boundary branches

Complete original units: uncertainty network incidence; realized versus
expected volatility; endogenous links; public volatility measurement;
real-options investment; fixed-network precautionary pricing; foreign prices.

Teaching purpose: construct the same-treatment price--action--link alternative
and explain why it is scientifically serious but less feasible.

### Part VI: Integration and decision

Complete original units: cross-source synthesis; can/cannot conclude table; L3
survey; L4 candidate packet; tree closure; PI decision; source boundaries;
nonclaims; full bibliography.

Teaching purpose: make the cumulative argument explicit and give the reader a
decision after, rather than instead of, the full evidence.

## Execution

1. Mechanically copy the original dossier to the full reader edition.
2. Add only new macros, prologue material, part openers, bridges, and synthesis
   checkpoints through targeted insertion patches.
3. Verify with a line-subsequence checker that every original line appears
   unchanged and in order in the reader edition.
4. Compile the full PDF and run deterministic surface checks.
5. Render the complete PDF and inspect all inserted surfaces plus representative
   equations/tables before and after every part boundary.
6. Run a cold-reader test on the full story and one source transition per part.
7. Retract the prior canonical-reader claim, designate the full edition as the
   canonical reader, and retain the 21-page file as an orientation experiment.
8. Write a consolidated result and update the reset memo.

## Stop Conditions

Stop if content preservation fails, an overlapping agent edits one of the in-
scope files, an added bridge requires a new scientific claim or source, or the
repair would cross the no-build gate.  Do not stop because the document becomes
longer; length is expected when teaching layers are added to preserved content.
