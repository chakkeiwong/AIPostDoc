# AI Junior PI Scientific-Motivation Product Iteration Result

Date: 2026-07-19

Status: `REGRESSION_EXECUTED_AWAITING_PI_MOTIVATION_VERDICT`

## Decision

PI feedback on M6 validated the local reader-state transition behavior and
identified a separate product failure: the document explained the puzzle and
the route, but did not establish why the question deserves study, what changes
if the mechanism is misunderstood, or what answer the research program seeks.

The reusable authoring program was changed before the document. A
`scientific_motivation_ladder` was installed, then rerun on the M6 entrance to
create a separate M7 candidate. The regression provides implementation and
rendering evidence only. It awaits PI reader judgment.

## Product Failure And Modification

The prior skill contained the field "live puzzle and why it matters," but that
field was under-specified. It could be satisfied by stating an anomaly or adding
the word "important." The missing behavior was an explanatory chain:

```text
observed phenomenon or decision
-> aggregate or conventional blind spot
-> consequence of getting the mechanism wrong
-> serious competing explanations
-> exact unknown to discriminate
-> knowledge, prediction, or decision payoff
-> why this framework and evidence can answer it
-> claim boundary
```

This behavior is now installed in:

- `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/SKILL.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/references/reader_comprehension_contract.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/agents/openai.yaml`

No new runtime, controller, database, plugin, or schema was added.

## M7 Reader-Facing Delta

The M7 entrance now establishes:

1. **Phenomenon:** a granular public order can expand recipients and suppliers
   while downstream customers contract after input prices and wages rise.
2. **Aggregate blind spot:** GDP or an aggregate multiplier can net out broad
   propagation, reallocation, and crowding out, so it does not reveal how the
   response was produced.
3. **Consequence:** spending composition, information timing, prices, nominal
   rigidity, labor mobility, and capacity imply different counterfactuals even
   when aggregate responses look similar.
4. **Answer target:** explain the full recipient--supplier--customer
   price--wage--quantity response under one treatment and timing convention,
   adding capacity or decreasing returns only after closer margins fail.
5. **Framework payoff:** a DSGE-type model forces supplier prices, customer
   costs, wages, factor movement, quantities, financing, and policy to coexist
   in one equilibrium and permits nested common-object comparisons.
6. **Boundary:** M7 does not claim that relative industry effects sum to GDP,
   that model-conditional welfare and policy results transfer to procurement,
   or that a benchmark or model is ready.

The front-door changes affect the title-page motivation surface, abstract, and
the new Section 1 opening before navigation. The accepted M6 Part I transition
sequence remains unchanged after the shifted line numbers.

## Fidelity And Rendering

M6 comparator:

- TeX SHA-256: `a054b289492b9364e0d8e3a7c8502b9ab083b8771fcd165418d3c2d70ff6e81e`
- PDF SHA-256: `a8988c6b4303a2f9f5199da67b8593f950f81b34410f2caad440dbf4ce079552`
- 117 pages

M7 candidate:

- TeX SHA-256: `16039fda2d5a12eef2346005987445e43e594cdd6317e4ffe230753efb077a15`
- PDF SHA-256: `da28e89fa6f27cf067f414aef8cf92de78dbb9b4df70f74f17a0015bc5e864ea`
- 118 pages
- TeX delta against M6: 89 insertions and 29 deletions
- direct TeX word delta: 47,574 to 48,113, or +539 words

Page and word changes are descriptive only. M6 and M7 retain 116 equation
environments, 108 labeled equation environments, 115 labels, 115 unique labels,
32 sections, and the complete technical body. One new reader-facing subsection
organizes the old navigation material under the motivation section.

The final `latexmk` build completed with no warning, error, overfull/underfull,
undefined-reference, duplicate-label, or fatal-error log match. Pages 1--10
were rendered and inspected individually and as a contact sheet. No clipping,
overlap, broken citation, or unreadable display was found.

The TeX body from `\part{Why exposure alone cannot predict an industry
response}` onward is byte-identical between M6 and M7. This directly verifies
that the scientific-motivation regression did not alter the accepted M6 Part I
reader-state sequence or the later technical body.

The motivation claims were checked against the BCT, BRS/BRSO, FPS, and Rubbo
technical reading notes. One welfare-loaded phrase, "costly reallocation," was
removed because the local evidence establishes reallocation but not a general
welfare cost.

## Four-Ledger Verdict

| Ledger | Verdict | Remaining limit |
| --- | --- | --- |
| Reader comprehension | `motivation_ladder_present_candidate_ready_for_pi_test` | The opening now contains the phenomenon, blind spot, consequence, answer target, and framework payoff. Only PI reading can establish whether it creates a genuine reason to care. |
| Mathematical integrity | `preserved_not_rederived` | The mathematical structure is unchanged; no equation was independently rederived. |
| Source fidelity | `pass_after_welfare_implication_removed` | Motivation is tied to inspected evidence and model-conditional policy/welfare claims are qualified. |
| Typography and rendering | `pass_for_pages_1_10` | The 118-page PDF builds cleanly and the opening renders coherently. |

## Next Decision

Compare M6 with M7 at the entrance, especially page 1 and M7 pages 5--8. The
question is not whether M7 contains more motivation text. It is whether the
reader can now explain why the research matters, what answer it seeks, and why
a DSGE-type framework is useful before entering Part I.

M5 remains open. M7 is a regression candidate, not a promoted canonical file.
