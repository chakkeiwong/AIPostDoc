# BGS One-Volume Full Narrative Repair

Date: 2026-08-09

Status: `completed_author_repaired_candidate_pending_independent_human_reading`

## Human Contract

The primary reader is an educated economist or technically literate committee
member who is willing to learn the model but should not have to reconstruct why
one chapter or section follows another. The reader should be able to carry one
question from the first page to the committee verdict:

```text
How can a central-bank asset purchase raise investment while inflation and
consumption fall, and which parts of that explanation are supported by the
public BGS equations, code, and output?
```

The document remains one volume. No premise, derivation, qualification,
evidence boundary, or conclusion may be moved to a companion or suppressed
from the live route.

## Protected Comparators

- original protected baseline:
  `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf`
  (523 pages; SHA-256
  `d7476108aa741d65b0dfc17e9165f8fcff072a0f6df464848fd6c2fad573220b`)
- architectural predecessor:
  `docs/AIpostdoc/finalBGS/bgs_reader_journey_linear_repair_2026_08_08.pdf`
  (517 pages; SHA-256
  `d2cb89bdfbafa781f774163d18dbbc080726217a456289c4efdbb0a6475354d8`)

Both remain immutable. The editable successor lives in a new 2026-08-09
namespace.

## Skeptical Preflight

### Wrong-baseline risk

The 354-page and 503-page candidates are rejected comparators. Preservation is
tested against the protected 523-page source/PDF and the current 517-page
architecture.

### Local-optimization risk

Stock phrases such as `the next chapter now considers` do not pass. Each
handoff must name the economic or evidentiary object inherited from the prior
chapter, explain why it is insufficient, and state the question the next
chapter must answer. Repeated reader-state templates are a veto.

### Collapse risk

No existing `\\input`, equation, label, citation, figure, table, finding,
qualification, or source boundary may be removed or disabled. The dispatcher
and current one-volume route remain unchanged. Readability is not established
by shortening.

### Proxy-metric risk

Page count, source-line count, build success, label equality, and rendered-page
coverage are preservation and typography diagnostics only. They cannot certify
smooth reading. The final status remains human-review pending.

### Stale-context risk

The earlier claim of a broad rewrite was false: only about 0.5 percent of the
source changed. This pass must produce substantive body-prose deltas across the
complete live chapter route, not merely Part VI hierarchy changes.

### Stop conditions

Stop and repair before continuing if a bounded build loses a live label,
equation, citation, figure, table, or required evidence landmark; changes a
scientific verdict; creates a second route; introduces duplicate headings or
references; or makes a repaired transition depend on a later explanation.

The preflight passes with the isolated-successor, prose-only, bounded-build
strategy below.

## Argument Spine

1. Establish the three-sign puzzle and why a holder swap can matter only under
   heterogeneous constraints.
2. Build the household price of waiting, bank balance-sheet capacity, capital
   clock, macro propagation, and lower-bound path in dependency order.
3. Reopen those same links in GK, SW, OccBin, and efficient-OBC source notation;
   each source chapter pays for a named arrow rather than starting a survey.
4. Attach the BGS rows to the inherited arrows and retain only ambiguities that
   change a payoff, constraint, observable, or regime path.
5. Separate source incompleteness from runtime symptoms before using numerical
   evidence.
6. Let each computation answer one target-specific question, carry the answer
   into the next test, and then return the combined evidence to the purchase.
7. End with one diagnosis and one committee verdict.

## Bounded Repair Blocks

| Block | Live chapters | Main handoff obligation |
| --- | --- | --- |
| A | 1--3 | puzzle -> model grammar -> reconstruction target |
| B | 4--7 | bank capacity -> macro propagation -> lower-bound path -> efficient representation |
| C | 8--11 | causal mechanism -> GK/SW/OccBin/efficient-OBC source derivations |
| D | 12--18 | hidden-state object -> BGS rows -> candidate branches -> discriminating experiments |
| E | 19--21 | mathematical breaks -> runtime symptoms -> implementation/evidence tests |
| F | 22--23 | combined evidence -> located failures -> committee decision |

Each block receives source-specific entry and exit repairs, then a fresh build
or focused compile check before the next block. The whole candidate receives a
fresh final build and rendered inspection.

## Preservation Gate

The final live build must retain the protected baseline's complete label set,
including all equation, figure, visual, chapter, and Part labels. Source
inventories for references, citations, displayed equations, and image paths
must have no unexplained deletion. Required evidence landmarks and D-number
boundaries must remain present in extracted PDF text.

## Non-Claims

- author self-review is not human acceptance;
- preserved inventories are not readability evidence;
- prose repair does not establish mathematical truth or exact replication;
- the successor is not a release version until the user or colleague accepts
  the rendered document.
