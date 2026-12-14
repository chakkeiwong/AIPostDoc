# Late chapters and references: source-preservation review

Reviewer: `coverage_plan_review`. Date: 2026-10-22. This is the late author's
preservation audit, not independent mathematical acceptance of the author's
repairs. The independently authored continuous/rendered review is recorded in
`late_independent_regression_review.md` and its version-specific follow-ups.

No unexplained substantive loss was found in the **361 assigned changed spans**.
Every old/new span was read, including deleted text and replaced displays.
Incorrect formulas and unsupported interpretations were replaced by explicit
corrections; reported historical numbers remain attached to their actual
models and runs. The result is limited to these spans, not a claim that the
entire manuscript is error-free or understandable to every reader.

## Comparator, scope and preflight

The protected source is
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/`.
Its August PDF SHA256 is
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
The comparator candidate is the frozen `build_evidence/integrated_v5/source/`
tree. Its 548-page PDF SHA256 is
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`.

`late_preservation_spans.json` records exact old/new text, line ranges, all 16
old/new file hashes, per-span dispositions and evidence. All hashes were
verified. The complete assigned diff was reproduced with
`difflib.SequenceMatcher(autojunk=False)` after normalizing only the baseline
include prefix to the release prefix, matching the consolidated baseline
inventory. The JSON contains 317 substantive corrections or expansions,
17 insertions and 27 formatting/navigation changes; no span remains pending.
These counts describe coverage, not acceptance.

The assigned scope is the complete standalone files listed in the JSON, plus
baseline lines 7731 onward of the giant mathematical main, 1284 onward of
the part-IV archive, and 15475 onward of the forensic main. Earlier ranges
belong to other reviewers. The active/inactive distinction below prevents
unchanged duplicate chapters from being mistaken for the rendered argument.

The skeptical preflight rejected compilation, page count and retained labels
as substitutes for preservation. The question was whether any equation,
derivation, assumption, citation, qualification or finding disappeared without
a justified correction or retained location. An unexplained loss would block
its repair. Unchanged text is not claimed newly reviewed by this pass.

## Substantive dispositions

| Assigned spans | What remains, and what was corrected |
|---|---|
| LP001–047: error synthesis | Investment normalization, capital payoff, conditional discounting, entrant capitalization, liquidity units/value, rates, wages and observations remain. Missing factors, dates, innovations and assumptions are supplied. Local ridge and regime failures are separated from the author sampler and D140 replay. |
| LP048–087: lower-bound concordances | The scalar and NK derivations remain. Both inversion conditions, anticipated-path and complete-tail assumptions, shifted gross-rate floors, dated Calvo discount/demand, dispersion and reset-price closure are explicit. A coherent fully specified scalar example replaces the incompatible imposed continuation. |
| LP088–112: paper/appendix issues | The source discrepancies and their economic consequences remain with corrected capital payoff, primitive/divided investment shocks, conditional Euler relation, three entrant laws, real/nominal liquidity conversion and separate source/YAML value equations. |
| LP113–152: computational reader route | The affine state-space system, Gaussian likelihood, observation bridge and transformed density remain. The Hessian now includes chain and log-Jacobian terms. Historical source/helper distinctions, local exploration and D140/B16/D286 ownership are preserved through the conclusion. |
| LP153–169: scenes and statistical handoff | The bank, computation and results examples remain with declared notation, interior/corner conditions, weak-binding distinction, Gaussian assumptions and affine spell-dependent transitions. Numerical findings retain their generating models. |
| LP170–200: technical history and B16 | Historical scores, chain lengths, seeds, medians and screens remain. Whole-sample selection is not called heldout evaluation. The rough autocorrelation cutoff, common starts and retained transients limit the B16 screen; it no longer certifies convergence or a different model. Exact historical file locators are added. |
| LP201–225: generated-data history | Early shock-name fallback and shock-scale mismatches are disclosed before their invalid recovery interpretations. Numerical debugging records remain. Nominal 90% interval counts, dependent parameter rows and increasing best-found objectives are distinguished from repeated-data calibration and sampler exploration. The historical truth-dominance screen is retained as history, not a universal statistical criterion. |
| LP226–248: local OBC and posterior diagnostics | Regime failures retain B16/active-liquidity ownership, correct l/k and flag meanings, exit-to-slack timing and finite-domain limits. Low density relative to a candidate maximum is descriptive, not a posterior-validity test. A mode-centered initialization protocol is not a prerequisite for every MCMC method. |
| LP249–286: figures, appendices and repeated summaries | Stored tables and plots remain. Shortest empirical intervals are distinguished from quantile endpoints; IRF medians, pointwise bands, units, horizons and normalization are specified. The twelve decomposition reconstructions are selected high-probability states, not random posterior draws. D273 preserves saved values but correctly reports returned spell indices and failed-search caps rather than expected durations. |
| LP287–307: active giant-main computation slice | Dynare comparisons, B16 diagnostics, local ridge evidence and published-object results remain with matching assumptions and target-specific conclusions. Pointwise agreement does not imply likelihood identity, and a proposal covariance is not proof of a mode. |
| LP308–352: detailed candidate evidence | Computational checks remain without implication arrows. D139A retains its actual historical YAML choices. The headline formula now averages paired draws before taking the date extremum. Local regime failures are separated from D140; covariance factor versus symmetric square root, continuity versus kinks, and approximation versus exactness are corrected. |
| LP353–361: references and bibliography | All notation and concordance content remains with Reference A/B/C headings, running heads, equation prefixes and distinct hyperlink targets. Deposit-return and investment-shock definitions are corrected. The published BGS article, Calvo and Eichenbaum–Fisher entries and the OccBin appendix anchor are added. |

Two pure deletions, LP011 and LP100, remove forced page breaks only. Three
replaced displays deserve explicit accounting: LP287's translation implication,
LP309's evidence ladder and LP345's supposed inevitable-approximation argument
were prose claims presented as formulas, not independently valid derived
equations. Their useful scientific checks remain in the replacement text; the
unsupported implications are withdrawn.

LP093 replaces an investment-shock paragraph while retaining its numerical
example. Its downstream effects on capital services, rental payoff, Tobin's
q, bank valuation and QE response size/timing remain explicitly in frozen
`errors_and_gaps_linear_synthesis.tex:143–145`. LP127–130 retain the historical
liquidity recurrence and closed form at frozen reader-route lines 577–601.
The removed intermediate subtraction just collects the one shadow-value
unknown; the replacement additionally distinguishes the source current funding
benefit and states the convergence condition. These are not omitted mechanisms.

LP270 replaces the misleadingly labelled D273 graphic using the same saved
arrays, means, percentiles and histograms. The array SHA256 is
`9a43db388148b5b2233b4d041fa0719509e1d52012c7230d6f868d9acaa61fc5`.
All 231 updated-state and 8 transition flag-2 entries remain, including their
returned cap k=17. `d273_saved_replot_manifest.json` records the operation and
that no model or sampler was run.

## Active source and inactive duplicates

The frozen release entry defines `bgscontinuousflag` and
`bgschapterbodyrepairflag`, then inputs the forensic main. Its active
specialist record calls the part-IV archive with
`bgsrenderdetailedcandidateevidence`, then the detailed computational wrapper,
then `technical_evidence_continuous.tex`. The latter inputs
`technical_evidence_archive.tex` at line 24.

The computational wrapper sets `bgsrenderpartvdetails` and reaches the giant
mathematical main through `bgs_domain_reader_rewrite.tex`. The dispatch skips
through `BGSORIGINALPYDSGEEND` and stops at `BGSRENDERPARTVDETAILSEND`.
Thus the active detailed slice is baseline 8294–9062, candidate 8609–9368.
**All 21 assigned giant-main changes LP287–307 lie inside this active slice.**

The giant main's later companion block, baseline 9376–15435 and candidate
9682–15741, is inactive. Its later reference/bibliography duplicate beginning
baseline 15436/candidate 15742 is also not reached by the marker-selected
input. In particular, giant-source paragraphs near candidate 11534 and 11673
are inactive duplicates of the history rendered from the separate technical
archive. Editing or finding stale wording there does not establish a rendered
manuscript delta. The post-detail conclusion/continuous-route duplication after
candidate 9369 is likewise skipped; the forensic main supplies the active
reader route and conclusion.

The forensic main also contains an inactive companion-only history at candidate
9412–15470. The active history is its earlier archive input. Its subsequent
`bgsreferenceflag` block supplies the rendered references and bibliography,
including LP353–361. The JSON retains this include map explicitly.

## Citation and equation-label checks

All **133 distinct baseline labels**, the **one distinct citation key** and
**14 bibliography keys** in the assigned baseline ranges remain in their
corresponding frozen candidate files. No changed span removes any label,
citation or bibliography key. The JSON records per-file sets and empty
missing-key lists. Added keys and labels supplement the existing sources;
retaining their names does not by itself verify their equations.

## Remaining version boundary

The preservation pass found one residual scope ambiguity in active
`part_iv_candidate_and_evidence_archive.tex:1398`: “The official cumulative
masks have not passed exact OBC validation.” The same chapter later explicitly
identifies B16 and separates it from D140, but the early sentence should do so
too. This is LPF01 in the JSON, a clarity finding rather than lost content.
Root confirmed that the narrower B16 wording is repaired in the live source
for `integrated_v7`. Root owns the v5-to-v7 source and rendered verification;
this report remains bound to v5. The v5 attached `Chapter3` typography is also
a root-owned presentation repair, not a preservation loss.

Only the review JSON and this note were written during this pass. No manuscript
source, model, sampler, likelihood or calibration was edited or executed.
The author's preservation finding cannot replace independent mathematical
review, version-specific rendered verification, or human reader acceptance.
