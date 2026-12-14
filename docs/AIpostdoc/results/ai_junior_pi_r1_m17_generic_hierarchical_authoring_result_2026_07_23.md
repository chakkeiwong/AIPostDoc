# AI Junior PI R1 M17 Generic Hierarchical Authoring Result

Date: 2026-07-23

Status: `generic_program_implemented_and_repaired_m17_candidate_produced_r1_in_progress`

## Mission And Scope

The mission is to build and validate AI Junior PI as a generic
research-autonomy system that can produce a coherent, technically serious,
human-readable report with minimal PI intervention. The current scholarly topic
is a regression fixture only. No rule in the new program interprets that topic,
names one of its sources, or assumes its section titles.

The active capability milestone remains
`R1_HUMAN_READABLE_LITERATURE_SURVEY`. The no-build gate remains active: this
execution did not select a benchmark, author a model, derive the project model,
calibrate, simulate, estimate, or promote a research question.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Product question | Can one generic authoring program prevent flat form filling, local repair, structural density counts, and self-reported deltas from substituting for a hierarchical whole-document argument? |
| Comparator | The prior complete full-content M16 report, not a short synthesis or deleted-content variant. |
| Engineering pass | Literal hierarchy coverage, actual parent ancestry, current file hashes, a computed baseline body delta, exact Part/cumulative/document regression schedules, genericity tests, and fail-closed malformed input. |
| Scholarly pass | A reader-facing repair must preserve content and make the nominated dense run easier to enter, traverse, and leave. Human readability is not an automated pass condition. |
| Vetoes | Topic-specific source or section rules; readability scores; density used as a deletion signal; generated boilerplate used to complete the semantic manifest; author self-review used as independent-reader or PI acceptance. |
| Nonclaims | No R1 acceptance, mathematical or source-truth certification, independent-reader acceptance, selected benchmark, scientific correctness, or product readiness. |

## Generic Program

The reviewed plan is:

`docs/plans/ai_junior_pi_generic_hierarchical_scholarly_authoring_program_2026_07_23.md`

The implementation is:

`scripts/scholarly_hierarchical_readability.py`

It provides:

```text
init --tex FILE --pdf FILE [--baseline-tex FILE] --output MANIFEST
validate --manifest MANIFEST
brief --manifest MANIFEST --output FILE
```

The hierarchy is literal:

```text
document
-> Parts/chapters
-> argument sections
-> support sections
-> displayed equations
```

Detailed semantic obligations are concentrated at document, Part, and argument
scale. Support sections record compact, actual-parent rollups. Every displayed
equation remains covered and classified without pretending that inventory is
mathematical validation. Density nominates a layering decision but never implies
deletion.

## Skeptical Implementation Review

The first implementation was not accepted from its passing tests. A direct
contract audit found six generic defects:

1. Equations were counted but were not literal hierarchy nodes.
2. A support section could claim any argument section as its parent.
3. A final candidate could self-report a body delta without binding an actual
   baseline file.
4. One arbitrary cumulative row could satisfy the regression requirement.
5. Malformed review or regression rows could cause an exception instead of an
   explicit validation failure.
6. The authoring brief showed the structural frontier but not the unresolved
   semantic obligations.

The implementation and tests were revised. It now:

- emits equation nodes and checks exact node counts;
- computes the true argument ancestor for every support rollup;
- hashes a named baseline and recomputes whether the document body changed;
- requires Part regressions in document order and cumulative prefixes after
  every two Parts;
- rejects failed regressions for a repaired-and-regressed claim;
- returns controlled errors for malformed rows;
- displays unresolved document, Part, argument, support, equation, and artifact
  obligations in the brief; and
- requires substantive independent-reader and PI evidence only when those claim
  scopes are requested.

The program source contains none of the test topic terms checked by the suite,
including the topic name, method family, policy example, candidate version
names, or a particular Part number.

## M17 Regression Candidate

| Artifact | Evidence |
| --- | --- |
| TeX | `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.tex` |
| PDF | `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.pdf` |
| Baseline | `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_whole_document_m16_2026_07_22.tex` |
| TeX SHA-256 | `5e692358db0625f6b276a59110e872ee4c8bce3c70bdcc34f582de5bfbbab36d` |
| PDF SHA-256 | `f40cd64a3082faa42645216fb2538cd1ae4547a4be8c783f6f80014161a9eb9a` |
| Rendered length | 118 pages |
| TeX lines / approximate words | 7,156 / 43,706 |
| Structure | 178 headings, 118 displayed equations, 115 unique labels |
| Reference surface | 0 duplicate labels, 0 missing reference targets, 0 placeholders |

The M16-to-M17 body diff is exactly 25 inserted teaching lines around one dense
technical inventory. It deletes nothing and changes no table, equation,
individual disagreement, source qualification, or scientific conclusion.

The first M17 draft used a four-item numbered orientation list before the
existing 28-item inventory. Normal-resolution inspection showed that this
duplicated the content's visual form, added list fatigue, and made the numbering
ambiguous. The repaired M17 expresses the same route as a four-pass prose
paragraph:

```text
mechanism
-> object
-> identification
-> cross-source measurement
```

It then explains that the inventory is a set of failure tests rather than a
second paper catalogue, and closes by showing why those tests make the next
comparator section necessary.

## Hierarchical Execution Evidence

The corrected manifest and brief are:

- `docs/AIpostdoc/results/r1_hierarchical_m17_manifest.json`
- `docs/AIpostdoc/results/r1_hierarchical_m17_authoring_brief.md`

The initialized tree has:

| Node class | Count |
| --- | ---: |
| Document | 1 |
| Parts | 6 |
| Argument sections | 36 |
| Support sections | 148 |
| Displayed-equation nodes | 118 |
| Total | 309 |

Corrected Part spans are 8--33, 33--49, 49--61, 61--72, 73--87, and 88--118.
The final Part is structurally different from the first five: it contains 7
tables, 59 list items, 10 callouts, and no displayed equations. This is a useful
layering signal, not a readability score or deletion recommendation.

The manifest deliberately remains at `stage: diagnosis`, `claim_scope:
not_reviewed`. Validation returns `accepted: false` with 1,756 missing semantic
obligations. This is the correct result: the execution did not generate stock
sentences for 190 scholarly nodes merely to obtain a green validator. The
manifest is an honest frontier map, not whole-document reader evidence.

## Rendered Audit

Normal-resolution pages 1, 88, 91--95, and 111--113 were inspected after the
final build; extracted text covered the complete PDF. At the tested boundaries:

- page 1 states the phenomenon, aggregate blind spot, competing mechanisms,
  answer target, framework payoff, and no-build boundary;
- page 88 explains why the complete technical integration is evidence rather
  than an appendix to a short answer;
- pages 91--94 give the dense inventory a conceptual entry and causal exit
  without deleting it;
- page 95 turns the accumulated disagreements into controlled claims; and
- pages 111--112 return to the opening puzzle and state the remaining scientific
  choice and no-build boundary.

The surface audit still nominates 10 unlabeled displays, 4 repeated-word
candidates, 3 punctuation-spacing candidates, and several long synthesis
sentences. These are inspection candidates. This execution did not mechanically
rewrite them because no inspected defect justified a broader topic-document
edit.

## Four-Ledger Verdict

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | `bounded_author_evidence_positive` for the repaired dense run and its entry/exit; no independent-reader verdict. |
| Mathematical integrity | `unchanged_not_revalidated` because the repair changed no equation or mathematical claim; all 118 displays remain inventoried, but correctness is not certified. |
| Source fidelity | `preserved_by_body_delta` because the candidate only adds navigation/synthesis around retained source-qualified content; source truth is not independently certified. |
| Typography and rendering | `pass_with_candidates` after a clean 118-page build and normal-resolution inspection; deterministic surface candidates remain. |

## Verification

```text
pytest -q \
  tests/scholarly_harness/test_hierarchical_readability.py \
  tests/scholarly_harness/test_whole_document_audit.py \
  tests/scholarly_harness/test_scholarly_surface_audit.py
23 passed

python3 /home/chakwong/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  /home/chakwong/.codex/skills/repair-scholarly-readability
Skill is valid!

python3 docs/AIpostdoc/validate_mission_control.py
accepted: true
```

The installed `repair-scholarly-readability` skill now records literal
hierarchy, true support ancestry, bound baseline deltas, exact cumulative
prefixes, and unresolved-obligation reporting. The update contains no regression
topic rules.

## Decision And Remaining Frontier

Decision:

```text
GENERIC_HIERARCHICAL_PROGRAM_IMPLEMENTED_AND_ADVERSARIALLY_REPAIRED
M17_READER_FACING_REGRESSION_CANDIDATE_PRODUCED
R1_REMAINS_IN_PROGRESS
```

The generic engineering gaps named in this program are closed at the focused
test level. The M17 regression demonstrates a content-preserving teaching layer
and also exposed and repaired one generic failure mode: navigation can worsen
density when it duplicates the form of the material it organizes.

The remaining limits are scholarly and evidentiary:

- the 309-node hierarchy is initialized but does not contain a genuine complete
  semantic read;
- Part VI remains intrinsically dense despite the improved route;
- the complete document has not received an independent low-context reader
  verdict under the acceptance questions;
- the PI has not accepted the report; and
- one fixture cannot establish general AI Junior PI research autonomy.

The next justified action is independent review of the M17 full report, followed
by the PI verdict. Any requested repair should be translated back into a generic
capability failure before changing the program. R1 cannot be accepted from this
result note, the test suite, the compilation, or the author's bounded inspection.
