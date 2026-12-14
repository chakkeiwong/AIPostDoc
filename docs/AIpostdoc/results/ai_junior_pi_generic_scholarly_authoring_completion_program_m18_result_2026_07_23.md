# Generic Scholarly Authoring Completion Program: M18 Result

Date: 2026-07-23

Status: GENERIC_PROGRAM_EXECUTED_M18_CANDIDATE_PRODUCED_R1_PENDING

## Mission And Scope

The mission is to build and validate AI Junior PI as a research-autonomy system
that can conduct a coherent, technically serious research program and return a
human-readable report. The current scholarly document is a regression fixture
only. This execution therefore evaluates reusable authoring behavior, not the
scientific completion of the fixture topic.

The no-build gate remains active. No benchmark, model, project derivation,
calibration, simulation, estimation, data-panel construction, or
research-question promotion occurred.

## Program Produced

Plan:

docs/plans/ai_junior_pi_generic_scholarly_authoring_completion_program_2026_07_23.md

Implementation:

scripts/scholarly_authoring_program.py

Tests:

tests/scholarly_harness/test_authoring_program.py

The program provides four topic-neutral operations:

~~~text
frontier --manifest FILE --output FILE
validate --manifest FILE --baseline-tex FILE --candidate-tex FILE
delta --baseline-tex FILE --candidate-tex FILE --output FILE
surface --tex FILE --pdf FILE --output FILE
~~~

It does not generate prose, score readability, choose a source-specific
mechanism, or certify mathematical/source truth. Its role is to make the next
unresolved work visible, preserve document order and adjacent reader context,
compute actual source deltas, protect equations and bibliography blocks, and
keep surface candidates at the human-disposition boundary.

## Gaps Addressed

### Ordered frontier

The program reads the existing hierarchy and locks to the earliest unresolved
document, Part, argument, support, equation, density, global-audit, or
regression obligation. It reports the active node's actual parent and adjacent
argument context and explicitly marks a no-edit diagnosis boundary.

On M18 the frontier remains open at the first document-contract field, with
1,759 unresolved obligations. This is a fail-closed process result, not a
readability failure and not a completion claim.

### Content-preserving delta

The delta operation binds both TeX files and computes body changes from their
bytes. It separately reports prose recomposition, equation-block changes, and
bibliography changes. It detects bracket-display mathematics as well as
equation environments. A self-reported body-change flag is not accepted.

The M17-to-M18 delta is:

| Quantity | Result |
| --- | ---: |
| Added body lines | 102 |
| Replaced/deleted prose lines | 47 |
| Equation blocks before | 118 |
| Equation blocks after | 118 |
| Equation blocks changed | No |
| Bibliography changed | No |
| Computed body changed | Yes |

The replaced lines are prose recomposition, not technical deletion. The
program marks this as prose_recomposition_requires_semantic_review; it does not
silently promote preservation.

### Surface/interface routing

The surface operation reports equation counts, unlabeled displays, repeated
words, and punctuation candidates with current TeX/PDF hashes. It explicitly
sets readability_certified to false and requires human disposition.

For M18 it reports 118 displays, 10 unlabeled displays, and two visible
repeated-word candidates (value value). The deterministic surface audit also
continues to report the broader long-sentence and punctuation candidates. No
candidate was mechanically rewritten merely to improve a diagnostic count.

## M18 Candidate

TeX:

docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_program_m18_2026_07_23.tex

PDF:

docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_program_m18_2026_07_23.pdf

Supporting records:

- docs/AIpostdoc/results/r1_program_m18_manifest.json
- docs/AIpostdoc/results/r1_program_m18_authoring_brief.md
- docs/AIpostdoc/results/r1_program_m18_frontier.json
- docs/AIpostdoc/results/r1_program_m18_delta.json
- docs/AIpostdoc/results/r1_program_m18_surface.json
- docs/AIpostdoc/results/r1_program_m18_surface_audit.md

The compiled artifact is 119 pages with 178 headings, 36 argument sections,
118 displayed equations, 115 unique labels, zero duplicate labels, zero
missing reference targets, and zero placeholder markers.

## Reader-Facing Changes

The candidate preserves every existing equation block, table, source
qualification, and bibliography entry. It adds teaching prose in two generic
classes:

1. Mechanism-equation staging. Around the previously unlabeled stock-flow,
   durability, policy, posterior, firm-production, and network-parameter
   displays, the prose now states why the object is needed, what it establishes,
   and what it does not identify. The displays remain unchanged.
2. Source-role synthesis. The three long Part-VI source-role passages now
   lead with evidence functions: treatment and response object, incidence and
   factor margins, timing/information roles, action-versus-price roles, and
   structural comparator roles. The source names remain, but they no longer
   carry the argument by themselves.

Rendered inspection of pages 29--30 and 105--110 found:

- the stock-flow equations now have an explicit state/value/sign route;
- the research-program paragraph presents evidence roles before source roll call;
- the timing branch states the dated-treatment question before listing proxies;
- the uncertainty branch separates treatment, action, and structural-comparator
  roles; and
- no technical material was deleted to achieve the improved route.

This is positive bounded reader evidence. It is not an independent-reader
verdict.

## Program Review And Repairs

The program was reviewed adversarially before accepting the run as evidence.
The following generic defects were found and repaired:

1. Equation nodes were appended after prose nodes, so the frontier was not
   literal source order. The program now restores source-line order.
2. Document, support, and equation obligations could inherit the wrong adjacent
   argument context. Context now follows the actual argument ancestor.
3. Bracket displays were not protected by the delta checker. They are now
   hashed with equation environments.
4. A nonempty but invalid density disposition could look resolved. The frontier
   now validates the disposition vocabulary itself.
5. An invalid anti-local verdict could count as filled. The frontier now treats
   invalid verdicts as unresolved.
6. Bibliography comparisons falsely reported changes when neither file had a
   bibliography. The comparison now distinguishes absent bibliographies from
   changed ones.

These repairs are generic and are covered by adversarial tests. No fixture term
or current source title appears in the implementation or its tests.

## Verification

~~~text
python3 docs/AIpostdoc/validate_mission_control.py
accepted: true

pytest -q \
  tests/scholarly_harness/test_authoring_program.py \
  tests/scholarly_harness/test_hierarchical_readability.py \
  tests/scholarly_harness/test_whole_document_audit.py \
  tests/scholarly_harness/test_scholarly_surface_audit.py
31 passed

latexmk -pdf -interaction=nonstopmode -halt-on-error \
  industry_dsge_full_content_program_m18_2026_07_23.tex
119-page PDF produced; final latexmk pass up to date
~~~

The hierarchical validator rejects the M18 manifest as incomplete because its
semantic fields, regressions, independent-reader verdict, and PI verdict remain
unfilled. The program validator also rejects process_complete for the same
reason. These failures are required and honest.

## Decision

~~~text
GENERIC_SCHOLARLY_AUTHORING_PROGRAM_IMPLEMENTED
PROGRAM_REVIEWED_AND_REPAIRED
M18_CONTENT_PRESERVING_CANDIDATE_PRODUCED
R1_WHOLE_DOCUMENT_ACCEPTANCE_NOT_ESTABLISHED
~~~

The program closes the identified engineering routing gaps at the focused test
level and produces a materially improved M18 regression artifact. It does not
close the scholarly acceptance boundary. The remaining requirements are a
genuine unit-specific semantic ledger, complete Part/cumulative/document
regressions, independent low-context reading, and the PI verdict. No R2 or
model-building action is authorized by this result.
