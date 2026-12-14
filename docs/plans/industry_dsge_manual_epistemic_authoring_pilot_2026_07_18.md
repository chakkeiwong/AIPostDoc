# Industry-DSGE Manual Epistemic Authoring Pilot

Date: 2026-07-18

## Outcome

Produce one standalone, reader-facing LaTeX chapter that teaches a consequential
cross-paper argument about heterogeneous industry responses in DSGE models. The
chapter must turn existing technical reading into scientific synthesis and a
testable research frontier. It must not shorten, replace, or edit the canonical
102-page dossier.

This is the manual authoring pilot recommended by the AI Junior PI
proposal-to-behavior audit. It tests the missing causal mechanism before any new
skill, controller, runtime, schema, or milestone is built.

## Scientific Question

After a monetary-policy disturbance, when can heterogeneous industry responses
be attributed to nominal rigidity, production-network propagation, or real
adjustment frictions, and what evidence would distinguish those mechanisms?

The chapter is not required to choose a project benchmark or claim novelty. It
must narrow the research frontier by identifying the response objects,
comparators, mechanism predictions, and empirical evidence needed for a later PI
decision.

## Reader Contract

Primary reader: a macroeconomist or advanced graduate student who knows a
one-sector New Keynesian model but has not read the industry-DSGE corpus.

After reading only this chapter, the reader should be able to answer:

1. Why do heterogeneous industry responses contain information that aggregate
   impulse responses discard?
2. Why can an input-output network create comovement without identifying the
   shock or the causal mechanism?
3. What does nominal rigidity predict at industry level, and why are price-change
   frequencies or aggregate fit insufficient evidence?
4. How do durability and limited labor mobility create vetoes or alternative
   explanations for sectoral quantity responses?
5. What do modern network Phillips-curve and supply/demand frameworks add beyond
   early multisector models?
6. Which observable response pattern and nested comparator would discriminate
   the three mechanism families?
7. What is the narrowest justified research program after this synthesis?

## Bounded Evidence Set

The pilot uses eight technically read source units:

- Foerster, Sarte, and Watson (2008): dynamic real-network baseline and the joint
  shock/propagation identification problem;
- Bouakez, Cardia, and Ruge-Murcia (2009): integrated multisector monetary DSGE;
- Nakamura and Steinsson (2010): state-dependent pricing, heterogeneity, and
  intermediate-input amplification;
- Barsky, House, and Kimball (2003/2007): durable-sector sign veto;
- Pasten, Schoenle, and Weber (2017): rigidity-network interaction under
  sectoral productivity shocks;
- Rubbo (2023): network Phillips curves, welfare, and policy target;
- Cantelmo and Melina (2020/2023): sectoral labor mobility and relative-price
  adjustment;
- Baqaee and Farhi (2020/2022): supply/demand taxonomy, slack, and
  network-adjusted discriminating evidence.

Existing PI reading notes and the cross-paper equation inventory provide the
source map. Primary PDFs are checked at the equation or claim anchors actually
used in the chapter. No new broad literature search or source registry is part
of this pilot.

## Five Live Authoring Objects

These objects guide the prose. They remain compact and are embedded in the
chapter source as author comments or reader-facing synthesis where useful; they
do not become a new package of ledgers.

### Research question

Can industry responses to an identified monetary shock distinguish nominal
rigidity from network propagation and real reallocation, rather than merely show
that industries respond differently?

### Candidate explanations

1. Nominal adjustment: industries with greater effective price or wage rigidity
   absorb more of a demand disturbance through quantities.
2. Network propagation: supplier/customer exposure transmits demand and price
   wedges, potentially changing signs and comovement.
3. Real adjustment: durability, capital adjustment, and labor mobility alter the
   shadow value and feasible timing of industry output and employment.

These mechanisms can interact; the scientific task is not to force exclusivity
but to construct nested comparisons that identify their marginal contribution.

### Evidence-update sequence

1. FSW shows that common industry movement does not identify a common shock;
   shocks and propagation must be separated jointly.
2. BCRM shows that one monetary DSGE can produce strong sectoral heterogeneity
   with little aggregate-model difference, but fails important fit and
   identification checks.
3. Nakamura--Steinsson shows that price-setting regime, the rigidity
   distribution, and intermediate inputs alter both magnitudes and sectoral
   signs; mean-frequency representative sectors are weak comparators.
4. Barsky--House--Kimball supplies a sign veto: a standard sticky-price account
   can predict contraction in flexible-price durables, so a positive durable
   response requires additional real or nominal margins.
5. Pasten--Schoenle--Weber shows that rigidity and network position interact even
   for real sectoral shocks, preventing a universal rigidity ranking.
6. Rubbo turns the network into sectoral Phillips curves and a policy target;
   network position changes which inflation gaps matter, not only output
   propagation.
7. Cantelmo--Melina makes factor mobility part of the estimand: asymmetric shocks
   create relative-wage and relative-price pressure that an aggregate shock may
   hide.
8. Baqaee--Farhi shows that quantity declines alone cannot classify supply and
   demand; price direction, slack, and network-adjusted factor exposure are
   needed under an explicit equilibrium contract.

### Argument necessity chain

The chapter moves by unresolved questions, not by paper:

```text
heterogeneous responses are visible
-> common movement does not identify shock or mechanism
-> an integrated monetary model supplies candidate mechanisms
-> micro price setting changes their predicted magnitude and sign
-> the durable sign failure exposes missing real adjustment
-> network-rigidity interaction defeats one-dimensional rankings
-> network Phillips curves reveal the policy/equilibrium object
-> labor mobility reveals a second real adjustment margin
-> supply/demand/slack taxonomy defines the empirical discriminator
-> a narrower research program follows
```

### Research-program frontier

The candidate frontier is an identified industry monetary-shock response design
paired with a nested model decomposition:

```text
symmetric one-sector or representative-sector NK
-> heterogeneous nominal rigidity without IO propagation
-> add fixed production and capital-use networks
-> add sectoral labor mobility and durability/adjustment margins
```

The outcome vector must include industry gross output or value added, prices or
inflation, employment/hours or wages, and investment/durable expenditure where
relevant. The chapter must state why current evidence does not yet select the
shock identification, industry universe, benchmark, or estimator.

## Evidence Contract

Primary scientific criterion: the chapter changes the reader's ranking of the
three explanations and derives a narrower discriminating research frontier.

Primary reader criterion: the seven reader-contract questions can be answered
from the rendered chapter without opening the dossier or internal notes.

Integrity vetoes:

- a source claim lacks an inspected technical anchor;
- a source result, local synthesis, and open question are not distinguished;
- equations silently mix source notation or supplier/user orientation;
- a monetary result is inferred from a productivity-shock exercise without a
  stated transfer boundary;
- a working-paper result is presented as checked final-publication evidence;
- compilation, page count, citations, or equation count are used as the pass;
- content is made readable by deleting the dossier or replacing its evidence
  function;
- the chapter is organized as eight paper summaries;
- new governance, controller, runtime, skill, schema, or milestone work appears.

Explanatory diagnostics only: surface-audit counts, page count, LaTeX warnings,
number of equations, and number of sources.

Nonclaims: scientific correctness, identified causal ranking, novelty, benchmark
selection, model readiness, estimation readiness, and AI Junior PI product
success.

## Skeptical Plan Review

### Wrong baseline

The baseline is the full evidence-rich dossier, not the short 21-page synthesis.
The pilot must preserve the dossier and demonstrate a different authoring law,
not win by compression.

### Proxy promotion

A clean PDF and complete source coverage cannot pass. The actual pass object is
the reader's reconstruction of the puzzle, mechanism updates, discriminating
evidence, and research frontier.

### Hidden assumptions

- The eight sources are not treated as commensurate: shock, sector, frequency,
  pricing regime, welfare, and data objects remain explicit.
- Mechanisms are allowed to interact. The decomposition is a nested empirical
  program, not a claim of structural orthogonality.
- Existing technical notes are working evidence; central displayed equations
  are checked against primary PDFs before use.
- A readable standalone chapter is not the completed literature survey.

### Stale context

The live no-build gate remains binding. No DSGE/Dynare model, calibration,
simulation, estimation, or benchmark selection is authorized.

### Environment mismatch

The artifact is standalone LaTeX compiled with the repository's available TeX
toolchain. No MathDevMCP audit is required unless a central local derivation is
introduced; source equations and clearly labeled cross-paper synthesis are the
current need.

### Misleading-success premortem

The chapter could look coherent while merely hiding source differences. It
could also become a polished overview with no testable research consequence.
The earliest diagnostics are: remove each source from the argument and ask what
belief update disappears; inspect every displayed equation for source and role;
and answer the cold-reader questions from the PDF alone.

### Review verdict

`PASS_FOR_EXECUTION` because the plan produces one scientific, reader-facing
artifact; preserves the full dossier; uses a fixed technically read source set;
requires body-level synthesis; and prohibits all new governance/product
machinery. Failure closes as a failed authoring hypothesis, not as authority for
another rule or schema.

## Execution

1. Preserve hashes and rendered baseline evidence for the full dossier.
2. Check the central equations and claims against the eight primary PDFs.
3. Write a standalone LaTeX chapter from the argument necessity chain.
4. Compile and inspect the rendered PDF, including first page, equation pages,
   synthesis table, research frontier, and references.
5. Run deterministic typo/reference/interface checks.
6. Answer the seven cold-reader questions using only extracted/rendered chapter
   content; repair the TeX where an answer is missing or source boundaries blur.
7. Write one concise consolidated result recording scientific delta, reader
   delta, integrity status, remaining uncertainty, and the next PI decision.

## Artifacts

Reader-facing deliverable:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_mechanism_argument_pilot.tex`

Compiled deliverable:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_mechanism_argument_pilot.pdf`

Consolidated result:

`docs/AIpostdoc/results/industry_dsge_manual_epistemic_authoring_pilot_result_2026_07_18.md`
