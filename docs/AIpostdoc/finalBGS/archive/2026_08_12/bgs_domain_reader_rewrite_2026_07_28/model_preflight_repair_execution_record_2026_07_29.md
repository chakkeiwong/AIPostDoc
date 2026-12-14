# BGS Domain-Reader Model-Preflight Repair Execution Record

Date: 2026-07-29

Status: `model_preflight_complete_human_panel_pending`

## Bound program and baseline

- Program: `docs/plans/bgs_domain_reader_model_preflight_repair_program_2026_07_29.md`
- Starting TeX SHA-256: `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef`
- Starting PDF SHA-256: `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375`
- Starting PDF extent: 415 pages
- Frozen comparison directory:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_baseline_2026_07_28/`

The baseline was not edited. The current candidate remained the complete report;
no synopsis or replacement front route was created.

## Reader-facing repairs

### Cost, pricing, and inflation

The conceptual opening now:

- derives the cost-minimizing capital/labor ratio before unit marginal cost;
- separates inherited productive capital from current investment;
- introduces the firm's variety demand and full reset-price profit problem;
- differentiates demand and displays the reset-price first-order condition;
- explains the price-index aggregation and a 100-firm numerical example;
- derives the reset-price recursion and eliminates it into the Phillips curve;
- defines inflation and marginal cost as zero-centered log objects;
- gives sticky- and flexible-price limiting interpretations;
- sends the reader to the bank mechanism before returning to the lower-bound
  real-rate question.

### Statistical bridge

The conceptual opening now separates:

- scalar hidden state from the full vector state;
- measurement equation from state transition;
- predicted state, predicted measurement, variance, gain, and update;
- one Gaussian prediction-error density from the sequential likelihood product;
- likelihood, prior, posterior, MCMC, and identification;
- dummy integration notation from the evaluated parameter;
- an identification ridge through a numerical `ab=1` example.

### GK opening

Chapter 5 now leads with one household, one bank, one long claim, and one
balance-sheet-conserving central-bank purchase before its notation tables. It
also states the neutral within-bank reserve-swap limit: reserves do not free
capacity by accounting alone when they consume the same constrained capacity.
The household objective and budget now define their symbols locally, and the
chapter reader contract points to the correct chapter.

### BGS branches

Every main branch now ends with an explicit discriminating test.  Chapter 12
also defines each branch's symbols locally, including its deviation convention,
asset bases, adjustment-cost curvature, liquidity returns, and capital-payoff
weights.  The liquidity shadow value is derived from its fixed point before the
closed form is used.  The long-bond and liquidity boundaries have numerical
sign/unit examples, and the capital clock has a one-period timing intervention.
These changes do not add candidates or alter the scientific verdict.

### Technical supplement

The retained numerical history now has scientific entry points for:

- which model is being compared;
- whether the posterior distinguishes mechanisms;
- whether official lower-bound paths satisfy their inequalities;
- which published tables and figures are reproduced.

Each entry states the earlier conclusion it supports, what to inspect, and the
stronger inference the block cannot support. The supplement remains after the
single Part VI conclusion and adds no new report-level verdict.

Internal candidate labels are now defined through their economic differences
before they appear as provenance coordinates.  The active posterior passage
leads with the model and identification question rather than the D-number
chronology.  The published-object landing now gives separate prose conclusions
for Tables 1--2, Appendix Table D.1, Figures 1--3, and Figures 4--5, including
the positive reproduction result and the stronger inference that it cannot
support.

## Model-review loop

### Fresh Codex round 1

Verdict: `MODEL_PREFLIGHT_REVISE`.

Material findings included the omitted reset-price derivation, undefined
Phillips-curve normalizations, blurred capital timing, incomplete likelihood
construction, scalar/vector notation collision, malformed rendered exponent,
and a transition pointing to the wrong next section. All were repaired in the
active TeX.

### Fresh Codex round 2

Verdict: `MODEL_PREFLIGHT_REVISE`.

Material findings included the non-conserving simplified GK reserve swap, the
still-undisplayed Calvo objective, undefined GK household symbols, two undefined
statistical symbols, the wrong GK chapter reference, and minor rendered
hyphenation/orphan-heading defects. All were repaired in the active TeX.

### Claude round

The health and packet-read probes passed. The bounded substantive call returned
no text. This is recorded as `claude_review_no_output`, not agreement. The
packet is retained at
`docs/reviews/bgs_domain_reader_preflight_r3_claude_packet_2026_07_29.md`.

### Fresh Codex r6 round

Verdict: `MODEL_PREFLIGHT_REVISE`.

The cost-to-inflation, statistical, and GK units passed.  Chapter 12 still
depended on notation defined elsewhere, and the Technical Record still made
internal candidate labels and calculation IDs carry too much of the
explanation.  The active TeX was repaired with local symbol definitions, the
liquidity fixed-point derivation, an economic candidate legend, and
question-first technical prose.

### Fresh Codex r7 round

Verdict: `MODEL_PREFLIGHT_REVISE`.

The reader found three exact remaining interruptions: the liquidity receiver
equation used the safe and liquidity returns before defining them; one literal
software identifier rendered with escape characters; and the published-object
heading did not yet deliver the promised object-by-object conclusion.  All
three were repaired in the active TeX.  This round is evidence that the loop
continued after a mostly successful draft instead of declaring completion from
build success.

### Fresh Codex r8 round

Verdict: `MODEL_PREFLIGHT_PASS` for the bounded final units.

The reader answered all nine teaching questions for physical PDF pages
169--175 and 347--354 without finding a material comprehension,
mathematical-exposition, terminology, grammar, or rendering failure.  It
confirmed that the Chapter 12 receiver symbols are defined before use, the
candidate family follows from the branch analysis, the software identifier is
literal and legible, and every promised published object receives an immediate
positive result and limitation.  The review is retained at
`docs/reviews/bgs_domain_reader_final_preflight_r8_2026_07_30.md` and binds to
PDF SHA-256
`a42bc92f7ce3424b62a790b8cf2cab3fe1e75ca7f42b6e11d7d4739e0cc165d0`.

## Final build and body delta

- Clean build command:

```bash
cd docs/AIpostdoc/finalBGS
latexmk -g -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=/tmp/bgs_model_preflight_r8 \
  bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex
```

- r8 PDF: `/tmp/bgs_model_preflight_r8/bgs_domain_reader_rewrite.pdf`
- Canonical PDF:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite.pdf`
- r8 PDF SHA-256:
  `a42bc92f7ce3424b62a790b8cf2cab3fe1e75ca7f42b6e11d7d4739e0cc165d0`
- Canonical PDF SHA-256:
  `a42bc92f7ce3424b62a790b8cf2cab3fe1e75ca7f42b6e11d7d4739e0cc165d0`
- r8 PDF extent: 423 pages
- Main TeX SHA-256:
  `b239ba41b055f91fba2182d1862dfe71f6e5a02955b48e5eeea537c6bc65d05c`
- Chapter 12 route SHA-256:
  `19a4f9418c5972ff079170e0efffcf8ec31b00926d68fba546423e1042ba9960`
- Conceptual front matter SHA-256:
  `33ac0175126f31c6691ef035e7081368d653eca8b8d62e27e71b3c45b9955d6a`
- Build log: one settled final `Output written` record, with no fatal, overfull,
  duplicate-label, undefined-reference, or undefined-citation diagnostic.
- Active source delta against the bound baseline: 701 inserted lines and 186
  removed lines across the three intended TeX files, a net expansion of 515
  lines.

The eight-page growth is descriptive only.  The preservation checks show that
the complete include graph, all 25 rendered chapters, Chapter 19 error
synthesis, detailed derivation and computational layers, and published-figure
pages remain present.  Removed lines are local explanatory rewrites and
corrections; no model block, derivation layer, numerical evidence family,
figure family, or appendix route was deleted.

## Verification

- `33 passed` across the whole-document audit, hierarchy, transitions,
  scholarly-surface, and regression-schedule tests.
- Both AI Junior PI and scholarly-readability mission-control validators
  accepted structural consistency.
- `git diff --check` passed.
- The final changed Chapter 12 and Technical Record pages were rendered at
  normal resolution and inspected individually.  No clipping, broken display,
  bad page break, or malformed identifier remained.
- The frozen 415-page baseline hashes were preserved.  The canonical candidate
  remains the long report rather than a synopsis or replacement introduction.

## Four ledgers

| Ledger | Current result |
| --- | --- |
| Reader comprehension | Fresh Codex rounds found material interruptions through r7 and triggered same-artifact repair. The r8 bounded read passes the nine teaching questions for the final repaired units. Human panel acceptance remains pending. |
| Mathematical integrity | New algebra exposes cost minimization, reset-price optimization, Phillips-curve elimination, filter gain, prediction density, likelihood product, branch tests, and the liquidity fixed point. It does not independently rederive every equation in the report. |
| Source fidelity | Existing GK/SW/BGS source order, candidate family, ambiguities, and scientific verdict were preserved. Simplified teaching steps are identified as such and do not overwrite richer source derivations. |
| Typography and rendering | r8 compiles to 423 pages with no fatal or overfull diagnostic. All final changed Chapter 12 and Technical Record pages were inspected individually at normal resolution; prior changed-unit inspections remain recorded. |

## Acceptance boundary

The strongest permissible model-loop state is
`model_preflight_complete_human_panel_pending`. Neither fresh Codex agreement,
Claude agreement, compilation, page inspection, nor this record can establish
that actual chemists and physicists understood or enjoyed the report. Only the
finished draft should be sent to the committee, and its judgment remains the
acceptance decision.
