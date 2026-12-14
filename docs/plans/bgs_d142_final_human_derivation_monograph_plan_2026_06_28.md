# BGS D142 Final Human-Readable Derivation Monograph Plan

Date: 2026-06-28

## Objective

Correct the D141 target-class error by expanding the existing source-led BGS
derivation document into the real final-report genre: a human-readable
mathematical monograph.

The target artifact is not a dossier, packet, index, validation report, or
governance artifact. It is a book-style derivation and reconstruction report
that a senior PI or first-year PhD macro-finance reader can read without
keeping the predecessor papers open.

Target mature scale:

```text
150-250 pages, with roughly 200 pages as the working target
```

Seed artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
```

The seed is already an 85-page derivation document. D142 grows that document.
D141 may be cited only as an internal evidence sidecar for code-comparison
facts and nonclaim boundaries.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the BGS reconstruction be written as a human-readable, source-led derivation monograph rather than an artifact/governance packet? |
| baseline/comparator | Existing 85-page source-led derivation document; source papers GK2013, SW2007/Pfeifer, GI2015 OccBin, Boehl 2021, Boehl-Strobel 2020, and BGS Appendix C; D139A/D140 only as scientific code-comparison evidence. |
| primary pass criterion | A compiled book-style PDF exists, grows the derivation body, hides internal governance/artifact machinery from the reader-facing body, and states that it is a draft unless it reaches the mature 150-250 page monograph standard. |
| veto diagnostics | A short dossier is called final; file paths or artifact inventories appear in the monograph body; governance/status labels appear in the monograph body; the PDF does not compile; code evidence is listed as artifacts rather than explained as scientific checks; the report accuses the paper without ruling out alternative explanations. |
| explanatory diagnostics | Page count, table of contents, rendered-text leakage search, source-led equation coverage, common-sense read, remaining page-gap map. |
| nonclaims | No unique BGS truth unless separately proven; no source YAML/data/model edits; no independent Dynare counterfactual claim unless separately proven; no posterior economic interpretation beyond existing evidence; no published-paper-error accusation from D139A/D140 alone. |
| result artifact | New D142 monograph directory under `docs/AIpostdoc/thesis_snapshots/`, seeded from the 85-page derivation document. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the baseline is the 85-page derivation document, not the D141 evidence dossier. |
| proxy metric drift | PASS WITH GUARD: page count is a scale sanity check only; acceptance requires human-readable derivation and argument. |
| missing stop condition | PASS: stop if the PDF becomes a dossier, if TeX fails after focused repair, or if a scientific claim would require new runtime/model evidence. |
| unfair comparison | PASS: D139A and D140 are not compared to the full BGS paper as if they certify the same surface; they enter only as bounded scientific cross-checks. |
| hidden assumption | PASS: the plan records D141 as evidence sidecar only and requires the monograph body to suppress artifact archaeology. |
| stale context | PASS: incorporates PI correction that "final report" means a roughly 200-page derivation monograph. |
| artifact irrelevance | PASS: sidecars support the monograph; they do not substitute for reader-facing pages. |

Audit verdict:

```text
D142_PLAN_AUDIT_PASS_FOR_HUMAN_DERIVATION_MONOGRAPH_REPAIR
```

## Reader-Facing Style Contract

The monograph body may include:

- mathematical derivations;
- source-led equation sequences with citations;
- notation harmonization when needed for equations;
- BGS delta arguments;
- typo, ambiguity, and branch explanations;
- code and posterior evidence only as scientific narrative;
- final verdict and remaining uncertainty in ordinary scholarly prose.

The monograph body must not include:

- artifact inventories;
- file-path explanations;
- plan IDs or phase IDs;
- governance labels;
- validation-table prose;
- internal close-record language;
- "we produced Dxxx" chronology;
- success claims based on artifact count.

## First-Year PhD Reader-Learning Expansion Standard

PI correction after the 155-page checkpoint: the document still reads too
much like assembled technical notes. The next progress-bearing frontier is not
minimal cleanup. It is deliberate explanatory expansion so that a first-year
PhD reader who has not read BGS and is not yet comfortable with DSGE models can
understand the framework.

This means more pages are expected and desirable when they do real teaching:

- introduce the problem before the derivations;
- explain why GK, SW, OccBin, Boehl, and BGS appear in this order;
- state the economic question before each block of equations;
- name the state, control, shock, pricing, measurement, and solution objects
  before manipulating them;
- decompress BGS-specific deltas and ambiguity nodes into plain-language
  model choices;
- show how a candidate model is built from branch choices rather than listing
  cryptic labels;
- give Chapter 7 enough background that a reader understands why computation
  is discussed and what pydsge--Dynare agreement does and does not prove.

Revised reader target:

```text
First-year PhD reader, unfamiliar with BGS, not yet fluent in DSGE notation.
```

Revised scale expectation:

```text
The mature target remains roughly 200 pages, but the reason for growth is
reader-learning decompression, not page count itself.
```

Skeptical audit for this expansion:

| risk | audit response |
| --- | --- |
| random-note accumulation | FAILS CURRENT STATE: the body has strong local derivations but insufficient global teaching architecture. Repair by adding an introduction and chapter roadmaps. |
| cryptic branch labels | FAILS CURRENT STATE: Chapter 6 names ambiguity nodes before the reader has a plain-language candidate-building story. Repair by adding a candidate construction narrative and branch-decision table. |
| computation without context | FAILS CURRENT STATE: Chapter 7 assumes too much about likelihood, same-surface checks, and author-output replay. Repair by adding a non-BGS-reader background section. |
| page-count proxy | PASS WITH GUARD: more pages are required only when they explain mechanisms, derivation steps, candidate choices, or evidence standards. |
| finality overclaim | PASS WITH GUARD: expansion improves reader understanding but still does not certify final BGS truth or final code. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the monograph be expanded from technical notes into a teachable derivation chapter sequence for a first-year PhD reader unfamiliar with BGS/DSGE? |
| baseline | 155-page clean D142 PDF after the lower-bound, C.75/C.77, C.79/liquidity, and claim-class expansions. |
| primary criterion | Rebuilt PDF with material new reader-facing pages: real introduction, systematic roadmap scaffolding, decompressed Chapter 6 candidate logic, and Chapter 7 computational background. |
| veto diagnostics | Added pages are artifact/governance prose; branch logic remains label-first and cryptic; Chapter 7 still assumes the reader knows the BGS paper and DSGE likelihood machinery; PDF fails or rendered text leaks internal process language. |
| result artifact | Updated D142 TeX/PDF plus refreshed close/gap record. |

## Chapter Growth Plan

| part | mature target pages | content |
| --- | ---: | --- |
| Preface and reader map | 8-12 | what BGS combines; what the report proves and does not prove; notation guide |
| GK2013 constrained-bank/QE foundation | 45-60 | household SDF, bank value, incentive constraint, spreads, QE, direct holdings, DSGE closure |
| SW/Pfeifer macro backbone | 35-45 | primitives, habit Euler, investment/q, utilization, price/wage Phillips curves, policy, observables |
| OccBin and efficient OBC/ZLB method | 30-40 | two-regime systems, spell logic, Boehl closed forms, applied filtering boundary |
| BGS level model and linearization | 45-60 | Appendix C rows C.1-C.96, BGS bank/QE/liquidity/ZLB delta, linearization details |
| Ambiguities and branch logic | 20-30 | C.75/L64, C.77/L68, C.59/EQ8, C.62, C.79, liquidity measurement, post-C.96 witness boundary |
| Scientific implementation cross-checks | 10-15 | pydsge-Dynare same-surface result; author-output counterfactual result; what each does and does not imply |
| Verdict and appendices | 10-20 | final claim classes, remaining blockers, equation index, notation appendix |

## First D142 Execution Block

1. Create a D142 monograph directory seeded from the current 85-page TeX.
2. Retitle and preface it as the human derivation monograph draft, not a
   snapshot or evidence packet.
3. Add at least one reader-facing mathematical expansion section, prioritizing
   BGS row-by-row derivation and scientific cross-check narrative.
4. Compile the PDF and extract text.
5. Search rendered text for governance/artifact leakage.
6. Write a short sidecar close note that states page count, what changed, and
   remaining path to the 150-250 page mature target.

First-block close labels:

```text
D142_CORRECT_MONOGRAPH_GENRE_SEED_COMPILED
D142_MONOGRAPH_BLOCKED_WITH_EXACT_REASON
```

## Five-Hour Continuation Block

Start time: 2026-06-28 21:23 HKT

Continuation objective: keep growing the same reader-facing TeX/PDF body
toward the mature 150-250 page target. The first bottleneck is not another
evidence packet; it is the missing self-contained source-led derivation of BGS
Appendix C.1-C.2 and the fuller bridge from C.1-C.21 into C.52-C.68.

Skeptical continuation audit:

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: edit the D142 monograph TeX directly, using the BGS source extract and existing source-led derivation sidecars. |
| proxy page count | PASS WITH GUARD: page count is a sanity check; added pages must be equations, derivations, source-order explanations, ambiguity notes, or reader-facing scientific reasoning. |
| source drift | PASS: C.1-C.21 source order controls the expansion before additional local algebra is inserted. |
| governance leakage | PASS: process labels and file paths stay in this plan/sidecars, not in the PDF body. |
| unsupported claim | PASS: no new executable or final-paper-error claim is made by this writing expansion. |

Evidence contract for this block:

| field | contract |
| --- | --- |
| question | Can the D142 monograph become more self-contained by reconstructing the BGS level household/firm source rows before the existing bank and policy bridge? |
| baseline | 90-page D142 PDF before this continuation block. |
| primary criterion | Rebuilt PDF with material new reader-facing derivation pages, especially C.1-C.21 and the C.52-C.68 bridge, without governance/artifact leakage in rendered text. |
| veto diagnostics | TeX does not compile; new body shows plan IDs/file paths/governance language; expansion replaces source-led order with generic unsourced textbook prose; new scientific claims exceed existing evidence. |
| explanatory diagnostics | page count, rendered-text leakage scan, common-sense read, remaining gap map. |
| result artifact | Updated D142 TeX/PDF plus sidecar close/readability record. |

## Nonclaims

This plan does not certify a final 200-page monograph until the mature page
scale and self-containedness standard are met. It does not authorize source
YAML/data/model edits, new MCMC, unbounded runtime, or a published-paper-error
accusation.

## Continuation Threshold-Crossing Expansion

After the first continuation rebuild, the monograph reached 147 pages with
clean TeX diagnostics except the harmless duplicate page destination warning.
Because the mature target remains 150-250 pages and the immediate body is just
below the lower sanity threshold, the next execution step is one more
reader-facing expansion in the same TeX body.

Skeptical audit:

| risk | audit response |
| --- | --- |
| proxy page count | PASS WITH GUARD: the expansion is not for page count alone; it must add source-led lower-bound/QE derivation detail that a reader needs. |
| wrong content layer | PASS: add mathematical explanation in the PDF body, not artifact inventory or process history. |
| unsupported runtime claim | PASS: do not claim new code evidence; derive only from the already inspected BGS rows, OccBin/Boehl logic, and code/YAML witness as a consistency witness. |
| stale baseline | PASS: continue editing the current D142 monograph TeX and rebuild the same PDF. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the monograph cross the 150-page sanity threshold by adding genuinely useful BGS lower-bound/QE derivation detail? |
| baseline | 147-page clean D142 PDF after the BGS lower-bound spell-validation expansion. |
| primary criterion | Rebuilt PDF with at least one material new reader-facing derivation subsection tying C.80, endogenous QE, observables, and private-sector pricing. |
| veto diagnostics | PDF fails to compile; rendered text contains governance/artifact leakage; new text makes unsupported final truth or code claims; new equations duplicate existing displays without explanatory payoff. |
| result artifact | Updated D142 TeX/PDF plus final close/gap record. |

## C.75-C.77 Coupled Financial-Block Expansion

After inspecting the current D142 body, the C.69-C.77 ladder already contains
source-led derivations for the bank FOCs, C.75 sign/timing branch, C.76 net
worth law, and C.77 entrant asset-base branch. The useful continuation is not
to repeat those derivations, but to add a coupled perturbation test that shows
how a C.75 choice and a C.77 choice move downstream shadow values, entrant net
worth, aggregate net worth, and the leverage surface.

Skeptical audit:

| risk | audit response |
| --- | --- |
| duplication | PASS WITH GUARD: do not restate C.75 or C.77 derivations; add only coupled downstream implications. |
| unsupported claim | PASS: the section will state branch consequences, not select a final corrected BGS model. |
| wrong artifact genre | PASS: add reader-facing equations in the monograph body, not process notes. |
| hidden executable leap | PASS: no runtime or code readiness claim follows from this writing pass. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the monograph make the C.75 and C.77 ambiguity nodes more useful for later model debugging by writing their coupled equation consequences? |
| baseline | 150-page clean D142 PDF with detailed but mostly row-local C.75 and C.77 derivations. |
| primary criterion | A rebuilt PDF with a new reader-facing subsection that gives perturbation equations for C.75 and C.77 branch consequences. |
| veto diagnostics | Section duplicates existing rows without downstream implication; section claims final branch truth; PDF fails to compile; rendered text leaks process/governance language. |
| result artifact | Updated D142 TeX/PDF and refreshed checkpoint note. |

## C.79-Liquidity Joint Boundary Expansion

The current monograph has row-local C.79 and liquidity explanations, but the
next useful reader-facing addition is a compact joint diagnostic: how a
long-bond return convention affects C.73, GZSpread, and fiscal accounting, and
how a liquidity-unit convention affects C.71, C.76, C.96, and the liquidity
shadow value.

Skeptical audit:

| risk | audit response |
| --- | --- |
| duplicate row-local content | PASS WITH GUARD: add only propagation/diagnostic equations, not another restatement of the C.79 or liquidity rows. |
| false finality | PASS: present as boundary checks and branch consequences, not final truth claims. |
| mathematical overreach | PASS: isolate local perturbation effects and state what remains coupled to the rest of the model. |
| artifact leakage | PASS: edits go into reader-facing math prose only. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the monograph make the C.79 and liquidity boundaries operational for future debugging by writing their downstream equation checks? |
| baseline | 152-page clean D142 PDF after the C.75/C.77 coupled perturbation test. |
| primary criterion | Rebuilt PDF with source-led propagation diagnostics for C.79 and liquidity unit conventions. |
| veto diagnostics | PDF fails; leakage scan catches process prose; section claims the active liquidity model is solved; section treats C.79 coefficient naming as settled without source reconciliation. |
| result artifact | Updated D142 TeX/PDF and refreshed close/gap record. |

## Human Scientific Verdict Expansion

The current verdict chapter states the same-surface bridge, author-output
counterfactual check, active-liquidity boundary, and four conclusions. The
next reader-facing improvement is to insert a claim-class ladder that explains
which scientific claims are established, which are plausible but not final,
which are blocked, and what evidence would upgrade each class.

Skeptical audit:

| risk | audit response |
| --- | --- |
| artifact summary drift | PASS WITH GUARD: write claim logic and equations, not artifact inventory. |
| overclaiming | PASS: explicitly separate same-surface evidence, author-output reproduction, independent replication, final BGS truth, and published-paper-error accusation. |
| duplicating conclusion | PASS: add upgrade criteria and claim classes, not another general summary. |
| unsupported code claim | PASS: do not assert final code or final paper verdict. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the verdict chapter become more useful to a senior PI by separating established, plausible, blocked, and forbidden claims? |
| baseline | 154-page clean D142 PDF with technical derivation expansions but a compact verdict. |
| primary criterion | Rebuilt PDF with a reader-facing claim-class ladder and upgrade criteria. |
| veto diagnostics | New prose sounds like governance/reporting; new prose accuses the paper; new prose claims final BGS model/code; PDF or leakage scan fails. |
| result artifact | Updated D142 TeX/PDF and refreshed checkpoint note. |

## Deep First-Year PhD Learner Expansion

PI correction after the 163-page rebuild: the monograph must add substantially
more reader-facing explanation. The intended reader is not merely a senior PI
who can infer missing DSGE steps. The intended reader is a first-year PhD
student who has not read BGS, is not yet fluent in DSGE notation, and should
still be able to follow the report without keeping the predecessor papers open.

This block is progress-bearing only if it edits the monograph body itself. A
review note, gap list, page count, or close record is not enough.

Required expansion targets:

- add a short DSGE grammar for readers before the foundation chapters;
- add roadmap scaffolding to the GK, SW, OccBin, efficient OBC, and applied
  BGS-near chapters so the document reads as a coherent framework rather than
  assembled notes;
- expand BGS Appendix C decompression by explaining how to read level equations,
  log-linear rows, state/control timing, and delta rows before manipulating
  them;
- decompress the BGS nonfinancial linear block C.52--C.68 and the financial
  block C.69--C.77 with more plain-language bridge equations;
- use an original-paper-first exposition pattern for every BGS issue: first
  state where the issue appears in the original paper, restate the paper's
  equation or claim in reader-facing notation, then explain whether the row is
  correct, compressed, ambiguous, or incorrect, and only then give the
  derivation and candidate consequence;
- clarify the Chapter 6 candidate construction story so branch choices are
  model-building decisions, not cryptic labels;
- add enough Chapter 7 background that pydsge--Dynare comparison, posterior
  kernels, author-output replay, and counterfactual claims are understandable
  to a reader who has not debugged the code.

Skeptical audit:

| risk | audit response |
| --- | --- |
| detached textbook padding | PASS WITH GUARD: every new paragraph must connect directly to GK, SW, OccBin, Boehl, BGS Appendix C, or the scientific cross-checks. |
| random-note accumulation | PASS WITH GUARD: add roadmaps and mechanism explanations at chapter starts and before dense equation ladders. |
| cryptic row-label exposition | FAILS CURRENT STATE: row labels such as C.52--C.68 are used before the reader sees what the original paper actually states. Repair by replacing label-first prose with original-paper-first statements. |
| source drift | PASS: BGS Appendix C and predecessor-source order remain the organizing spine; local teaching expands hidden steps after the source row is restated rather than replacing the source sequence. |
| page-count proxy | PASS WITH GUARD: page growth is expected, but accepted only when it teaches mechanisms, notation, candidate choices, or evidence standards. |
| unsupported finality | PASS: no final BGS truth, final code claim, published-paper-error accusation, or posterior economic claim follows from this writing pass. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the D142 monograph become materially more self-contained for a first-year PhD reader unfamiliar with DSGE and BGS? |
| baseline | 163-page clean D142 PDF after the introduction, Chapter 6 reframing, and Chapter 7 context additions. |
| primary criterion | Rebuilt PDF with substantial new reader-facing pages that explain DSGE grammar, chapter roadmaps, BGS level-to-linearized mechanics, C.52--C.77 decompression, candidate construction, and computation context, with BGS issues stated in original-paper-first form. |
| veto diagnostics | New pages are governance/process prose; pages are generic DSGE filler unrelated to BGS; BGS issue explanations remain label-first and cryptic; Chapter 6 remains label-first and cryptic; Chapter 7 still assumes code-debugging background; PDF fails; rendered text leaks internal process language. |
| explanatory diagnostics | page count, TeX warning scan, rendered-text leakage scan, and common-sense read against the first-year PhD target. |
| result artifact | Updated D142 TeX/PDF plus refreshed continuation close record. |

## Human-Facing BGS Issue Rewrite Goal

PI correction on 2026-06-29: the monograph still contains Codex-facing
shorthand such as "C.72, C.73, and the leverage surface move with the C.75
choice." That phrasing is not acceptable for a human-readable derivation
monograph. It assumes the reader already knows the paper's equation numbering,
the economic objects behind those equations, and the dependency graph. The
document must be rewritten as a human-authored report, not as an agent work
log or debugger's branch board.

Required writing rule:

```text
For every BGS issue, first restate the original paper's equation or claim in
ordinary prose and, when useful, in displayed notation. Then name the economic
object. Then explain the problem, ambiguity, or compression. Only after that
may the text cite row numbers, branch names, candidate labels, or propagation
tests.
```

Forbidden as standalone reader-facing explanation:

- row-number shorthand such as "C.72 moves with C.75";
- branch labels such as "L64-A/L68-A" before the economic issue is described;
- dependency language such as "leverage surface moves" without saying which
  bank balance-sheet object changes and why;
- tables whose main columns are only "branch question" and "downstream
  consequence";
- claims that a row is "wrong" before the paper's own statement has been
  restated fairly.

Repair priority:

1. Candidate-tree and ambiguity sections.
2. Branch coherence and branch consequence sections.
3. C.75, C.77, C.79, liquidity, and active-liquidity issue sections.
4. Final verdict and equation guide tables.

Skeptical audit:

| risk | audit response |
| --- | --- |
| cosmetic replacement only | FAILS IF ONLY WORDS CHANGE: the repair must change explanatory order, not just rename row labels. |
| loss of precision | PASS WITH GUARD: keep equation labels and branch names as source addresses after the economic explanation. |
| overclaiming paper error | PASS WITH GUARD: use "compressed", "ambiguous", or "problematic" according to evidence; do not accuse the paper before showing derivation. |
| reader still needs paper open | FAILS IF SOURCE ROW NOT RESTATED: the reader should not need BGS open to know what equation is being discussed. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the BGS issue and candidate sections be rewritten so a human reader understands the paper's equation and the economic issue before seeing row-label shorthand? |
| baseline | 179-page D142 PDF with original-paper-first C.52--C.77 guides but remaining label shorthand in candidate-tree and branch sections. |
| primary criterion | Rebuilt PDF in which the most visible candidate-tree and branch-consequence language is human-facing: original paper statement, economic object, issue, derivation/consequence. |
| veto diagnostics | The phrase "C.72, C.73, and the leverage surface move with the C.75 choice" or equivalent row-label shorthand remains in prominent issue prose; tables remain branch-board-first; PDF fails; process-language leaks into rendered text. |
| result artifact | Updated D142 TeX/PDF and close record. |

## Three Executable-Evidence Chapters Expansion

PI request on 2026-06-29: after the derivation chapters, the monograph needs
three more human-facing chapters that explain the executable evidence layer.
These chapters must be written for a fresh student, not for the agents that ran
the debugging. They must not be an artifact dump.

Required chapters:

1. **Pydsge bugs, issues, and mathematical causes.** Explain the package-local
   pydsge issues found during the BGS reconstruction, including historical
   Python/pydsge compatibility, transformed-parameter and prior accounting,
   DIME/sampler-boundary behavior, active-liquidity/`lamb_cbl` difficulties,
   and how each issue connects back to a specific mathematical object in the
   derivation.
2. **Dynare/YAML/MOD implementation guide.** Explain the author YAML witness,
   package-local YAML copies, generated or hand-authored Dynare `.mod` bridge
   files, data/mode files, observable mapping, parameter/prior mapping, and how
   a fresh student can repeat the Dynare-side work without treating any source
   YAML or original data file as edited.
3. **Numerical evidence, comparison, and replication verdict.** Explain the
   pydsge-Dynare same-surface comparison, MCMC/mechanics diagnostics,
   parameter/mode evidence, synthetic or bounded mechanics checks where
   applicable, author-output replay, and replication/non-replication claim
   classes. Separate carefully: same-surface likelihood bridge, posterior
   convergence, author-output counterfactual replay, and independent
   reproduction of the paper.

Skeptical audit:

| risk | audit response |
| --- | --- |
| artifact inventory substituted for explanation | FAILS IF ONLY PATH TABLES: code paths may appear, but each must be tied to the mathematical object, reproduction role, and claim class. |
| same-surface bridge overclaimed as full paper replication | HARD GUARD: D139A supports restricted pydsge-Dynare consistency only; it does not certify unique BGS truth or author counterfactual generation. |
| author-output replay overclaimed as independent replication | HARD GUARD: D140 replicates public author-output headline counterfactuals with limits; it does not prove an independent model/data/posterior reconstruction. |
| Dynare mechanics overclaimed as posterior convergence | HARD GUARD: D63 and related short-MH runs certify bounded mechanics only unless a later long-chain diagnostic is explicitly cited. |
| pydsge compatibility shims described as upstream code modification | HARD GUARD: repairs are package-local/runtime compatibility evidence, not upstream pydsge source edits. |
| active `lamb_cbl` hidden | HARD GUARD: active-liquidity design/covariance/support boundary must be stated as unresolved unless a cited later gate certifies it. |
| student cannot repeat workflow | FAILS IF NO REPRODUCTION WALKTHROUGH: Dynare chapter must explain inputs, outputs, order of operations, and why source copies are package-local. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can the D142 monograph add a student-readable executable-evidence layer explaining pydsge bugs, Dynare/YAML/MOD implementation, numerical comparisons, MCMC/mechanics diagnostics, and replication/non-replication claim classes? |
| baseline | 182-page D142 human-readable derivation monograph with compact cross-check/verdict chapter but no dedicated executable-evidence chapters. |
| primary evidence | D63 runnable Dynare mechanics report; D139A pydsge-Dynare same-surface bridge; D140 author-output counterfactual replay; D141 final code/reproducibility index and review-committee dossier; D80-D90 active-liquidity/posterior geometry blocker records; package-local pydsge/Dynare tracking note. |
| primary criterion | Rebuilt PDF with three new chapters that a fresh student can read to understand the bugs, implementation, reproduction steps, numerical evidence, and exact claim boundaries without opening internal work logs first. |
| veto diagnostics | New chapters are governance prose; paths replace explanation; final BGS truth is claimed; published-paper error is claimed; pydsge-Dynare same-surface bridge is described as full paper replication; author-output replay is described as independent Dynare replication; PDF build or rendered-text checks fail. |
| explanatory diagnostics | page count, build/log scan, rendered-text scan for process-language leakage, and spot-check of chapter headings and verdict language. |
| result artifact | Updated D142 TeX/PDF and refreshed continuation close record. |

## Committee-Readiness Boundary Repair

PI correction on 2026-06-29: a long, coherent derivation monograph is still
not a committee submission if the empirical and computational evidence is not
publication-grade. The D142 PDF may be useful as a human-readable
reconstruction draft, but it must not be described as ready for review
committee submission unless the publication-grade code/result gates pass.

Skeptical audit:

| risk | audit response |
| --- | --- |
| monograph length mistaken for committee readiness | HARD GUARD: page count and prose quality are not evidence of empirical replication. |
| same-surface agreement mistaken for publication-grade result | HARD GUARD: D139A is a local likelihood bridge, not posterior convergence or full paper replication. |
| author-output replay mistaken for independent reproduction | HARD GUARD: D140 reproduces public stored outputs, not an independently regenerated posterior/counterfactual pipeline. |
| honest nonclaims mistaken for readiness | HARD GUARD: a report can be honest and still far from committee-ready. |
| missing next work definition | REPAIR: add an explicit publication-grade evidence gap section to the PDF and close record. |

Committee-submission gate:

| required evidence | current D142 status |
| --- | --- |
| selected final candidate model, including active-liquidity decision or defensible exclusion | not yet publication-grade |
| tracked pydsge and Dynare code that implement the same selected surface | partial, restricted-surface evidence only |
| pydsge--Dynare agreement beyond one local raw/mode point | not yet shown |
| publication-grade posterior diagnostics and economic posterior moments | not yet shown |
| synthetic-data or equivalent known-truth correctness test | not yet shown |
| independent regeneration of the paper's counterfactual from model/data/posterior objects | not yet shown |
| reader-facing derivation and code explanation linked to the above evidence | being drafted, not complete |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can D142 state clearly that it is not committee-ready without publication-grade empirical results, while preserving the useful derivation and code-evidence draft? |
| baseline | D142 PDF after three executable-evidence chapters. |
| primary criterion | Rebuilt PDF contains a plain reader-facing committee-readiness boundary and a concrete list of missing publication-grade results. |
| veto diagnostics | The PDF implies committee readiness; it treats bounded mechanics, D139A, or D140 as full replication; it hides the active-liquidity/full54/posterior/counterfactual gaps. |
| result artifact | Updated D142 TeX/PDF and close record with explicit `NOT_COMMITTEE_READY_PUBLICATION_GRADE_RESULTS_MISSING` status. |

## Executable-Evidence Readability Repair

PI correction on 2026-06-29: reader-facing prose still leaked internal run
language such as "package-local copies for B16, D75/D76, D139A, and D140" and
used dense tables where a fresh student needs ordinary explanatory
paragraphs. The implementation chapters must not read like an evidence
inventory.

Skeptical audit:

| risk | audit response |
| --- | --- |
| internal run labels substitute for meaning | FAILS CURRENT PDF: references such as B16, D75/D76, D139A, and D140 appear before the reader knows the scientific object. |
| dense tables hide the argument | FAILS CURRENT PDF: several tables compress "what it is / why it matters / what it does not prove" too aggressively. |
| precision lost by removing IDs | PASS WITH GUARD: keep precise numerical values and claim boundaries, but translate run IDs into plain names in the body. |
| sidecar reproducibility harmed | PASS: detailed paths and run IDs can remain in sidecars/close records; the monograph body should be readable first. |

Evidence contract:

| field | contract |
| --- | --- |
| question | Can Chapters 9-11 explain the pydsge, Dynare, and numerical evidence in human-readable paragraphs rather than internal-ID tables? |
| baseline | 197-page D142 PDF with the committee-readiness boundary but still too much run-label and table compression in implementation chapters. |
| primary criterion | Rebuilt PDF removes or translates internal IDs in the new chapters, replaces the densest tables with enumerated explanatory paragraphs, and keeps the claim boundaries unchanged. |
| veto diagnostics | Phrases like "package-local copies for B16, D75/D76, D139A, and D140" remain in rendered body; run labels appear as unexplained evidence authorities; same-surface or author-output evidence is overclaimed. |
| result artifact | Updated D142 TeX/PDF and close record. |
