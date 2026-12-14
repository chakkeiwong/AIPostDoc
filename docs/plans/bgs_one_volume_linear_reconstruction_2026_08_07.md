# BGS One-Volume Linear Reconstruction

Date: 2026-08-07

Status: `one_volume_candidate_pending_independent_human_reading`

## Human Contract

The target reader is a prepared economist or technically literate committee
member who needs to understand the BGS QE sign pattern and judge what the
paper, code, and public outputs establish.  The reader must be able to follow
one uninterrupted chain:

```text
QE puzzle
-> household and asset pricing
-> constrained-bank mechanism
-> macro propagation
-> lower-bound path solution
-> BGS Appendix C reconstruction
-> candidate branches and source/code diagnosis
-> pydsge and Dynare object
-> numerical and public-object evidence
-> one qualified committee verdict
```

No required premise, definition, derivation, evidence qualification, or
conclusion may live in a second volume.  Technical detail is inserted at the
point where the preceding question makes it necessary.  Source-order material
is retained only once and is introduced as the derivation of the mechanism just
explained, not as a new route.

## Protected Baselines

- Protected fallback: `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf`
- Current safe-architecture candidate: `docs/AIpostdoc/finalBGS/bgs_safe_architecture_release_candidate_2026_08_07.pdf`
- Current candidate companion: `docs/AIpostdoc/finalBGS/bgs_safe_architecture_release_candidate_2026_08_07_companion.pdf`

These artifacts are evidence and rollback points.  They are not overwritten by
this candidate.

## Integration Rule

Render the full GK/SW/lower-bound source-led foundation once, then the full BGS
source-led derivation and candidate analysis once, then the paper/code issue
chapters, implementation witnesses, and detailed evidence once.  Do not render
the 191-page causal route followed by a detailed route, and do not append the
former companion after a verdict.

Use concise causal passages only as openings and handoffs for the detailed
chapters.  Delete or suppress true duplicate source summaries, technical
chronologies, and committee verdicts while preserving their equations,
findings, limitations, source anchors, and falsifiers in the one route.

## Skeptical Preflight

- Comparator: protected source and current candidate inventories, not page
  count.
- Primary criterion: every required object appears once in a cumulative
  reader path and the next chapter answers the question left by the preceding
  one.
- Vetoes: companion-only premise, a second foundation, source-order restart,
  technical chronology before the object it documents, conclusion before
  supporting evidence, removed equation/finding/source boundary, fatal build,
  unresolved reference, duplicate label, or protected-baseline mutation.
- Explanatory diagnostics only: page count, word count, label count, warning
  count, and automated page-layout flags.
- Non-claims: compilation and self-review cannot establish human readability,
  mathematical truth, exact BGS replication, or final release acceptance.

## Planned Verification

1. Compare source inventories and labels against both protected baselines.
2. Compile in a fresh temporary directory and resolve all references and labels.
3. Render the opening and every major handoff through the single conclusion.
4. Inspect for repeated foundation, source-order restart, post-verdict restart,
   detached captions, and missing equation interpretation.
5. Reconcile every removed or relocated substantive object before any
   provisional handoff.

The candidate closes as
`one_volume_candidate_pending_independent_human_reading` unless an independent
reader supplies the release verdict.

## 2026-08-08 Structural Repair Record

The isolated candidate now renders one 354-page volume.  The computational route
is ordered as:

```text
computed economic object
-> Dynare implementation witness
-> detailed numerical evidence
-> computed-results interpretation
-> one committee conclusion
```

The dispatcher stops the implementation-only render at the Dynare boundary, the
old compact evidence summary is suppressed in the live path, and the detailed
evidence chapter owns the numerical sections directly.  Reader-facing prose no
longer directs the reader to a verification companion or a second technical
route.  Four obsolete visual recalls were replaced by direct prose because their
placements are not in this route.

Verification:

- fresh `latexmk` build in `/tmp/bgs_one_volume_linear_candidate_2026_08_07_r4`;
- 354 pages, SHA-256 `10763c0e664c6e34f3d8e3ff37f5e1148f321fef83c7c77f789254e97288664d`;
- no undefined or multiply-defined references in the final build log;
- rendered inspection of the title/opening, computational handoff, evidence
  figures, and conclusion pages;
- protected fallback and safe-architecture hashes unchanged.

The repository whole-document audit initializer currently reports a recursive
include because the live TeX dispatcher intentionally self-inputs the shared
source to select a bounded chapter window.  This is a validator/tooling mismatch,
not a PDF build failure; the candidate is not promoted on that basis.  Human
whole-volume reading remains required.

## 2026-08-08 Regression Repair And Successor

The 354-page candidate was a real content regression. Its source files retained
material that the live dispatcher did not render: the complete errors-and-gaps
synthesis, the causal foundation route, the alternative-specification and
scientific-cross-check chapters, and several latest evidence boundaries. A
companion or source-side retention is not reader-facing preservation.

The dated successor `bgs_one_volume_linear_candidate_2026_08_08` restores those
blocks in one cumulative route. It also restores a visible latest-evidence
boundary before the detailed numerical checks, including the restricted D275 /
D276 bridge boundary, D252--D255 predecessor-only synthetic scope, and the D336
185-period OBC veto. The historical compact summary remains source-retained but
suppressed to avoid a duplicated route.

Verification:

- fresh `latexmk` build in `/tmp/bgs_one_volume_linear_candidate_2026_08_08_r7`;
- 503 pages, SHA-256 `7674c4398bc4bc9e0c781c96dd4f64c989c9c0d0841d77febe98c4384dddbd96`;
- visible `Alternative BGS Specifications`, `Scientific Cross-Checks`, `The Latest Evidence Boundary`, `How New Evidence Changed The Interpretation`, `Where the Reconstruction Still Breaks`, `Back To The Purchase`, and `Reader's Notation And Equation Guide`;
- provenance appears before the single conclusion and the reference guide follows it;
- no fatal TeX, undefined-reference, multiply-defined-reference, or duplicate-label diagnostics in the final build log;
- protected baseline hashes unchanged.

This is still `one_volume_candidate_pending_independent_human_reading`. The
larger page count is evidence that omitted substantive material was restored,
not evidence of readability or release acceptance.
