# Independent focused follow-up: Chapters 18–19

Date: 2026-10-22. Reviewer: the same independent native collaboration reader who wrote `independent_review_v12.md`, separate from the authoring agent. This is the single focused follow-up authorized by the existing revision plan. The initial report remains unchanged, including its v12 hash and findings. No manuscript or economic model was edited or executed by this reviewer.

**Verdict: pass with limits for the six local comprehension questions, the checked mathematical/source corrections and the inspected rendering, bound to frozen integrated_v16.** B1 and P1–P4 are resolved. The added wage derivation is correct and v16 explicitly distinguishes printed C.57's h*gamma from the primitive-consistent h/gamma correction. No remaining blocker was found within this scope. The final PDF SHA256 is `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0`. Human acceptance and whole-book acceptance remain unclaimed; this verdict does not validate or execute a corrected economic model.

## Scope and skeptical preflight

The comparator for this follow-up is the actual frozen v12 reviewed initially; the developmental v11 baseline remains documented in the initial report and author plan. The question is whether the concrete review findings have been repaired without introducing a mathematical error, changing a historical execution claim, or making the amended equations and tables unreadable. The test is the manuscript and its source witnesses. Page count, successful compilation, exact text carry and raster equality are evidence of particular kinds only; none establishes comprehension or human acceptance.

The preflight passed with this bounded scope. B1 requires a dated-return correction, not a new empirical run. The new wage formula requires direct derivation/source checks. D38/D140 wording requires the existing setup/replay records, not rerunning those records. The follow-up remains within the one authorized review: version changes while the author resolves concrete findings are inspected as deltas, without reopening an unrelated scientific or stylistic review.

I inspected the v12-to-v14 frozen Chapter 18 and Boundary Four source diffs and extracted Chapter 19 strictly between the newline-delimited `\BGSORIGINALPYDSGESTART` and `\BGSORIGINALPYDSGEEND` markers. The active-block extraction reproduces the v12 hash in the initial report. The table formatting, identifier spelling, D38 paragraph and D140 wording are the only v14 changes within that block. The source-led archive and scientific reader route retain their initial-review hashes.

I read the actual individual v14 page renders at physical pages **313–315, 348–349 and 354–374**, in that order: 26 full pages, including all changed/reflowed pages in the chapter scope, the amended Boundary Four, and surrounding boundaries. These were not contact sheets. The v12-to-v14 page map was used for navigation, not as a substitute for inspecting the pages. Chapter 18 is now physical 348–362, Chapter 19 363–372, and Part VI begins at 373. Printed page numbers are physical page minus 15.

## Disposition of the initial findings

| Finding | Inspected repair and evidence | Follow-up decision |
| --- | --- | --- |
| B1: realized-return sign transferred to a forward spread | v14 physical p354 separates the payoff at t from `spr_t^{KB}=E_t r^k_{t+1}-E_t r^b_{t+1}`. It says the spread falls only when the expected next bond return rises, holding the expected capital return fixed. Raising today's bond price alone instead lowers next period's return when its future payoff is held fixed. Boundary Four on p314 now dates both shadow-value and spread receivers at t against the expected return at t+1, and limits the numerical price perturbation to today's realized payoff. | Resolved. The level-payoff derivative and dated receivers are mutually consistent. |
| P1: literal backslashes in code identifiers | p365 now prints `grgrlib.njitted.mvn_logpdf` and `exp_date` without a backslash. The frozen source supplies literal underscores to the detokenizing macro. | Resolved; both identifiers are legible. |
| P2: table spacing and observed/suspected heading | The Chapter 18 table on p348 and Chapter 19 table on p364 use ragged-right cells. Both are complete and legible, without clipping or misleading row joins. The latter heading is now “Problem or open check,” which fits the explicitly suspected derived-coefficient problem. | Resolved. |
| P3: incomplete D140 flag wording | p370 names both “no monetary shock after 2007Q4” and “no central-bank liquidity” as the intermediate paths with eight flags each in the 2,000-draw replay. D140 result lines 89–92 and the saved machine result support that wording. The B16 selector failures remain a separate calculation. | Resolved; no transfer of the 74-event findings to the D140 paths. |
| P4: missing D38 setup detail | p366 identifies the rejected `use_prior_transform=True` argument forwarded by `prep_estim` to `TEnKF`, then the fresh model/data load and retry without it. The D38 result records that failure and retry. The text expressly says successful setup does not prove preservation of the posterior. | Resolved. The compatibility result is not being presented as a density-equivalence result. |
| P5: source-specific wage exposition | pp357–358 give the household level MRS, the habit/trend conversion, the first-order wage expression, the no-habit limit and the wage-gap sign. The old suggestion about frequent diagram scaffolding remains optional; removing diagrams was never a condition for the bounded pass. | The derivation is correct. The additional source-attribution clarification requested during this follow-up is resolved in v16, as checked below. |

## The new wage derivation and its source boundary

With the stated household preferences, the level relation is

\[
W^h_t=-U_{L,t}/U_{C,t}=(C_t-hC_{t-1})L_t^{\sigma_l}.
\]

Let consumption grow at gross trend factor gamma and write the stationary consumption level as C times its proportional deviation. The stationary habit stock is

\[
X_t=C_t-\frac{h}{\gamma}C_{t-1},
\qquad \bar X=(1-h/\gamma)\bar C.
\]

Its first-order proportional change is

\[
\widehat X_t=
\frac{c_t-(h/\gamma)c_{t-1}}{1-h/\gamma}.
\]

Consequently the displayed wage formula and markup identity follow:

\[
w^h_t=\frac{c_t-(h/\gamma)c_{t-1}}{1-h/\gamma}+\sigma_l l_t,
\qquad \mu^w_t=w_t-w^h_t.
\]

The h=0 limit is `w^h=c+sigma_l*l`; a Phillips curve written with `w^h-w` uses the negative of the stated markup. The condition `h/gamma<1` makes the steady habit stock positive under positive steady consumption. The manuscript explains that lower-case variables are proportional deviations after trend removal; it does not use an undefined household wage as a shock or erase the wage-setting gap.

The formula agrees with the source-led archive at its C.57 ladder (v14 source lines 2813–2830) and with YAML `wh` rows 29–30, which apply it separately to their household types. However, the published appendix's **literal C.57 prints h*gamma**, not h/gamma. Its C.52 and household primitive support the latter after detrending. The frozen earlier reconstruction already states this discrepancy explicitly at lines 6363–6366 and calls the displayed formula the primitive-consistent correction.

The new v14 passage says “add source C.57” without repeating that distinction. That wording could make a reader believe the corrected expression is a literal transcription. I therefore requested a short local sentence distinguishing the printed row from the derived correction, while preserving the correct algebra. This is a source-attribution repair in the newly added block, not a request to reinterpret the economic model. The author also proposed using explicit Delta r and Delta q in the realized-return sign check; that is a clarity repair of the same checked derivative.

## Reader understanding and execution status

The six frozen questions retain concrete answers. Question 1 is stronger after B1: the reader can now distinguish the positive current continuation-price derivative from a claim about the next expected return. The C.75, entrant-law, zero-liquidity and transform/Hessian formulas are unchanged by the follow-up. The C.75 replacement still retains the steady multiplier and realized valuation news; the historical YAML's existing negative rate contribution and positive bond-return row still prevent an indiscriminate sign flip.

Question 6 now has the additional D38 failure/retry and exact two-path D140 flag wording. The chapter continues to distinguish four documented local shims and successful author-output replay from changing economic equations or estimating a new posterior. It also preserves the separation between a matched-point objective decomposition and equality of likelihood or posterior functions over a parameter region.

The actual page sequence leaves the reader with these bounded conclusions:

- On pp313–315, the bond payoff has a date, both receivers have their own date, and the following liquidity conversion concerns a zero steady stock in additive units.
- On pp348–349, the principal findings table separates derived corrections, a source/code discrepancy, and an unreconciled liquidity formula; the chapter explicitly says earlier numerical results retain their original equations.
- On pp354–362, the sign repair, liquidity alternatives, wage definition, observation maps, closure requirements and Appendix I–L reconstruction tasks remain distinguishable. The complete corrected stochastic model and common source/YAML liquidity implementation are not reported as executed.
- On pp363–370, local compatibility, posterior accounting, recomputation, density coordinates, covariance and lower-bound conditions each have an identifiable remedy or discriminating check. The exact flagged replacement paths and variant posterior claims remain unresolved.
- On pp371–374, the runtime figures remain planning evidence across different operations, and Part VI moves to declared computational questions. No speed ranking or scientific acceptance is inferred from those timing values.

The revised tables improve visual scanning in the inspected renders. The new equations and caveats are readable without clipping, number collisions or missing rows. Some page breaks separate a section heading/question from its following diagram, and chapter endings retain whitespace; these are not broken formulas, lost content or blockers for the six questions. This is a reviewer observation, not evidence that a human reader prefers the candidate.

The final v14 LaTeX log contains 16 underfull-box entries and no matching overfull or undefined-reference/citation entry. I checked the final `.log`, not the multi-pass console transcript. No build was rerun by this reviewer.

## Exact v14 inputs

Paths are relative to `docs/AIpostdoc/finalBGS/release_2026_10_21/`. All hashes below were computed during this follow-up.

| Input | SHA256 |
| --- | --- |
| `build_evidence/integrated_v14/bgs_release_candidate_2026_10_21.pdf` | `508142d6c2842a71a134a3ea48ce92ff447676c97294880fde16bc6aaf5876c1` |
| v14 Chapter 18 source | `384a4bb0650cd877cfd64d5afe05a175c480dd763e179733f47c34eb531af3aa` |
| v14 full reconstruction source | `30deab1316be31dc33f0e7e07c49bc0588afc0abc6976acebb24b37b31265e4a` |
| v14 active Chapter 19 block, strictly between newline marker lines | `62c785463371630c5eb4428cc6224b9da6af2db69cacac9ca48d710d1a9c264c` |
| v14 Boundary Four file | `4c8fb5307cc06c7400511795ba2955301220a3f763888be83d05e753d5fad3f3` |
| v14 source-led archive | `27444eb9fbea33c0989d1dbabb6400a47288b8f3ee626e8952de6d3981031f3c` |
| v14 scientific reader route | `dc20ac123608a7a9900c0fbc4b567bcb07845c968178a2a9309e4eaeb3d5e164` |
| v14 final LaTeX log | `de714a8a163780643e24fede57b0800ed62393b5f64a4f9bc3b1d2aec9007990` |

For `revisions/chapters_18_19_2026_10_22/rendered_v14/page_NNN.png` at the 26 physical pages listed above, the ordered UTF-8 manifest `page_number + space + sha256(file) + newline` has SHA256 `dc11218765b4072041d61a06d25022464990a1a8d62ee67f0e5165665866789b`. This binds the actual renders inspected; it does not turn uninspected pages into reviewed pages.

## Final frozen correction and bounded decision

The final frozen target is **integrated_v16**, 554 pages. I independently computed its PDF and source hashes. The v14-to-v16 source delta is limited to the explicit Delta notation for the realized-return check, the wage source-attribution correction, and changing Chapter 19's inaccurate promise that the summary table and later discussion follow “the same order” to “checks are developed below.” No equation, scientific result or execution qualification is removed by this delta.

I read the actual individual v16 renders at physical **354, 357–363**, then the updated contents page **12**: all nine pages changed by the final correction. The final evidence is:

- Page 354 now states `Delta r_t^b=(kappa_b/R^b)Delta q_t^b>0`, explicitly fixing the acquisition price. It retains the correct separation from the expected next-period return and forward spread. Boundary Four is unchanged from the inspected and corrected v14 page 314.
- Pages 357–358 call the level wage expression the household condition *underlying* C.57, then say: “Printed C.57 uses h*gamma in place of h/gamma.” The following sentence explains that h/gamma follows from the household primitive and C.52 after detrending and is used by the inspected YAML. This is the requested source-versus-correction distinction, placed directly beside the formula. The equation, no-habit case and gap sign remain legible and correct.
- Pages 359–362 preserve the closure and Appendix I–L discussion through its changed pagination, including the uncompleted variant inference and exact-path qualifications. The new flow has no missing line, broken equation, clipped diagram or table defect.
- Page 363 contains the corrected navigation sentence. Page 12's contents entries point to the updated printed section locations, including 18.6 at printed 344 and 18.6.2 at printed 345.

I independently compared full-page extracted text and 72 dpi raster bytes between v14 and v16 for pages 313–315 and 346–374. Only pages 354 and 357–363 differ in this scoped comparison, matching the author's complete-page carry record. For the initially reviewed pages 346–347 and 350–353, I also independently verified v12-to-v14 exact full-page text and raster equality. Thus the final scope combines direct reading of every changed page with explicit carry of previously read unchanged pages. Equality is used only to carry the existing reading; it is not a comprehension score or whole-book review.

The author's `v14_to_v16_exact_carry.json` reports only pages 12, 354 and 357–363 changed across all 554 pages; its SHA256 is `57e87fa27793f6440ed417c5fbf139e37b8850ac40f1d2491fb0809e0f6c9cc0`. I read that record and independently repeated the scoped comparison just described. I did not independently repeat the author's clean-source-archive rebuild. The final v16 `.log` was checked directly: 16 underfull-box entries, no matching overfull or undefined-reference/citation entry.

| Ledger | Final decision | Main limit and next justified action |
| --- | --- | --- |
| Six-question reader comprehension | Pass for the bounded model-reader review. Each question has a specific correction or diagnostic and an execution status; B1's misleading implication is removed. | Human reader judgment is still needed. No human preference or whole-book comprehension is inferred. |
| Mathematical and source integrity | Pass for the checked replacements, dates, density/curvature rules, units, wage derivation and source-attribution delta. No remaining identified veto in this scope. | This checks written mathematics against named witnesses; it does not certify a unique complete BGS system or all public implementations. |
| Rendering and engineering carry | Pass for the actual inspected pages and independently checked unchanged-page carry. | No exhaustive whole-book typography or clean-build reproduction by this reviewer is claimed. |
| Historical execution and research conclusions | Preserved. Local shims, D38 setup and matched-point accounting remain distinct from new model/inference validation. | No new corrected-model execution, posterior convergence, zero-effect liquidity experiment, exact replacement paths, foundation readiness or product capability is established. |

The strongest remaining alternative explanation is that a mathematically specific chapter still burdens a human reader through density or recurring scaffolding. This review supplies answers and observed interruption points, not a human reading trial. A concrete human comprehension failure, a conflicting technical source or a reproducible algebraic counterexample would overturn the corresponding part of this bounded pass. Further model execution is not required to deliver this manuscript repair under the stated scope.

### Final exact binding

Paths are relative to the release root as above; the same source filenames are used in each frozen build.

| Final input | SHA256 |
| --- | --- |
| `build_evidence/integrated_v16/bgs_release_candidate_2026_10_21.pdf` | `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0` |
| v16 `source/paper_appendix_mathematical_issues_reader_chapter.tex` | `572464220a707ff5b93dc76b1bba132493660cef59b1e05c6cd0ba64452c3fe9` |
| v16 `source/bgs_mathematical_economic_teaching_reconstruction.tex` | `6eb22e6f3cc1a33ecf3731a9a5a2a6f45a0d66d2adc5fb7636d71a8e05df951a` |
| v16 active Chapter 19 block, strictly between newline marker lines | `c13e66d7c43f9ffe91ede6731b98d5a2eea093ebad45ca17cbdc913ffb3d046f` |
| v16 `source/part_iv_candidate_and_evidence_route.tex` | `4c8fb5307cc06c7400511795ba2955301220a3f763888be83d05e753d5fad3f3` |
| v16 `source/chapter_7_source_led_archive.tex` | `27444eb9fbea33c0989d1dbabb6400a47288b8f3ee626e8952de6d3981031f3c` |
| v16 `source/parts_v_vi_scientific_reader_route.tex` | `dc20ac123608a7a9900c0fbc4b567bcb07845c968178a2a9309e4eaeb3d5e164` |
| v16 final LaTeX log | `1e792738b0a5eed89415fe05a66fff1d3fe1097cc9777197be9b56ce72ff14e2` |

For `revisions/chapters_18_19_2026_10_22/rendered_v16/page_NNN.png` at ascending page numbers 12, 354, 357, 358, 359, 360, 361, 362 and 363, the UTF-8 manifest `page_number + space + sha256(file) + newline` has SHA256 `cf154671ab12e3d803154cc632c459404d7bfa83f0211c1c7beac923bc266fd9`.

The inspected durable witnesses remain under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`. Recomputed follow-up hashes are: YAML `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7`; D266 official appendix text `cb44c20a583fd115b79667cc273c7ecd07c33929b26f6013b52c9ec06b6ea593`; D38 result `ccb8ae3f6de8ac5b2de16b03f6a4b815c661afa7c8a2afd1a8093a027459b61e`; D140 phase result `df8cf25deed7a2608835bb8ded6fd379100bc9404c03ad90ed544e74f8b05ba0`. Their exact paths and the other original evidence witnesses are recorded in `independent_review_v12.md` and this report's source discussion.
