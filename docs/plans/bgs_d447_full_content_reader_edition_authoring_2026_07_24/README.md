# Scholarly Research Proposal Template System

This directory is the canonical entry point for the scholarly proposal
authoring templates. It separates the act of writing a persuasive explanation
from the standards and reviews that protect its scholarship. The separation is
deliberate: research and audit should strengthen the reader's journey, not
become the journey.

Template release: `2026-07-24.1`

## Start Here

Normally, copy this complete directory to a versioned project location such as
`docs/plans/<proposal>-authoring/`. Edit only
[`authoring-master-program-template.md`](authoring-master-program-template.md)
there. Keeping the files together preserves links and freezes the exact
standard used by the project without turning the reference files into forms
that must be filled.

If a project instead copies only the authoring program, replace every relative
package link with the bound shared or vendored path before execution and record
the source commit. A program with unresolved reference links is not ready to
run.

The system has five parts:

| File | Job | Authority |
| --- | --- | --- |
| This `README.md` | Selects and binds the parts into one template system. | Composition, profiles, precedence, and version binding. |
| [`authoring-master-program-template.md`](authoring-master-program-template.md) | Guides the writer from live question to reviewed proposal. | Authoring sequence, repair loop, and working artifacts. |
| [`scholarly-standard.md`](scholarly-standard.md) | States what the proposal must get right. | Scholarship, mathematics, evidence, identification, implementation, and feasibility. |
| [`review-and-reader-rubrics.md`](review-and-reader-rubrics.md) | Tests the proposal from distinct human positions. | Author rereads, independent readers, and acceptance evidence. |
| [`tool-roles-and-integrity.md`](tool-roles-and-integrity.md) | Gives optional research and document tools bounded supporting roles. | Tool selection, evidence limits, and backstage use. |

No file is optional in the sense of being unknown. Proportional use means that
the authoring program selects a proposal profile and records why particular
standard modules or review positions do not apply. It does not mean silently
ignoring them.

## One Proposal, Several Readers

A circulated proposal rarely has one primary reader. It may reach colleagues,
domain specialists, quantitative reviewers, empirical researchers, engineers,
managers, and a mixed panel. Do not write separate intellectual stories for
each group. Build a **reader coalition** around:

- one opening problem and its stakes;
- one main proposition and one chain of supporting claims;
- one stable running example;
- one shared conceptual floor that every reader can reach;
- one conclusion and decision request; and
- several legitimate exit depths for readers who need more evidence,
  mathematics, measurement detail, or implementation precision.

The main text carries the shared journey. Technical sections deepen it.
Appendices preserve derivations, source concordances, registries, and
implementation detail that would interrupt the journey. A reading-route note
may tell readers where to go next, but every route must reconnect to the same
claim spine and conclusion.

## Proposal Profiles

Choose one scientific base profile in the copied authoring program:
`conceptual`, `empirical`, or `structural`. Add `synthetic-closure` when the
proposal must establish a fully specified data-generating or solution system
before actual-data work. Add `implementation-bearing` when the proposal
promises an implementation north star. A hybrid proposal composes the named
obligations; it does not invent an unstated standard.

| Profile | Reader-facing promise | Standard modules that always apply | Additional modules |
| --- | --- | --- | --- |
| `conceptual` | Establish a consequential question, fair alternatives, a defensible proposed explanation, and a discriminating research program. | Argument, source discipline, candidate comparison, claim boundaries, falsification, feasibility, and ethics where relevant. | State an explicit no-implementation boundary. |
| `empirical` | Show how evidence can distinguish the proposed explanation from serious alternatives. | All conceptual obligations. | Data provenance and access, measurement, design, identification, estimator target, uncertainty, and empirical falsification. |
| `structural` | Define the actors, timing, information, laws, observed-data target, counterfactual, and identification needed for structural claims. | All conceptual and applicable empirical obligations. | Mathematical closure, state and observation laws, normalizations, likelihood or analogous target, counterfactual semantics, and value definition. |
| `synthetic-closure` modifier | Show that the current scientific target can be instantiated, generated or solved, independently scored, identified where claimed, recovered under registered cells, and challenged before actual-data work. | All obligations of the scientific base profile. | Current-target/legacy crosswalk, complete DGP or solver contract, exact small case, oracle/observed separation, independent likelihood or solution reconstruction, identification-before-recovery, uncertainty-aware recovery, adversarial and observational-equivalence tests, and candidate-versus-direction failure classification. |
| `implementation-bearing` modifier | Let an engineer plan implementation without inventing scientific choices. | All obligations of the scientific base profile being implemented. | Frozen reference case, equation-to-data/code/test trace, parameter/support registry, numerical route, diagnostics, and a precise no-code boundary for unresolved choices. |

Profile selection changes depth, not honesty. A conceptual proposal need not
pretend to have an estimator. An implementation-bearing proposal cannot omit an
observation law because its prose is persuasive.

The synthetic-closure modifier is not a weaker name for empirical evidence.
It is a prerequisite when the project first needs to know whether its proposed
scientific object is coherent and recoverable under controlled truth. Passing
it establishes only the declared synthetic target. It does not establish real
measurement, institutional access, behavioral realism, field sample size, or
deployment validity.

A one-episode DGP is not automatically an MDP. Use the dynamic label only when
the proposal declares a state sufficient for future evolution, actions,
transition law, reward or value, horizon and discounting, policy semantics, and
any strategic response or explicit no-response boundary.

## Coherence Contract

Before drafting, bind these six objects in the copied program:

1. **Reader coalition:** who will circulate the document, what all readers
   should understand, and what specialist exit each group needs.
2. **Claim spine:** one main proposition, no more than three supporting claims,
   one principal rival, one running example, and one final request.
3. **Narrative prototype:** a two-to-four-page prose-first account that proves
   the story can be told before large research and audit structures accrete.
4. **Content-preservation map:** where useful material from every prior source
   will enter the new story, move to an appendix, be corrected, or be removed
   as exact duplication.
5. **Standard profile:** the applicable substantive modules from
   [`scholarly-standard.md`](scholarly-standard.md).
6. **Review coalition:** the author reads and genuinely independent readers
   selected from
   [`review-and-reader-rubrics.md`](review-and-reader-rubrics.md).

These bindings make the split files one program. The copied authoring program
is the project-specific control surface; it links every selected obligation to
the canonical standard and every review claim to the canonical rubric.

## Authority and Precedence

Project instructions, submission rules, and explicit human decisions outrank
this template. Record deviations in the copied authoring program rather than
quietly editing the meaning of a standard.

Within this package:

- this file controls composition and version binding;
- the authoring program controls sequence and project artifacts;
- the scholarly standard controls substantive sufficiency and claim scope;
- the review rubrics control what counts as an author read, independent read,
  or acceptance decision; and
- the tool reference controls the authority limits of optional tool evidence.

If two components appear to conflict, apply the more conservative substantive
claim and record the conflict. Do not duplicate a rule in several files to
resolve it; repair the canonical owner and link to it.

## Binding a Project Copy

Record the following in the copied authoring program:

```text
Template system: scholarly-research-proposal
Template release: 2026-07-24
Source repository commit: <commit>
Scientific base profile: <conceptual/empirical/structural>
Implementation-bearing modifier: <true/false>
Synthetic-closure modifier: <true/false>
Canonical standard: <path or frozen project copy>
Canonical review rubrics: <path or frozen project copy>
Canonical tool reference: <path or frozen project copy>
Declared deviations: <none or anchored explanation>
```

Use stable heading anchors when referring to a standard module. If the project
vendors all files, keep their relative paths intact. If it links to the shared
repository, freeze the commit so later template improvements do not silently
change an in-progress proposal's standard.

## What the System Does Not Automate

The template can expose missing work and make review reproducible. It cannot
score whether prose is pleasurable, certify mathematical truth, prove
literature completeness, act as an independent reader, or accept a proposal.
Those remain acts of checked scholarship and human judgment.
