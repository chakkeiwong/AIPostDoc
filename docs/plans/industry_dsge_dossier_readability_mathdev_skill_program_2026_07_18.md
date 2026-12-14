# Industry-DSGE Dossier Readability And MathDev Skill Program

Date: 2026-07-18

Status: `COMPLETE_WITH_LIMITS_BOUNDED_L4_READER_INTERFACE_REPAIR_NO_BUILD`

## Objective

Create and validate a reusable Codex skill that improves the human interface of
mathematical scholarly documents, then use it to repair a bounded opening slice
of the industry-DSGE literature dossier. The program must improve motivation,
narrative navigation, equation exposition, typo detection, and rendered-page
readability without changing the L4 scientific decision, reopening literature
search, selecting a benchmark, or crossing the no-build gate.

The reusable skill will use MathDevMCP for equation localization and scoped
mathematical diagnostics. It will maintain an independent reader-comprehension
workflow because mathematical rigor and human readability are different
targets.

## Governing State And Baseline

- AI Junior PI mission control validated as `accepted` before planning.
- The industry-DSGE program is
  `L4_COMPLETE_WITH_LIMITS_PI_RESEARCH_QUESTION_DECISION_REQUIRED_NO_BUILD`.
- Canonical TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex`.
- Canonical PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.pdf`.
- Baseline PDF length: 106 pages.
- Baseline entry path: two dense abstract pages, approximately six contents
  pages, then the reader guide and first mechanism material.
- Baseline document scale: approximately 47,000 extracted words, 174 headings,
  and 142 displayed-equation rows. These counts diagnose cognitive load; they
  are not pass/fail criteria.
- MathDevMCP commit inspected: `97e0e73ec388eaea8ff8467aea58034c1707f19e`.
- MathDevMCP has unrelated live edits in its audit engine. This program must not
  modify those files. The new skill is isolated under
  `skills/repair-scholarly-readability/`.

## Reader And Purpose Freeze

Primary reader: an economically literate PI or junior macroeconomist who has
not read the 55-source corpus and wants to understand the research puzzle, the
mechanism disagreements, and the decision requested.

Primary reader task:

> Decide whether the integrated fiscal question is sufficiently motivated and
> well distinguished from its uncertainty alternative to select, revise,
> reject, or defer it.

The dossier remains a literature survey and decision packet, not a textbook,
paper submission, implementation specification, or project model.

## Readability Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Can the dossier's opening teach why industry responses are a nontrivial DSGE problem and guide the reader to the L4 choice without sacrificing source or mathematical fidelity? |
| Candidate mechanism | A layered entry path: motivating puzzle, concise conclusion, reading routes, then source-grounded equations whose roles and assumptions are explained. |
| Expected failure mode | The repair merely shortens prose, adds decorative boxes, or passes a tool audit while leaving the economic argument opaque. |
| Promotion criterion | The rendered opening lets the target reader answer the five cold-reader questions below from the dossier alone, and every material equation edit survives source/mathematical review. |
| Promotion veto | Scientific meaning changes; source-result and local-inference boundaries blur; a required assumption is deleted; an equation becomes wrong or unsupported; the L4 recommendation changes without a new evidence program. |
| Continuation veto | Overlapping external edits appear in the canonical TeX or new-skill tree; the canonical PDF cannot compile; the available source context cannot support a proposed mathematical repair; permissions prevent all defensible skill locations. |
| Repair trigger | Dense or unmotivated opening; undefined symbols; missing equation role or condition; unreferenced displays; typography or navigation failure; cold-reader question cannot be answered. |
| Explanatory only | Word count, page count, heading count, readability formulas, tool gap counts, box counts, and a clean LaTeX log. |
| Must not be concluded | L4 scientific correctness, research-question selection, novelty, benchmark readiness, model readiness, or general skill effectiveness beyond the bounded pilot. |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can a portable skill reliably orchestrate rendered-PDF inspection, deterministic surface checks, and focused MathDevMCP diagnostics before and after an actual TeX repair? |
| Scholarly question | Does the bounded repair improve comprehension of the existing L4 argument without changing its evidence or conclusion? |
| Exact baseline | The current canonical TeX/PDF and extracted/rendered opening pages, preserved before edits in `/tmp`; not a source registry, prior reset memo, or reconstructed summary. |
| Primary pass criterion | A validated skill exists; its scripts run on the canonical dossier; the canonical TeX itself receives a bounded reader-facing repair; the rebuilt PDF passes compile/reference checks and rendered-page inspection; the five reader questions are answerable. |
| Mathematical vetoes | Wrong matrix orientation, dimensions, convergence condition, timing, equation role, symbol definition, or source attribution; MathDev output promoted beyond what it validates. |
| Source-fidelity vetoes | New source claim without inspected support; source-reported result rewritten as project conclusion; unresolved issue silently resolved. |
| Reader-interface vetoes | Two-page abstract remains; navigation remains an undifferentiated contents wall; repair exists only in a memo; equations remain unexplained or disconnected from the puzzle. |
| Explanatory diagnostics | Page/word/heading/equation counts, long-sentence flags, unlabeled-equation flags, label/reference counts, and automated style warnings. |
| Result artifact | One consolidated result note under `docs/AIpostdoc/results/`, plus the revised canonical TeX/PDF and validated skill. |
| Nonclaims | Passing the pilot does not certify the rest of the 106-page dossier or replace human scholarly judgment. |

## Four-Ledger Review Model

1. `reader_comprehension`: motivation, narrative arc, prerequisites, pacing,
   transitions, equation explanations, and decision relevance.
2. `mathematical_integrity`: types, dimensions, domains, assumptions, equation
   roles, derivation steps, references, and scoped backend evidence.
3. `source_fidelity`: source/version anchors, reported result versus local
   inference, unresolved issues, and nonclaim boundaries.
4. `typography_and_rendering`: typos, labels/references, page breaks, density,
   navigation, clipping, tables, and rendered visual hierarchy.

No ledger can certify another. In particular, a MathDevMCP pass does not
certify prose quality, and a pleasant PDF does not certify mathematical or
source correctness.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| PI/junior-macro target reader | User complaint and L4 decision purpose | This reader must understand both economics and the requested choice | Too advanced for a general reader or too elementary for a specialist | Five reader questions and rendered readback | reviewed hypothesis |
| Repair opening 10--15 rendered pages | User requested repair before broader scope; skill pilot needs a bounded unit | Contains the abstract, navigation, common network language, and first quantitative model | Local improvement may not generalize to later chapters | Explicit pilot nonclaim and future section queue | reviewed default |
| Preserve full dossier | L4 corpus and provenance obligations | Audit depth remains useful even when front-door navigation is repaired | Document may remain long and dry after the opening | Separate entry-path and whole-document verdicts | reviewed default |
| Reduce TOC depth rather than delete sections | Rendered six-page contents baseline | Improves navigation without erasing evidence | Reader may lose subsection-level lookup | Hyperlinks and section-level TOC inspection | hypothesis |
| Use MathDevMCP only on prioritized equations | Pilot showed full-document output is repetitive and localization has uncertainty | Human review should focus tool effort on decision-relevant equations | Missed issue outside the selected labels | Deterministic full surface inventory plus explicit limited-scope report | reviewed default |
| SymPy as optional diagnostic backend | MathDevMCP doctor reported a matched local SymPy | Appropriate for bounded algebraic diagnostics, not prose or source claims | CAS result overclaimed as proof or economic validity | Tool-role labels and nonclaim checks | reviewed default |
| No new literature retrieval | L4 candidate trees are closed for the PI decision | This is an interface repair, not a scientific-scope expansion | A repair accidentally introduces an unsupported claim | Source-fidelity ledger and diff inspection | reviewed default |
| No figure required in the pilot | A useful diagram needs a carefully specified economic relation, not decoration | Entry hierarchy and prose can be repaired first | Text remains visually monotonous | Rendered inspection; record figure need if still material | convenience hypothesis |

## Skeptical Plan Audit

| Risk audited | Finding and correction |
| --- | --- |
| Wrong baseline | The baseline is the actual 106-page TeX/PDF and rendered pages, not the L4 completion memo or tool inventory. Preserve a byte-identical pre-edit copy in `/tmp`. |
| Proxy promoted to success | Page count, word count, sentence length, style scores, compile success, and MathDev gap count are explanatory only. Pass requires a repaired TeX/PDF and question-level comprehension. |
| Missing stop condition | The pilot stops after the entry path and first network/mechanism slice pass. It does not recursively rewrite the full dossier. |
| Unfair before/after comparison | Compare the same scientific claims and equations. Page count may change; no success claim may depend on deletion of hard material. |
| Hidden reader assumption | The target reader and task are frozen above. A general-public or specialist-referee rewrite is outside scope. |
| Stale mission context | Mission control and the live literature plan were reread and validated. L4 is complete with limits; the PI decision and no-build gate remain live. |
| Environment mismatch | MathDevMCP CLI, LaTeXML, Pandoc, SymPy, Sage, Lean, `latexmk`, `pdftotext`, `pdftoppm`, and `montage` availability are checked or will be checked before use. Missing proof-search integrations are irrelevant to this pilot. |
| Tool output would not answer the question | MathDevMCP can localize equation defects but cannot assess motivation. The skill therefore requires direct rendered inspection and a reader-confusion map before tool execution. |
| Overlapping worktree changes | Existing MathDev engine edits and DynareMCP lane changes are preserved. Only the new skill tree, this plan/result, and the canonical dossier TeX/PDF are in scope. |
| Scientific drift | The repair may reorder or restate existing evidence but may not add a source, change candidate ranking, select the question, or begin L5. |
| Administrative artifact substitution | The plan, audit reports, and result note are evidence only. The canonical TeX and rendered PDF must change materially. |

Verdict: `PASS_AFTER_SCOPE_CORRECTION`. The plan is executable because it uses
the real reader artifact, separates tool and human judgments, bounds the repair,
and preserves scientific and no-build vetoes.

## Deliverables

### A. Reusable Skill

Development path:
`/home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/`.

Installed path after validation:
`/home/chakwong/.codex/skills/repair-scholarly-readability/`.

Required structure:

```text
repair-scholarly-readability/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
│   ├── scholarly_surface_audit.py
│   └── render_review_pages.sh
├── references/
│   ├── reader_comprehension_contract.md
│   ├── equation_exposition_rubric.md
│   └── latex_typo_and_interface_checks.md
└── assets/
    └── section_repair_template.tex
```

The skill must prohibit compilation-as-readability, MathDev-as-prose-review,
generic intuition detached from equations, assumption deletion for brevity,
equation padding, source-claim drift, memo-only repair, and unbounded whole-
document rewriting.

### B. Bounded Canonical Dossier Repair

The pilot may edit only the reader entry path and the first mechanism slice:

- title/frontier/abstract interface;
- contents depth and reading routes;
- `How to read this dossier`;
- `The broad problem is not yet a research question`;
- `A common language for production networks`;
- the opening exposition of the BCRM section where needed for continuity.

Planned content delta:

1. Replace the two-page audit-style abstract with a concise puzzle--finding--
   decision abstract.
2. Add a one-page argument/reading map that tells different readers where to
   go and why.
3. Reduce contents hierarchy without removing source chapters.
4. Motivate the broad question with the concrete recipient--supplier--customer
   response puzzle that drives the L4 recommendation.
5. Explain why a production network alone cannot determine signs or magnitudes.
6. Repair the Leontief exposition by stating dimensions, orientation, the
   spectral-radius condition for the Neumann expansion, and path meaning.
7. Give important displayed equations an explicit economic role, assumptions,
   and transition to evidence or the next equation.
8. Improve BCRM entry motivation and define important symbols before or at
   first use without changing its reported results.

### C. Consolidated Result

Record:

- exact files changed;
- commands and environment;
- before/after surface metrics as descriptive evidence;
- focused MathDev findings and their disposition;
- compile/reference/typo checks;
- rendered pages inspected;
- five reader-question answers;
- four-ledger decision table;
- strongest alternative explanation and remaining risks;
- explicit no-build and no-scientific-selection nonclaims.

## Execution Sequence

1. Preserve the baseline TeX/PDF and opening extracts under `/tmp`.
2. Initialize the skill using the mandatory `skill-creator` initializer.
3. Implement the two deterministic scripts, three references, template, and
   concise `SKILL.md`; generate `agents/openai.yaml` from the skill contract.
4. Run `quick_validate.py`, Python syntax/help checks, shell syntax checks, and
   representative script execution on the dossier.
5. Run the skill workflow on the bounded slice: confusion map, surface audit,
   focused MathDev audit, and repair proposal classification.
6. Edit the canonical TeX itself within the declared scope.
7. Rebuild with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
8. Run label/reference/warning checks, rerun the surface audit, render the
   changed pages, and inspect them visually.
9. Answer the cold-reader questions and inspect the before/after TeX delta.
10. Write the consolidated result and install the validated skill into the
    Codex skill directory.

## Cold-Reader Questions

After reading only the repaired opening and first mechanism slice, the target
reader should be able to answer:

1. What concrete industry-response puzzle motivates this literature program?
2. Why is the existence of an input--output network insufficient to determine
   the sign and magnitude of industry responses?
3. What does each power of the input-share matrix mean, and under what
   condition is the displayed Leontief series valid?
4. What mechanism does BCRM add, and what does its monetary experiment fail to
   establish for the eventual fiscal question?
5. What decision is requested now, and what work remains prohibited until that
   decision?

Failure to answer any question triggers another bounded TeX repair. It does not
authorize broader literature search or model construction.

## Verification Commands

Representative commands, adjusted only for paths generated by the initializer:

```bash
python3 /home/chakwong/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability

python3 -m py_compile \
  /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/scripts/scholarly_surface_audit.py

bash -n \
  /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/scripts/render_review_pages.sh

PYTHONPATH=/home/chakwong/python/MathDevMCP/src \
python -m mathdevmcp.cli audit-math-document-rigor \
  <canonical-tex> \
  --focus-label eq:leontief \
  --focus-label eq:domar \
  --focus-label eq:bcrm-production \
  --focus-label eq:bcrm-material \
  --validation-backend sympy \
  --response-mode detailed \
  --output-md /tmp/industry_dsge_readability_mathdev.md \
  --output-json /tmp/industry_dsge_readability_mathdev.json

latexmk -pdf -interaction=nonstopmode -halt-on-error \
  industry_dsge_literature_dossier.tex
```

## Stop And Nonclaim Boundary

Stop and request direction only if an overlapping edit appears, a source-
fidelity or mathematical choice cannot be resolved locally, or permissions
prevent both development and installation. Ordinary script, compile, or style
defects enter the repair loop.

Completion means a validated reusable skill and a materially improved bounded
reader surface. It does not mean the entire dossier is reader-ready, the L4
recommendation is correct, the PI has selected it, L5 is open, or a model may be
built.
