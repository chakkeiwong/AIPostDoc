# BGS mathematical and notation repair plan

Date: 2026-08-01

## Purpose and reader standard

Build an isolated successor to the 507-page hierarchy-repaired BGS report. The
successor must help a technically serious chemist, physicist, or researcher who
does not already know DSGE economics follow the economic question, each dated
object, the algebra connecting successive equations, the physical or economic
meaning of the result, and why the result matters for the paper or code.

The local teaching order is:

```text
QE puzzle -> economic object -> why it is needed -> staged derivation
-> interpretation and limiting case -> paper/code consequence
-> next necessary question
```

Length reduction is not an objective. Equations, derivations, limitations,
source qualifications, evidence, and figures may not be removed merely to make
the report shorter. Repeated material may be recomposed only when every copy is
given a distinct teaching purpose and the full derivation remains in the reader
path.

## Protected comparator

- PDF: `docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.pdf`
- SHA-256: `1569a934fb70c685bcb2c7cc037f756f0b2ea94eac07ed47f466223c49e0e91c`
- rendered length: 507 pages
- extracted text: 207,976 words
- graphics calls: 54
- source root: `docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.tex`

The comparator source and PDF are read-only for this pass. The candidate will
use the separate `bgs_math_notation_repaired_2026_08_01` namespace.

## Findings to repair

1. Derive the bank value function's linearity rather than jumping from marginal
   values to a linear formula. State the conjecture, homogeneity argument,
   recursive verification, coefficient meanings, and limiting case in the main
   derivation; make repeated scene/archive versions point to that complete
   derivation without deleting their intuitive role.
2. Put utilization cost in the compact household budget and Lagrangian so their
   capital first-order condition follows from the stated problem.
3. Resolve the long-bond coupon deflator date from the source-led nominal/real
   bond equations and explain the convention where the return is introduced.
4. Define every symbol in the liquidity fixed point at first use, including the
   local meaning of `theta` and `rho_cbl`, and flag the change from earlier
   notation.
5. Re-derive the long-bond linearization from its level relation. Either show the
   steady-state price cancellation or state and justify a normalization.
6. Repair the second-order product expansion for `Omega=M H`, retaining the
   steady-state `M` factor unless an explicit normalization makes it one.
7. Tie the liquidity trend factor directly to the balanced-growth C.76 source
   row and explain why the factor appears.
8. Add local translations at genuine notation switches (`Omega`, `Psi`,
   `theta`, `lambda`, `mu`, `sigma`, `xi`, `R^k`, and the three `phi`
   conventions). Do not globally rename source symbols or rely only on the final
   notation guide. Restate the scene capacity example through the actual
   incentive inequality rather than an undefined adjusted capacity.
9. Distinguish a liquidity share from a percentage-point observable and give the
   conversion explicitly. Label the first federal-funds observation equation as
   a model-unit/pre-annualization bridge or make the scaling consistent.
10. Use one lower-bound equality convention throughout: binding for
    `chi<0`, slack for `chi>=0`, with equality assigned to the slack regime as
    an explicit tie-break.
11. Keep the repeated OBC numerical example but separate its jobs: the scene
    supplies intuition and the main derivation supplies complete algebra with a
    cross-reference.
12. Correct the small numerical defects (`8.80`, the over-precise liquidity
    coefficient) and remove the stray section-depth command if it has no active
    structural purpose.

## Source and evidence checks before editing

- Inspect the source-led consol equations and their nominal-to-real conversion
  before changing coupon timing.
- Reconstruct the long-bond linearization line by line from the displayed level
  equation before changing its coefficient.
- Inspect the definitions and steady states behind `Omega=M H` before choosing
  between a retained factor and a normalization.
- Inspect C.76 and its balanced-growth definitions before explaining the trend
  factor.
- Compare each compact household row with the already expanded household budget,
  Lagrangian, and capital first-order condition.

## Execution

1. Validate repository and scholarly-readability mission control and record the
   comparator hash and metrics.
2. Copy the comparator source into the isolated namespace and make internal
   input paths self-contained.
3. Perform the source checks above and record derivations in the reader-facing
   passages, not merely in this plan.
4. Repair source-grounded mathematical defects first, then derivation pedagogy,
   then notation, units, regime conventions, repeated-example roles, and small
   numerical defects.
5. Build the candidate with `latexmk -pdf` until cross-references settle.
6. Compare candidate against the protected comparator using the same commands:
   PDF pages, `pdftotext` word count, labels, displayed-math openings,
   `BGSVisualPlacement` calls, and `includegraphics` calls. Inspect deleted
   source lines. Any unexplained loss of technical or teaching content is a
   veto, not an efficiency gain.
7. Determine all changed PDF pages from text comparison. Render every changed
   page, its immediate neighbors, and downstream Part/chapter boundary pages;
   inspect equations, headings, paragraph attachment, overflow, blank bodies,
   and pagination.
8. Run the existing whole-document/page diagnostics against the candidate where
   compatible and retain a candidate-specific review note.
9. Prepare a bounded packet containing the old finding, old passage, repaired
   passage, surrounding definitions, and focused mathematical questions. Ask a
   fresh Claude instance for read-only review using fixed output bounds.
10. Repair concrete confirmed findings, rebuild, and repeat the relevant
    preservation and rendered-page checks.

## Skeptical plan audit

- **Wrong baseline:** controlled by an immutable PDF hash, source root, page
  count, extracted-word count, and graphics count. The dirty worktree is not
  used as the comparator.
- **Proxy mistaken for success:** compilation, pages, words, equation counts,
  and review files are regression screens only. Success requires actual
  reader-facing mathematical explanation at every named defect.
- **Hidden source assumption:** M1, M3, G3, and G4 cannot be edited from memory;
  their source/level equations must be inspected first.
- **Content-collapse risk:** unexplained deletion, a material drop in displayed
  mathematics/figures, or replacement of derivations by summaries vetoes the
  candidate.
- **Notation-rewrite risk:** global mechanical renaming could destroy fidelity
  to BGS and its code. The plan therefore uses local translations at switch
  points and retains source notation where the source is being reconstructed.
- **Duplicate-repair risk:** the OBC example is not deleted. Its two occurrences
  receive distinct jobs and explicit routing.
- **Environment mismatch:** build commands run from `docs/AIpostdoc/finalBGS`
  against the isolated root; all internal paths must resolve within the new
  namespace.
- **Pagination risk:** changed prose can move hundreds of later pages. Changed
  pages, neighbors, and downstream chapter/Part openings must be rendered and
  inspected after the final build.
- **Review overclaim:** fresh Claude review is a bounded independent witness. It
  cannot certify mathematical truth, panel readability, or human acceptance.
- **Stop conditions:** stop and repair before review if the build fails, source
  checks remain unresolved, protected files change, technical content is lost,
  or rendered pages contain overflows/orphaned material. End state is
  `candidate_built_human_reader_pending`, never reader acceptance.

Audit verdict: the plan answers the requested defects without using shortening,
front matter, file counts, or governance records as substitutes for rewriting.
Execution may proceed subject to the stated source checks and vetoes.
