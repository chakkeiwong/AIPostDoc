# Literature Foundation Corpus Gate Template

Target class: `literature_foundation_corpus_gate_review`

Verdict:

```text
PASS | BLOCK
```

## Corpus Directory

```text
docs/AIpostdoc/literature/<case_or_paper>_foundation_corpus_<date>/
```

Required layout:

```text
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

## Manifest Row Requirements

Every source row must include:

```text
source_id
title
authors
year
doi_or_url
local_path_or_stable_access_record
sha256_or_access_hash_status
source_role
cited_by_source_ids
cites_source_ids_when_relevant
technical_sections_required
appendices_required
reading_status
reading_note_path
equation_inventory_path
code_or_replication_status
foundation_relevance
exclusion_or_blocker_if_not_used
```

## Citation Closure

Required closure:

```text
depth 0: seed project paper or project corpus
depth 1: all technically relevant foundation, solution-method, policy-mechanism, and code papers
depth 2: only papers needed for imported equations, primitives, solution methods, OBC/ZLB/QE
         mechanisms, estimation/inference blocks, or executable baseline code
```

Every skipped cited source needs one row-level reason:

```text
irrelevant_after_technical_triage
duplicate_or_superseded
background_only_not_model_bearing
unavailable_with_access_attempt_record
permission_blocked
deferred_not_needed_for_current_foundation
```

## Blocking Labels

```text
paper_repository_missing
citation_closure_missing
source_registry_substituted_for_literature_review
```

The source registry is non-authoritative if this gate is missing or blocked.
