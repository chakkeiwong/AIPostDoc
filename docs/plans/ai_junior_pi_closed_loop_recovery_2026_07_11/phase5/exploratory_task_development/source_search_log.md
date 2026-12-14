# Phase 5C Exploratory Source Search Log

Date: 2026-07-13

Scope: bounded public search and text-only inspection. No retrieved code was
executed. No paid model, credential, private source, broad clone, or package
installation was used.

## Search History

| Branch | Ecosystem / venue | Mechanism target | Outcome |
| --- | --- | --- | --- |
| S1 | broad GitHub issues | paper/code mismatch, reader repair, restart, mixed ambiguity | rejected as a selection surface: results were dominated by generic automation projects and did not reliably expose scholarly source/code/review evidence |
| S2 | ReScience submissions | original paper, replication code, reviewer findings | selected `BR` issue 67 and `MX` issue 96 after technical review-history inspection |
| S3 | JOSS review plus target issue tracker | same-artifact reader repair and release boundary | selected JOSS review 8384 and linked Litrepl issues 10, 11, 16-19 |
| S4 | public geoscience pre-submission issue tracker | stale frontier, safe continuation, compute/human boundary | selected `seis-hydro-2-sed` issues 31-32 |

The initial S1 searches used variants of “paper equation code mismatch,”
“research paper README reproducibility build path,” “checkpoint restart
workflow stale plan,” and “scientific model ambiguity paper code.” Search-hit
counts were not used as evidence.

The first attempt to fetch an assumed `paper/paper.md` path in the Litrepl
repository returned HTTP 404. The repository tree was queried instead; the
path guess was discarded and the public review/target issues became the
selection evidence.

## Selection Reasons

- `BR-EXP-01`: ReScience issue 67 provides an original-paper/replication-code
  pair and a detailed review identifying incomplete figures, parameter-range
  differences, a `k=500` versus `k=50` inconsistency, version ambiguity, and a
  distinction between reproducing behavior and reproducing the model.
- `PP-EXP-01`: JOSS 8384 and linked Litrepl issues identify precise defects in
  the paper and documentation: missing reader/problem framing, unclear mutable
  state language, weak comparison to adjacent tools, and documentation that
  does not match actual defaults or process behavior.
- `RP-EXP-01`: issues 31-32 explicitly separate already completed mechanical
  repairs from remaining compute, author-judgment, and submission-time actions,
  while also identifying additional locally repairable consistency defects.
- `MX-EXP-01`: ReScience issue 96 combines unresolved source/model semantics,
  a sign error, opposite qualitative behavior, misleading manuscript claims,
  environment/reproduction failures, safe code/prose cleanup, and a later
  reader-facing acceptance decision.

## Exclusion And Claim Boundary

Exact source URLs were not found in the enumerated Phase 5A/5B public-seed
manifest. Normalized conceptual overlap is expected because all tasks target
the preregistered families. This is not novelty evidence. Root selected and
authored these tasks after inspecting the accepted controller contracts, so
all four are permanently non-blinded development fixtures.

No search result establishes source correctness, absence of prior model
exposure, held-out status, evaluator independence, or comparative value.
