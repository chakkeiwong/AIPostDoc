# Claude Review Prompt: Product-Spine Sample Repair Before Scaling

Return a final review in this single response. Do not use tools. Use only the
embedded evidence below. If the embedded evidence is insufficient to justify
sample acceptance, return `BLOCK`.

The first non-whitespace line must be exactly `ACCEPT` or `BLOCK`.

Review target class: `product_spine_sample_repair_review_before_scaling`.

Question: Do the repaired representative chapters show that the industrial
design thesis can be written from a coherent AI-PostDoc product-design spine,
rather than from the Round 5 generator-regular middle layer, well enough to
justify scaling the repair to the remaining chapters?

This is not a Phase 7 full-monograph review. Do not accept because the PDF
builds, because the prose is improved, because the sample is shorter, or
because some chapters are strong. Accept only if the selected sample appears to
repair the specific Round 5 blocker for those chapters and gives a credible
writing pattern for scaling.

## Baseline

Phase 7 Round 5 returned `BLOCK`.

Round 5 blocked because the document still read as a dominant repeated prose
machine:

- all 18 chapters had highly regular architecture;
- failure translations behaved as template families;
- worked scenarios showed family-level templating;
- implementation-implication sections became a new scaffold;
- evidence arcs often read as mechanism summaries rather than deeply worked
  artifact-specific synthesis.

The user's deeper diagnosis is:

```text
artifact_disposition_pressure_overrode_product_design_synthesis
```

The repair target is the product question:

```text
What AI postdoc are we designing, how does it work for a researcher, and what
product architecture follows from the case evidence?
```

## Current Repair

The repair selected five representative chapters:

- Chapter 1: Product Objective And Reader Contract;
- Chapter 2: The BGS Full Real-Life Case As Product Evidence;
- Chapter 5: Objective-Output Contract And Decision Kernel;
- Chapter 14: Artifact-To-Chapter Integrator;
- Chapter 17: Review Protocol And Industrial Rollout.

These chapters were hand-authored as explicit overrides in:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

The generated TeX was rebuilt at:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
```

## Local Diagnostics

- Decision Kernel plan validates: accepted, 3 candidate actions, selected `A1`.
- `tests/test_decision_kernel.py tests/test_execution_persistence.py`: 20 passed.
- `python3 -m py_compile build_thesis_monograph.py`: passed.
- thesis generator rebuild: passed.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error`: passed.
- rebuilt PDF pages: 126.
- rebuilt TeX word count by `detex | wc -w`: 45,237.
- selected chapter spans for Chapters 1, 2, 5, 14, and 17 contain no matches for:
  `Failure translation`, `Worked Scenario`,
  `An implementation of this chapter would begin`, or
  `Implementation Implication`.

Important: the page and word counts fail the old full-monograph quantitative
floor. This is expected and is a veto against full Phase 7 acceptance. It is
not by itself a veto against this sample-only review target. The sample target
asks whether the writing pattern should be scaled, not whether the current
candidate is an accepted monograph.

## Evidence From Chapter 1

```text
The AI postdoc designed in this monograph is not a text generator with a longer
memory. It is a research workbench that keeps a scholarly task honest while
the work is still moving. The first surface is therefore not an editor, a
dashboard, or a build button. It is the contract panel a researcher sees before
a serious run starts. The panel asks what output would change the reader's
state, which prior artifact must be surpassed, what stronger labels are
forbidden, and which review target will judge the run. In the present case the
prior artifact is the 36-page medium brief, and the forbidden shortcut is to
treat a larger PDF, a cleaner audit, or a preserved reset memo as thesis-level
design substance.
```

```text
The ordinary workflow has four moments. First, the researcher chooses the
active lane and baseline. In this run that lane is the industrial design
thesis, not foundation control, and the baseline is Claude's Phase 7 Round 5
block. Second, the workbench asks for the reader delta in operational
language. Here the delta is a product-design spine: what AI postdoc is being
designed, how it works for a researcher, and what architecture follows from
the case evidence. Third, the agent performs only work that can satisfy that
delta. If the next action is another broad generator rewrite, the contract
rejects it because Round 5 already showed that broad generated coverage can
pass hard gates while failing as a reading experience. Fourth, the report
returns to the same contract and says which part of the delta was actually
changed.
```

## Evidence From Chapter 2

```text
The BGS case enters the product as a stress fixture. Its value is that it
forced the agent to handle paper equations, YAML specifications, MATLAB
scripts, CSV transforms, diagnostic branches, and review records that did not
all support the same sentence. A weaker monograph would turn that richness
into an inventory. This chapter gives it a product role. The AI postdoc needs
an evidence console that shows what each source can support, what it cannot
support, and what claim remains blocked. The case is useful because it makes
the wrong shortcut attractive: choose the most convenient source and keep
writing.
```

```text
Suppose the researcher is reading a passage about a household equation
conflict. The console does not ask which source "wins." It first shows a
rendered-paper card and a parsed-YAML card side by side. The paper card may
support a statement about what appears in the manuscript. The YAML card may
support a statement about an executable-adjacent specification. A conflict
badge then says which parent claim is blocked, which local design lesson
remains usable, and what future source check could change the status. The
writer can still use the case, but the safe sentence becomes narrower: this
conflict motivates a witness-packet requirement; it does not prove the BGS
model has been corrected.
```

## Evidence From Chapter 5

```text
The Decision Kernel is the product surface that appears when a serious task
offers an obvious first move. The visible move is often seductive because it
produces the artifact the user seems to want: write the full draft, build the
PDF, run the long diagnostic, ask for final review. The kernel slows that
moment down just enough to make the cost of the first move visible. It asks
what contract the move satisfies, what fake-success route it invites, what
alternatives exist, and which branch best buys the reader delta. In this run
the tempting move was another broad rewrite. Round 5 proved that such a move
can create impressive volume while leaving the middle layer machine-regular.
```

```text
The sample branch is not a smaller final answer. It is a discriminating test
of the repair idea. If five chapters spanning objective, case evidence,
control law, artifact integration, and review protocol still read as a
repeated prose machine, scaling would be waste. If those chapters become
product-native while unrepaired chapters remain regular, the next justified
action is to scale the proven writing pattern carefully. The kernel therefore
treats a sample review as information gain, not as a shortcut to acceptance.
```

## Evidence From Chapter 14

```text
The deepest Round 5 diagnosis is that artifact disposition pressure overrode
product design synthesis. The candidate tried to prove that enough corpus
artifacts had been touched. That pressure filled the chapters with artifact
identifiers, packet roles, failure families, and scenario counts. The
integrator chapter now starts from the opposite rule: the corpus is not a pile
to display. It is authoring memory. It should enter the thesis only when it
changes what the product does, what the reader can inspect, or what claim is
blocked.
```

```text
The product surface is a body-delta inspector. For each proposed artifact use,
it shows four fields: artifact, proposed chapter move, reader-facing
consequence, and forbidden promotion. It then asks for a span in the chapter
where the consequence appears. No span, no credit. The inspector should make
appendix-only credit difficult by default. It should also allow an artifact to
be deferred without shame. Some evidence belongs in a future research queue,
not in the current thesis body.
```

## Evidence From Chapter 17

```text
The review protocol treats a verdict as a control event, not a social mood. A
review has a target, an artifact set, a blocker set, a non-transfer boundary,
and an unlocked frontier. Round 5 is therefore not merely "bad news." It is a
precise input: the sample must remove the generator-regular middle layer
before another full Phase 7-style review can be meaningful. The product should
preserve that instruction and prevent the agent from spending the review as if
it were a vague request for better wording.
```

```text
The rollout plan starts with writing discipline, not software claims. First,
repair the sample. Second, review the sample under a sample target. Third,
scale the product-spine prose across the remaining chapters. Fourth, rebuild
the full candidate and run Phase 6-style local checks as veto diagnostics.
Fifth, request a new full-document qualitative review under the declared
monograph target. Only after a full accepted design artifact exists should
implementation planning begin, and even then the result is a roadmap, not
production readiness.
```

## Remaining Risks

The unrepaired chapters still contain the old generic middle-layer labels and
family patterns. Therefore an `ACCEPT` here must mean only:

```text
sample repair is good enough to scale
```

It must not mean:

```text
Phase 7 accepted
full monograph accepted
thesis progress certified
BGS correctness certified
implementation readiness certified
production readiness certified
```

## Review Questions

Return `ACCEPT` only if all of the following are true:

1. The selected sample chapters no longer read like the Round 5
   template-family middle layer.
2. The sample defines a clearer AI-PostDoc product: researcher workflow,
   product surfaces, control law, evidence/memory model, artifact-integration
   behavior, review loop, failure recovery, and rollout.
3. Corpus evidence supports the product spine instead of driving every
   paragraph.
4. The sample gives a credible writing pattern for scaling to the remaining
   chapters.
5. The review can remain sample-only without implying full monograph
   acceptance.

Return `BLOCK` if the sample is merely smoother prose, if it remains too
abstract to guide scaling, if it replaces the old scaffold with a new
scaffold, or if the embedded evidence is insufficient.

Non-claims: this review does not certify Phase 7 acceptance, thesis progress,
monograph completion, BGS scientific correctness, corrected-model status,
implementation readiness, or production readiness.
