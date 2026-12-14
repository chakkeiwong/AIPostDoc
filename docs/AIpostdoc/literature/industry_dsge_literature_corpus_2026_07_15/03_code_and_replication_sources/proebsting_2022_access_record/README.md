# Proebsting (2022) Access And Technical-Reading Boundary

Date checked: 2026-07-18

Status: `EXACT_IDENTITY_CONFIRMED_ACCEPTED_MANUSCRIPT_ENDPOINT_BLOCKED_NOT_TECHNICALLY_READ`

## Exact Source

- Christian Proebsting, "Market Segmentation and Spending Multipliers,"
  *Journal of Monetary Economics* 128 (2022), 1-19.
- Correct DOI: `10.1016/j.jmoneco.2022.02.008`.
- PII: `S0304393222000253`.
- KU Leuven repository handle: `20.500.12942/710953`.
- Accepted-version endpoint:
  `https://lirias.kuleuven.be/bitstream/20.500.12942/710953/2/JME.pdf`.

The initially conjectured DOI ending in `.003` resolves to a different paper
on central-bank communication and is rejected. Crossref, OpenAlex, RePEc, and
Semantic Scholar agree on the identity above.

## Bounded Retrieval Record

| Route | Result | Evidence boundary |
| --- | --- | --- |
| Crossref DOI API | exact author, title, journal, volume, pages, PII, and 60-reference record returned | identity and bibliography metadata only |
| OpenAlex work `W4214615954` | lists the final DOI and a KU Leuven accepted-version repository location | reports no stored full text and no open-access PDF |
| KU Leuven Lirias accepted-version endpoint | repeated `curl` retrievals, including a trusted/elevated attempt, failed during TLS negotiation with `unexpected eof while reading` | a manuscript endpoint exists, but no manuscript bytes were obtained |
| Handle API | resolves `20.500.12942/710953` to the Lirias repository record | repository identity only |
| RePEc/EconPapers and registered-author record | final bibliographic record and abstract exposed; no linked working-paper predecessor or code package found | abstract/metadata only |
| Semantic Scholar | exact DOI record returned with an empty open-access-PDF URL | metadata only |
| OpenAIRE | exact DOI record classified closed access with no repository full text | metadata only |
| Author Google Sites homepage/research routes | no tractable manuscript or code link returned in the checked noninteractive requests | route-specific absence, not proof of no author copy |
| EPFL Infoscience, CORE, DataCite, and BASE routes | EPFL and CORE rate-limited; DataCite returned no record; BASE denied the querying IP | no technical evidence obtained |

API responses were inspected in-session but were not persisted as authoritative
source files. This access record is the durable evidence artifact; its SHA-256
is recorded in the corpus manifest after creation. No empty response or failed
download is treated as a paper copy.

## What The Accessible Abstract Says

The RePEc abstract says that sluggish sector switching combined with
government demand concentrated in a few sectors limits production spillovers
to other sectors and raises spending multipliers. It reports a 404-sector U.S.
calibration and says observed relative-price movements are consistent with the
mechanism. These are abstract-level source claims only.

They do not establish the model primitives, timing, equilibrium equations,
calibration construction, counterfactual design, empirical specification,
appendix results, or code alignment. They are therefore not used as technical
evidence and do not receive a PI-style reading note or a completed source
section in the canonical dossier.

## Candidate 1 Consequence

This paper is a direct novelty warning for the labor-market-segmentation and
government-demand-composition margin. Candidate 1 must not claim that combining
sectoral labor immobility with concentrated public demand is new. The access
blocker prevents a source-grounded assessment of whether Proebsting already
runs the exact common-treatment price-wage-quantity comparison needed for the
granular recipient/upstream/downstream response vector.

The blocker does not invalidate Candidate 1's first discriminating stage:

- Barattieri--Cacciatore--Traum supplies the granular directional response
  target;
- Bouakez--Rachedi--Santoro (2025) makes relative-price adjustment a necessary
  early screen;
- *Big G* makes public-demand composition and relative nominal rigidity an
  early comparator while failing to isolate labor segmentation;
- Cantelmo--Melina supplies a technically read labor-mobility mechanism; and
- public employment, wage, PPI, industrial-production, procurement, and
  input-output sources can test the joint observable vector before a structural
  labor-segmentation novelty claim is made.

If Candidate 1 is selected, obtaining and technically reading Proebsting is a
required L5 novelty/benchmark obligation before any claim that labor
segmentation is a project contribution. It is not a prerequisite for the PI to
choose the broader treatment-reconciliation question.

## Nonclaims

- The paper was not technically read.
- No equation, proposition, calibration, empirical estimate, appendix result,
  or code property is attributed to it.
- No public or private code absence is claimed.
- No equivalence with Cantelmo--Melina, *Big G*, BRS25, or the proposed
  Candidate 1 treatment is claimed.
- The access failure does not establish that the host or manuscript is
  generally unavailable.
- No source code or model was executed.
