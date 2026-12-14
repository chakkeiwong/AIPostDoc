# Chapters 20–30: final bounded recurrence regression

Date: 2026-10-22. Reviewer: `/root/monograph_tail_review`.
Scope: manuscript review only; no manuscript edits or numerical model runs.

## Verdict

The named Chapter 20–22 repairs are present and teach the intended connections.
R14 and R15 pass this bounded regression. R16 is locally satisfied in Chapter 22
and in the inspected technical-result entries, except for two small identity
reminders still needed at the openings of Chapter 28 §§28.2 and 28.5. Those
reminders do not change any result. They make the model identity available
before the reader reaches its numbers.

This is not whole-monograph acceptance, a claim that every technical paragraph
has been decompressed, or human-reader acceptance. The earlier deletion audit
remains the record of what was cut, retained, relocated, or recast.

## Artifact binding and coverage

All build paths below are under
`docs/AIpostdoc/finalBGS/release_2026_10_21/build_evidence`.

| Build | Pages | PDF SHA256 | Use in this review |
|---|---:|---|---|
| `recurrence_exec_v7` | 532 | `b19963924a4e681312165705e0c43371cedc1f7ba0b172aa4566fa9bc7dd1736` | Fresh reading and targeted page-image inspection. |
| `recurrence_exec_v9` | 532 | `f265f026c6af9043388deae017a7f610169a7a6f53a35d84992c37efed0d3527` | Final inheritance check after the parent's earlier-chapter repairs. |

Both manifests record build exit code zero and
`source_unchanged_during_build=true`. The PDF filename is
`bgs_release_candidate_2026_10_21.pdf`. Page references in this report are
physical PDF pages; printed folios are physical page minus 15.

Fresh coverage comprises:

- A continuous extracted-text reading of physical pp. 354–403, covering
  Chapters 20–22 and the entry into Chapter 23.
- Inspection of the principal result entries through Chapters 23–30: matched
  likelihood comparisons, posterior and synthetic results, author-output
  replay, OBC checks, published-figure/table reproduction, and the final
  source/code cross-reference. This was a result-entry review, not a continuous
  reading of every page of those eight chapters.
- A continuous extracted-text check of physical pp. 448–469 for the specific
  Chapter 28 questions. This includes the whole synthetic-history section,
  its transition to later model choices, author replay, and the entry into
  local OBC checks.
- Targeted rendered-page inspection, including pp. 370–371, 376–377 and
  395–396. The changed transitions and figure labels render without clipping.

`technical_evidence_archive.tex` is byte-identical between `monograph_v7` and
`recurrence_exec_v7`, with SHA256
`b1120beee349182dce8b002f78fde28e0653ae8b30d907987cd15bf9f1677a7a`.
That preservation is not itself a readability verdict.

For v7→v9, the tail reader route, synthesis, scalar-filter scene, technical
archive, technical wrapper and detailed-computation include are byte-identical.
The candidate-archive change is confined to its earlier Chapter 16 branch;
the Chapter 23 branch is unchanged. A PyMuPDF comparison found identical
extracted text on every physical page from 354 through 532. Consequently the
tail findings below carry to v9. No new visual inspection of v9 was needed
for an unchanged tail; this is an inheritance check, not a second fresh read.

The earlier report `tail_deletion_dispositions.md` supplies the v16→v7
deletion dispositions, active-include checks, and original R14–R16 findings.
Those comparisons were not repeated here. In particular, inactive source
survival is not counted as reader-facing retention, and this report does not
reopen earlier-chapter candidate-specification changes assigned elsewhere.

Skeptical preflight: a longer PDF, successful build, repeated equation or
unchanged source cannot by itself show better learning. This regression asks
whether the named missing explanation is present at the point of use and
whether different historical models and calculations remain distinguishable.
It does not treat prose repair as validation of historical computations.

## Closed findings

| Finding | Confirmed reader-facing result |
|---|---|
| Chapter 20 callback, R14 | The opening recalls Chapter 2's output-gap example: prediction 0.8, observation 1.4, updated estimate 1.1. It then introduces the distinct 8/10/9 bank-net-worth example. The examples are no longer conflated. |
| Chapter 21 economic ridge, R15 | Banker survival/continuation is connected to bank value, surviving net worth and lending capacity. The investment-shock scale is connected to investment efficiency, capital installation and returns. The local ridge relation is explicitly an illustration. |
| Chapter 21 figure label | The horizontal axis says banker survival, rather than identifying theta as a generic amplification coefficient. |
| Chapter 21 evidence identity | The 54-dimensional captured author sampler remains separate from the 46-parameter local candidate and its short, nonmixing runs. The local illustration is not presented as a structural BGS equation or a proof of global nonidentification. |
| Diagnosis transition | The five-premise bridge is restored, and the text distinguishes mathematical error, source ambiguity, incomplete specification and insufficient evidence through the different changes each requires. |
| Typo | “true root be” now has the missing space. |
| Chapter 22 recurrence, R16 | The purchase is reconnected to spreads, investment, capacity, inflation, real returns and consumption. The investment maximum in 2014Q3 remains distinct from the inflation and consumption minima in 2014Q1. |

The inspected technical entries generally name their calculation sufficiently
to prevent a nearby success from being transferred to another target. Examples
include the Chapter 23 distinction between limited-B16 software agreement,
D140 author-output replay and local OBC failures; the current active-liquidity
comparison in Chapter 25; and Chapter 28's explicit transition from local
synthetic evidence to the released author objects and then back to local
regime tests. Units, sample lengths, draw counts, dates and finite search
domains are stated at many consequential results. This is a finding about the
inspected entries, not an exhaustive identity audit of every number.

## Two remaining Chapter 28 entry repairs

Line anchors below refer to
`recurrence_exec_v9/source/technical_evidence_archive.tex`; they are identical
to v7 at these locations.

### 1. §28.2: identify the historical one-point comparison before its numbers

At physical p. 448, lines 738–747 begin with “The candidate” and “the leading
restricted raw-mode surface,” then give a 45-dimensional prior surface and
eleven observables. The reader must infer that this is the historical
limited-B16 comparison. A reader arriving from Chapter 25 can instead carry
forward the current active-liquidity candidate and its four-point comparison.
The later statement that the result does not establish active liquidity limits
the claim but is not as clear as naming the model before the calculation.

The exact identity is already established at lines 491–498: the likelihoods
`-952.7910998947327` and `-952.8445861069526` belong to limited-B16 D139A,
its `d139a_m` row and `.mod` replay; D285 is the separate active-lambda
four-point experiment. This is therefore a local retrieval defect, not a
missing-evidence or wrong-number finding.

Minimal proposed replacement for the first entry sentence:

> This is the historical limited-B16 comparison (D139A), a 45-parameter model
> with eleven matched observables evaluated at one raw/mode point. It predates
> the active-liquidity four-point comparison described in Chapter 25.

Retain the held-fixed conditions, likelihood/prior decomposition, log-unit
residual and limitations that follow. No rerun is implied.

### 2. §28.5: name the model before the generator history

At physical pp. 451–452, lines 901–922 distinguish the two invalid generating
definitions from the corrected comparison. That repair is valuable and should
stay. However, the first corrected residual is attributed only to “the
restricted bridge.” The table's final row at lines 938–939 introduces the
limited-B16→D246→active-liquidity sequence, but does not explicitly assign the
initial generator/chain sequence to limited B16. The first prose B16 reminder
appears later, and the explicit shift to D246 and then active liquidity arrives
at lines 1793 onward, physical p. 465.

Minimal proposed opening reminder:

> The generator repairs and generated-data chains described first below belong
> to the historical 45-parameter limited-B16 model. The final paragraphs trace
> the later move to the D246 source-led model and then the active-liquidity
> candidate; each numerical result retains its own model and generating
> assumptions.

Keep the distinctions between failed shock-name lookup, mismatched declared
scale, scale-consistent generation, matched-input likelihood agreement and
unsettled posterior recovery. Keep the later model transitions in place.
The existing selected-point tolerance, correlated interval counts, split/drift
warnings and finite-sample objective qualifications must not be weakened.

## Disposition and limits

R14 and R15 need no further repair for the findings assigned to this review.
R16 needs the two short Chapter 28 identity reminders above, followed by a
build and local rendered check of the changed entries. Repeating the model
names here serves the user's requested reduction in cognitive load; a distant
provenance reference is insufficient for a reader entering a technical result.

The long chronological synthetic record still has a different reading use
from the main narrative. Its 29-item historical recap and repeated run
descriptions were inspected for identity and interpretation, not accepted as
an optimally paced monograph passage. This bounded pass preserves substantive
reference content and does not certify that every technical page is linear,
decompressed or pleasant to read.

No new numerical reproduction, source-paper audit or human reading study was
performed. Broader policy acceptance, complete-Part/whole-book cumulative
judgment and human acceptance remain with the parent program. This report is
the only repository edit made for this regression.
