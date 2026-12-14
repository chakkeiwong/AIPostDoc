# Corpus Permission And Scope

Date: 2026-05-28
Status: `permission_required_before_downloads`

## Purpose

The patched Step 0 controller requires a durable literature/foundation corpus before source
registry, foundation prose, or thesis synthesis. This file defines the bounded corpus download or
stable-access scope needed to execute MS00A for the BGS benchmark lane.

No downloads were performed in this experiment.

## Existing Local Seed Witnesses

| source_id | local artifact | current role | SHA256 / stable record |
| --- | --- | --- | --- |
| `BGS_PRIMARY_PAPER` | `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf` | seed paper for BGS benchmark lane | `5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5` |
| `BGS_PRIMARY_TEXT_EXTRACT` | `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt` | text extraction witness | `fe9c1389d39d84e2c738d3a23dfa76c98478dc901d9544c9b311177dfd45aeda` |
| `BGS_MODEL_YAML` | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | model/code witness | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| `BGS_EST_DATA` | `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv` | estimation data witness | `bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346` |
| `BGS_SOURCE_MANIFEST` | `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md` | old durable witness manifest | stable local record; not Step 0 corpus |

These files can seed the corpus. They do not satisfy citation closure, PI reading notes, foundation
comparison, derivation, or executable alignment.

## Proposed Corpus Layout After Permission

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
  README.md
  corpus_manifest.jsonl
  citation_graph.md
  00_seed_papers/
  01_primary_foundation_candidates/
  02_citation_closure/
  03_code_and_replication_sources/
  04_text_extracts/
  05_pi_reading_notes/
  06_equation_inventory/
  07_derivation_notes/
  08_foundation_model/
  09_reviews/
```

## Proposed Seed And Foundation Download/Registration List

Sizes are unknown until headers or stable landing pages are checked. The initial action after
permission should first collect stable metadata and sizes, then download only tractable public PDFs
or record access blockers.

| priority | item | reason | proposed source strategy | size |
| --- | --- | --- | --- | --- |
| 0 | Boehl, Goy, Strobel, "A Structural Investigation of Quantitative Easing" | BGS benchmark seed paper | already local PDF; copy/register into Step 0 corpus | 8.9M local |
| 0 | BGS replication/model sources | BGS code/replication witness | already local YAML/data/readme; register existing sources and stable GitHub metadata | local files |
| 1 | Smets and Wouters (2007), "Shocks and Frictions in US Business Cycles" | medium-scale DSGE foundation cited by BGS | public journal/NBER/author PDF or stable bibliographic record if PDF access blocked | unknown |
| 1 | Gertler and Karadi (2011), "A Model of Unconventional Monetary Policy" | financial intermediary/QE foundation | public journal/author/NBER PDF or stable access record | unknown |
| 1 | Gertler and Karadi (2013), "QE 1 vs. 2 vs. 3..." | BGS cites as closest QE/financial model family | public journal/author/stable record | unknown |
| 1 | Guerrieri and Iacoviello (2015), OccBin paper | OBC/ZLB solution method comparator | public journal/author/Federal Reserve PDF or stable record | unknown |
| 1 | Boehl and Strobel (2020), "US business cycle dynamics at the zero lower bound" | nonlinear Bayesian/ZLB method cited by BGS | author/public PDF or stable record | unknown |
| 1 | Boehl (2021) method paper/source cited by BGS | BGS solution method | author/public PDF or stable record | unknown |
| 2 | Christiano, Eichenbaum, and Evans (2005), nominal rigidities | SW-style nominal rigidity foundation cited by BGS | journal/NBER/author PDF or stable record | unknown |
| 2 | Bernanke, Gertler, and Gilchrist (1999), financial accelerator | financial friction background cited by BGS | handbook/stable record or public preprint | unknown |
| 2 | Curdia and Woodford (2010), credit spreads and monetary policy | credit/QE/ZLB comparator | journal/author PDF or stable record | unknown |
| 2 | Del Negro, Eggertsson, Ferrero, and Kiyotaki (2017/2020), Great Escape | ZLB/GK-related comparator cited by BGS | public PDF or stable record | unknown |
| 2 | Chen, Curdia, and Ferrero (2012), macroeconomic effects of large-scale asset purchases | QE comparator cited by BGS | public PDF or stable record | unknown |
| 2 | Carlstrom, Fuerst, and Paustian (2017), target inflation and QE at ZLB | QE/ZLB comparator cited by BGS | public PDF or stable record | unknown |
| 2 | Sims and Wu (2021), QE policy rule comparator | QE rule extension referenced by BGS appendix | public PDF or stable record | unknown |
| 2 | Woodford (1998), public debt and price level | long bond/coupon-bond construction cited by BGS | stable record or public copy if available | unknown |
| 2 | Dynare/OccBin example `.mod` files for canonical ZLB/OBC models | executable alignment comparator | official Dynare/author examples if public; stable access if not | unknown |

## Bounded Citation-Closure Rule

After permission, use this closure rule:

- depth 0: BGS primary paper plus replication/code source witnesses;
- depth 1: papers BGS explicitly cites for model spine, solution/inference method, ZLB/OBC, QE,
  financial intermediaries, nominal rigidities, and bond/QE implementation;
- depth 2: only papers repeatedly cited by depth-1 candidates as necessary for primitives,
  derivations, or executable baseline code;
- cap: stop at 20-30 total papers unless the PI expands scope;
- every skipped citation gets a row-level reason: out of scope, not foundation-critical,
  duplicate lineage, inaccessible, or deferred.

## Permission Request

Please authorize the next execution step to fetch public/stable metadata and download or register
the bounded Step 0 corpus above into:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

The allowed work would be limited to public paper/source retrieval, stable metadata capture,
hashing, text extraction, citation-graph construction, and PI-reading-note scaffolding. It would
not run pydsge, MCMC, HMC, posterior, long likelihood jobs, installs, clones, commits, pushes,
Snapshot 08, or thesis prose.
