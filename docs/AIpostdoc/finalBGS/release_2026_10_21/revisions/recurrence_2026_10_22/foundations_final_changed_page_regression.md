# Foundation pages: v13 changed-page regression

Date: 2026-10-23. Reviewer: `monograph_foundations_review`.
Disposition: scoped successor-build regression complete; this is not release
acceptance. Root owns manuscript edits and builds. No TeX or scientific-model
files were changed in this review.

## Frozen build and review scope

The inspected PDF is
`build_evidence/recurrence_exec_v13/bgs_release_candidate_2026_10_21.pdf`,
532 pages, SHA256
`08eb8c1f8d31d2ec26074b4d9a91b33f91bd5c417671d962d1fb7e022003bd54`.
The hash and page count were checked directly. Pages were rendered at 110 dpi
and inspected as full-page images. The assigned v13 page ranges and adjoining
context were reviewed in groups of at most six:

| Physical pages | Printed pages | Coverage |
|---|---|---|
| 57–69 | 42–54 | Completed before this continuation; retained from the handoff record |
| 74–81 | 59–66 | Completed before this continuation; retained from the handoff record |
| 84–113 | 69–98 | Completed before this continuation; retained from the handoff record |
| 121–128 | 106–113 | Inspected in this continuation; p.124 was added to bridge the initial sample |
| 151–156 | 136–141 | Inspected in this continuation |
| 157–159 | 142–144 | Added to verify the Part III/Chapter 8 transition and the inherited sparse-opening finding |
| 160–175 | 145–160 | Inspected, including pages 163–167 to check the inherited Chapter 8 transition finding |
| 179–185 | 164–170 | Inspected in this continuation |

The unique coverage is 91 physical pages. It is a targeted changed-page
regression, not a continuous read of the full volume. The frozen v10 continuous
review remains at `foundations_v10_continuous_regression.md`; the page map
`v10_v13_page_map.json` is used only to carry page identity and navigate to
reflowed text. Its body-text equality ignores whitespace and says nothing
about visual layout or reader comprehension.

The preflight passes for this bounded question: the current PDF is identified,
the earlier findings are kept separate from new inspection, and compilation or
page-map similarity is not treated as evidence of comprehension or mathematical
correctness. The test here is whether the previously reported local repairs
hold in the frozen v13 rendering and whether these pages preserve their local
reader path.

## Regression findings

| Prior finding or target | v13 evidence | Disposition |
|---|---|---|
| Chapter 4 Euler callback and capacity transition | Physical 57–69 retains the repeated household margin and the Chapter 4-to-5 question about capital value, investment timing, and production. The chapter transition proceeds into the SW accounting and primitive choices. | No regression identified. The v10 callback/heading-placement findings are recorded as repaired in the prior v13 inspection. |
| Chapter 5 definition of gross balanced-growth `gamma` and Chapter 6 Calvo `gamma` | Physical 74–81 defines gross balanced-growth `gamma` where `H=h/gamma` is introduced. Physical 112 distinguishes the Chapter 7 growth factor from the GK price non-reset probability before equation 6.36. | Repaired and visible. |
| Chapter 7 entry should retrieve growth meaning | Physical 122 (printed 107) says `gamma` again denotes gross balanced growth, as in Chapter 5, and distinguishes it from GK Calvo non-reset probability. The bridge from GK asset holdings to BGS scaled asset-clearing quantities remains visible on physical 121. | Repaired and visible. |
| Equation 7.5 productivity shock and derivation of 7.10 | Physical 126 (printed 111) displays production as `exp(epsilon_t^a)` times the production inputs, explains the productivity level versus its log deviation, and derives the labor marginal product used for the later row. | The reported correction remains in place; no regression identified. |
| Household heading stranded at physical 127–128 | Physical 128 (printed 113) begins with the household FOCs and the investment derivatives; the preceding household problem and multipliers are on physical 127. The derivation continues into the log-linear SW map. | Placement is repaired; the heading and first substantive material are together. |
| Chapter 7 forced break between rental-rate and wage recaps | Physical 153–155 (printed 138–140) carries production, rental-rate, markup, wage, policy, and receiving-row material across consecutive pages. No large forced blank break remains between the rental-rate discussion and wage relations. | Repaired. The sequence remains dense, but its transitions and sign substitutions are visible. |
| Chapter 8's premature “next chapter” transition and informal aside | Physical 163–167 (printed 148–152) presents the named slack/binding equations, backward solution and forward sign test, then closes by returning to consumption/inflation and motivating reusable maps. The prior “next chapter” mismatch and “graph does not blush” wording are absent in this inspected continuation. | Repaired. The closing page (physical 167) is sparsely populated, but its transition question is substantive and legible. |
| Chapter 9 section 9.2 heading/question stranded at page turn | Physical 170 (printed 155) places the heading, question, diagram, and first explanation together. The scalar substitutions and numerical 1, 1.8, 2.44 callback precede the matrix sum; the next page explains the finite-sum identity and its inverse condition. | Repaired. No clipped derivation was found. |
| Chapter 11 repeated notional-scalar explanation | Physical 179–181 (printed 164–166) introduces the scalar feedback once, then defines and dimensions the augmented system before deriving slack-row blocks. The repeated scalar/max/impact-vector explanation identified in v10 is no longer apparent in the rendered progression. | Repaired; the dimension and Kronecker explanation remains. |
| Chapter 11 section 11.3 opening separated from its explanation | Physical 182 (printed 167) places the section heading, reader question, diagram, and the start of its explanation on one page; the state/control example follows on physical 183. | Repaired. |

## Reader-path and layout observations

The reviewed pages preserve a cumulative route through the foundations. The
GK-to-BGS bridge on physical 121 translates the asset holders and scaled
clearing equations before the SW block begins. Chapter 7 then names the
balanced-growth and log-deviation conventions before deriving the producer and
household problems. The dated investment derivatives precede the collected
SW rows, and the later interface recalls how the financial wedge travels
through capital value, investment, utilization, cost and inflation. In Part
III, the scalar path contradiction motivates regime rows; Chapters 9–11 carry
that same proposed spell into repeated-substitution maps and source-specific
systems. Important quantities are recalled at points of reuse rather than
left entirely to memory.

The local argument is substantially easier to follow than a bare equation
catalogue, and the equations, tables and diagrams in the inspected pages render
legibly. This does not establish that the entire document reads as a coherent
monograph. Reader questions, timeline diagrams and boxed summaries still
interrupt the prose frequently. The Chapter 7 bridge and recap material is
useful, but several orientation pages precede the first primitive problem;
their repeated schematic framing still gives the chapter a staged, handbook
quality. Physical pages 84, 157, and 167 also have conspicuous unused space at
chapter or part boundaries. The latter pages contain transition material, so
this is a pacing observation rather than evidence of a missing derivation.

## Separate verdicts and limits

| Dimension | Bounded verdict |
|---|---|
| Reader comprehension | The named foundation-page repairs generally hold in v13. The visible sequence recalls relevant prior results and develops several derivations step by step. Frequent schematic framing and some sparse boundary pages remain; no whole-monograph coherence or human-reader acceptance is inferred. |
| Mathematical integrity | The targeted rendered equations and intermediate steps remain present, including the exponential productivity level and the later log-MPL relation. This review did not re-derive every equation, rerun a model, or certify equations outside the inspected scope. |
| Source fidelity | No source-boundary regression was apparent in these pages. This visual check does not replace the frozen source-hunk dispositions or independently certify every attribution and imported result. |
| Typography and navigation | The named stranded openings at 127→128, 171→172, and 182→183 are visibly corrected in v13; no clipped equation was identified. Sparse chapter/part boundary pages remain a pacing concern. |

This report supports a scoped foundation-page regression pass only. It does not
approve the release, certify the full document against every policy in
`~/python/claudecodex/policies`, establish mathematical correctness of the
complete manuscript, or substitute for a human judgment that the monograph is
coherent and pleasurable to read. The source preservation comparison and the
whole-document policy audit remain separate evidence.
