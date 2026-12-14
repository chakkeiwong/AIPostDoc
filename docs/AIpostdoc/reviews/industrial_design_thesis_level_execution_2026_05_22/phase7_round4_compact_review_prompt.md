# Claude Review Prompt: Phase 7 Round 4 Compact Evidence Review

Return a final review in this single response. Do not use tools. Use only the
embedded evidence below. If the embedded evidence is insufficient to justify
acceptance, return `BLOCK`.

The first non-whitespace line must be exactly `ACCEPT` or `BLOCK`.

Review target class: `thesis_level_ai_postdoc_industrial_design_monograph_review`.

Question: Did Round 4 actually repair the Round 3 blocker, namely that the
monograph body still read as a generator-repetitive artifact rather than
chapter-specific thesis-grade synthesis?

Prior Round 3 verdict: `BLOCK`.

Round 3 blocker summary:

- surface variation improved, but the repeated rhetorical skeleton remained
  dominant across chapters, repair paragraphs, packet sections, and worked
  scenarios;
- packet-development sections and scenarios still behaved like fixed templates
  with field substitution;
- Phase 7 acceptance required a change in the dominant reading experience, not
  only removal of bad phrases or passage of page/word gates.

Round 4 local facts:

- `python3 -m py_compile .../build_thesis_monograph.py` passed.
- generator rebuild passed.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error ...tex` passed.
- `pdfinfo ...pdf` reports 151 pages.
- `detex ...tex | wc -w` reports 59,513 words.
- `rg -o 'Worked Scenario [0-9]+\.[0-9]+' ...tex | wc -l` reports 55.
- old blocker-string check has no matches for:
  `not as a row imported`, `scenario turns on`,
  `next artifact is therefore narrower`, `Mechanism Development From`,
  `Packet Fulfillment Candidate`, `Integration candidate`,
  `The old behavior allowed this failure`,
  `The actor in this scenario is not merely`, `This scenario is distinct`,
  `bounded rule: the agent must preserve`, and
  `state is the distinction between observed artifact`.
- `phase6_fulfillment_audits.md` explicitly says these hard gates are veto
  checks only and do not certify that the qualitative Round 3 blocker is fixed.

Evidence of Round 4 improvement:

Chapter 1 now includes chapter-specific argumentative passages:

```text
The contract manager is a small but decisive product surface. A serious task is not admitted until the user-facing
result has a target class and a delta over the prior artifact. For the industrial-design monograph, the prior
artifact is the 36-page medium brief, so the contract records that a new artifact must change the reader's
understanding of agent control law, corpus integration, and enforcement.

A useful way to read this chapter is as a refusal to begin with layout. The product first asks what would count as
a better artifact for the specific reader.

The most important design choice in the contract chapter is that the reader delta is recorded before any document
exists. That order feels fussy only if writing is treated as production of text. In this project, writing is also
control of scientific status.
```

Chapter 2 now includes chapter-specific BGS evidence-role argument:

```text
The evidence map is organized around witness roles. The paper is a rendered statement of equations and prose; the
YAML is an executable-adjacent specification; MATLAB and CSV files are data-transformation witnesses; dossiers
are evaluated research packets; reviews are target-scoped judgments; diagnostic branches are instruments.

The BGS case is powerful precisely because it is messy.

The case chapter has to do a delicate thing: keep the BGS evidence vivid without letting it become a trophy. The
real case was not valuable because it delivered a clean corrected model. It was valuable because it exposed how
many different objects can look like evidence while supporting different kinds of claims.
```

Chapter 5 now includes chapter-specific Decision Kernel argument:

```text
The Decision Kernel is implemented conceptually as a branch reducer. It asks which action best satisfies the
objective contract after visible failure modes are expanded.

The Decision Kernel chapter is not a celebration of planning. It is a critique of unpriced immediacy. The branch
that starts writing the full artifact often looks efficient because it moves directly toward the user's visible
desire. The hidden cost is that the artifact may be optimizing the wrong target for hours before anyone notices.
```

Chapter 9 now includes chapter-specific witness-card argument:

```text
The witness service should make evidence friction visible. A source packet has path, hash or provenance, extract,
rendering method, parser confidence, witness role, conflict set, and permitted claims.

The witness-card chapter turns citation into an interface problem. Traditional prose can hide the distance
between a claim and its evidence because the source appears downstream, often as a single reference. A witness
card puts the rendered extract, parsed representation, provenance, confidence, and conflict status beside the
sentence while the sentence is being formed.
```

Evidence of remaining repeated structure:

Evidence-use paragraphs still use repeated templates with slot substitution:

```text
ART-001 enters the chapter as a process/governance witness. Its job is to put pressure on the contract intake panel:
the design now has to carry the target class field instead of treating the case as background context.

The use of ART-003 is deliberately narrow. It does not certify the macro-finance result; it supplies a
process/governance witness showing why local completion repeatedly looked responsible while missing the target class
must be blocked locally.

For ART-005, the important reader-facing question is not whether the artifact exists, but whether it changes what
the agent may do next.
```

Failure-repair paragraphs still share a repeated skeleton:

```text
The repair work in this chapter is intentionally not four copies of one rule. Each failure changes a different part
of the contract intake panel.

Design repair for blocked dossier accepted as thesis progress: the old signal was that a file, verdict, or
diagnostic was visible. The repair is concrete: create or inspect target class, then use that field when the chapter
adds a required prior-artifact comparison before drafting.

Design repair for compiled PDF treated as substance: this failure is routed through objective-output contract for
the monograph itself, with fake-progress modes and review-target boundaries. The tactic is to route the decision
through a target-class check before it can influence prose.
```

Packet sections still use slot substitution:

```text
PDP-01 supplies an objective-output contract with explicit fake-progress vetoes; in this chapter it is attached to
the target class field and anchors this design move: the chapter adds a required prior-artifact comparison before
drafting. PDP-20 supplies a quantitative substance gate that also rejects the 36-page baseline; in this chapter it
is attached to the prior artifact field and anchors this design move: the chapter stores the review target beside
every acceptance record.
```

Operational-surface paragraphs still repeat across chapters:

```text
The operational surface is the contract intake panel. Its chapter-local state is not generic "carefulness"; it is
target class, prior artifact, and forbidden promotions.

The operational surface is the source-witness console. Its chapter-local state is not generic "carefulness"; it is
paper witness, executable-adjacent witness, and data-script witness.

The operational surface is the branch reducer. Its chapter-local state is not generic "carefulness"; it is objective
contract, candidate action, and anti-success mode.

The operational surface is the evidence card service. Its chapter-local state is not generic "carefulness"; it is
rendered source, parsed source, and conflict certificate.
```

Worked scenarios still use the same actor/object/surface/field/gate machine:

```text
Worked Scenario 2.1: The agent receives paper/YAML disagreement and creates witness packets rather than choosing
the convenient source. The source witness curator begins with ART-004, not with a blank instruction to be careful.
The important decision is whether the source-witness console has a usable paper witness field.

Worked Scenario 5.1: A rewrite request triggers comparison of chapter-slice-first, full-draft-now, and companion-
document paths. The decision-kernel operator begins with ART-001, not with a blank instruction to be careful. The
important decision is whether the branch reducer has a usable objective contract field.

Worked Scenario 9.1: Rendered C.57 says h times gamma while YAML uses h divided by gamma; the packet records a
conflict, not a verdict. The witness packet author begins with ART-007, not with a blank instruction to be careful.
The important decision is whether the evidence card service has a usable rendered source field.
```

Return exactly one top-level verdict: `ACCEPT` or `BLOCK`.

BLOCK if a major blocker remains:

- the Round 4 chapter-specific additions are real but too isolated to repair the
  surrounding generator skeleton;
- the dominant reading experience is still generated modular blocks rather than
  chapter-specific thesis-level synthesis;
- hard gates are treated as proof rather than veto evidence;
- unsupported BGS correctness, implementation readiness, production readiness,
  thesis progress, or review-transfer claims remain.

If ACCEPT, state exactly what is accepted and residual risks.

Acceptance must not certify BGS correctness, implementation readiness,
production readiness, thesis progress, or anything outside this review target.
