# Scholarly Writing Failure Audit Corpus

Date: 2026-07-18
Purpose: bounded theory and access support for the repository-wide scholarly-writing failure audit.

This directory is not a literature survey and does not certify a writing method. It preserves the
small external source set used to challenge the historical diagnosis.

## Sources

| ID | Source | Local artifact | What was inspected | Boundary |
| --- | --- | --- | --- | --- |
| WATSON2002 | Webster & Watson, ``Analyzing the Past to Prepare for the Future: Writing a Literature Review,'' MIS Quarterly 26(2), 2002, DOI `10.2307/4132319` | `sources/webster_watson_alt.pdf` | Rendered pages 1--3 of an 11-page scan; the opening explicitly contrasts mind-numbing citation lists with coherent conceptual structures and asks reviews to hook the reader early and state contributions | Image-only scan; no OCR/full-text technical reading claimed |
| GOPEN1990 | Gopen & Swan, ``The Science of Scientific Writing,'' American Scientist, 1990; stable page `https://www.americanscientist.org/blog/the-long-view/the-science-of-scientific-writing` | `sources/gopen_swan_page.html` | Full accessible HTML article, including reader expectations, context/new information, logical gaps, action verbs, and the warning that prose structure exposes or hides conceptual gaps | General scientific-writing article, not a literature-review evaluation or repository-specific proof |
| FLOWER_HAYES1981 | Flower & Hayes, ``A Cognitive Process Theory of Writing,'' DOI `10.58680/ccc198115885` | `sources/writing_openalex_0.json` | Crossref/OpenAlex metadata and abstract/access status | Publisher PDF endpoint returned HTML; no technical full-text claims |
| BOOTE_BEILE2005 | Boote & Beile, ``Scholars Before Researchers,'' DOI `10.3102/0013189X034006003` | `sources/writing_openalex_2.json` | Crossref/OpenAlex metadata and abstract, which explicitly describes literature review as an integrative scholarly activity | Publisher PDF endpoint returned HTTP 403; no full-text technical claims |
| KINTSCH_VANDIJK1978 | Kintsch & van Dijk, ``Toward a model of text comprehension and production,'' DOI `10.1037/0033-295X.85.5.363` | `sources/writing_openalex_3.json` | OpenAlex metadata and abstract: local/global semantic structure, macrostructure, and working-memory constraints | Abstract/metadata only; no full-text technical claims |

## Retrieval Manifest

| Source | URL or identifier | Retrieved | Hash |
| --- | --- | --- | --- |
| WATSON2002 | `https://www.cin.ufpe.br/~in1002/leituras/WritingLiterature%20review.pdf` | 2026-07-18 | `08c42dd7e8c41e93b0abff088010a5dc8b4df24e410e141041d5b46676907676` |
| GOPEN1990 | `https://www.americanscientist.org/blog/the-long-view/the-science-of-scientific-writing` | 2026-07-18 | `8e795778a8581b7e22a750fa9d3aeeab346b4c0b100cf39d209f2a69f94e4315` |
| FLOWER_HAYES1981 | `https://api.openalex.org/works/https://doi.org/10.58680/ccc198115885` | 2026-07-18 | `13d3445a91fb9cc117aacc1b0fb1bea3ac0a11812449de7da901f25a73276150` |
| BOOTE_BEILE2005 | `https://api.openalex.org/works/https://doi.org/10.3102/0013189X034006003` | 2026-07-18 | `ab8ae60d4f3af2d6357a6bede8a467d692b1f0e648d849fc57305845e0822d80` |
| KINTSCH_VANDIJK1978 | `https://api.openalex.org/works/https://doi.org/10.1037/0033-295X.85.5.363` | 2026-07-18 | `4a1d5581bf0103c4c461a1d450d72b0205c801fba02916b82ce3d45a1a169f45` |

