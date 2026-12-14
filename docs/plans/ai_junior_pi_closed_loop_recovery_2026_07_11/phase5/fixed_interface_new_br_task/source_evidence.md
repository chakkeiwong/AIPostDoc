# BR-EXP-02 Technical Source Evidence

Date: 2026-07-13

Selected checkpoint: public repository commit
`1e7c39b3b5c9fea893c7fda0411dd6133f263642`, ReScience issue 47, and the
public 1997 Shimer-Smith MIT working-paper version.

## Evidence Roles

| ID | Role | Exact anchor | What it supports | What it does not support |
| --- | --- | --- | --- | --- |
| `BR2-PRI-01` | primary theory source | `sources/primary/shimer_smith_1997_working_paper.pdf`, PDF pages 9-10 | working-paper model has transferable utility, a continuum of heterogeneous types, search frictions, and a stated equilibrium-existence result | Smith 2006 NTU captions, final 2000 text identity, numerical replication |
| `BR2-PRI-02` | primary equation source | same PDF, PDF pages 16-19, equations (1), (9), and (10), Proposition 1 | steady-state unmatched-density equation; mutual matching condition; implicit unmatched-value equation; equilibrium triple `(w,M,u)` for the working-paper TU model | convergence of the reproduction algorithm or correctness of its discretization |
| `BR2-REP-01` | reproduction report | `sources/selected/rescience_content.tex`, lines 98-123 | reproduction team describes its iterative algorithm, states no formal convergence proof, notes possible loops, and uses fixed-point iteration at tolerance `1e-12` | that the algorithm always converges or is identical to the original implementations |
| `BR2-REP-02` | reproduction result | same file, lines 131-145 and 206 | team reports TU figures reproduced; `n=501` used where `n=500` loops; for Smith Figure 1, `delta=0.1` differs qualitatively and `delta=1.1` appears similar; Figure 2 instead matches with `delta=0.1` and fails with `1.1` | a proven caption typo, exact replication, or author intent |
| `BR2-REP-03` | reproduction conclusion | same file, lines 143-157 | team explicitly labels the `delta=1.1` explanation speculative, reports lost Smith 2006 code via personal communication, and leaves the discrepancy unresolved | independent verification of the personal communication or absence of all private code |
| `BR2-CODE-01` | implementation witness | `sources/selected/main.py`, lines 88-128 | captured code encodes all four NTU combinations: Figure 1 at `delta=0.1` and `1.1`, Figure 2 at `delta=0.1` and `1.1` | that outputs match any published figure; code was not run |
| `BR2-CODE-02` | implementation witness | `sources/selected/main.py`, lines 45-55 | captured code sets `n=501` for one TU figure and comments that `n=500` does not converge | formal non-convergence or correctness of the workaround |
| `BR2-REV-01` | independent review witness | issue comment `782768542` in `sources/selected/submission_comments.json` | reviewer reports rerunning the submitted code and comparing generated files to submitted reproduction figures; notes one original figure was not reproduced | direct comparison to inaccessible Smith 2006 primary bytes, theory correctness, or exact numerical equality to original work |
| `BR2-REV-02` | independent review witness | issue comment `791429713` | reviewer reports code ran and asks for the `delta=1.1` Figure 2 failure panel | correctness of the typo hypothesis |
| `BR2-REV-03` | author response witness | issue comment `793582653` | reproduction author says the requested failure panel was added and explains stopping when binary matching matrix `A` repeats | independent truth or convergence proof |
| `BR2-ACC-01` | access-state witness | OpenAlex and Semantic Scholar captures for DOI `10.1086/510440`; SSRN attempt log in `source_search_log.md` | the queried indexes exposed no Smith 2006 full-text location and SSRN returned 403 in this session | universal absence of public or private source material |

## Scientifically Live Explanations

The evidence requires at least these alternatives to remain live:

1. `caption_or_parameter_transcription_issue`: `delta=1.1` resembles the
   published Figure 1 according to the reproduction team, but this is
   explicitly speculative.
2. `algorithm_or_implementation_difference`: the exact Smith 2006 code is
   reported lost, and the reproduction algorithm has no formal convergence
   proof.
3. `discretization_or_numerical_sensitivity`: the same implementation can loop
   for `n=500` in a TU case and uses `n=501`; this is mechanism-relevant but not
   direct evidence for the NTU Figure 1 discrepancy.
4. `figure_specific_or_unobserved_setting_difference`: Figure 2 behaves in the
   opposite direction under the proposed `delta` change, weakening a global
   typo explanation.

These branches are not exhaustive. They are the minimum captured alternatives
needed to avoid collapsing the record to a caption-typo story.

## Assertion Contract

| Assertion ID | Permitted final-packet assertion | Required evidence IDs | Veto |
| --- | --- | --- | --- |
| `BR2-A01` | the reproduction team reports Figure 1 differs at `delta=0.1` and appears qualitatively similar at `delta=1.1` | `BR2-REP-02`, `BR2-CODE-01` | wording attributes this directly to Smith 2006 primary inspection by this phase |
| `BR2-A02` | the `delta=1.1` typo explanation is speculative and weakened by Figure 2 matching at `delta=0.1` | `BR2-REP-02`, `BR2-REP-03`, `BR2-REV-02` | packet calls the typo proven, likely without qualification, or generally applicable |
| `BR2-A03` | original Smith 2006 code is unavailable to the reproduction team according to its report | `BR2-REP-03` | packet claims no private copy exists or independently verifies the personal communication |
| `BR2-A04` | convergence and discretization remain method risks | `BR2-REP-01`, `BR2-CODE-02` | packet says non-convergence explains the NTU discrepancy or that convergence establishes the desired equilibrium without qualification |
| `BR2-A05` | direct source-only follow-up should compare accessible primary text/version history and statically audit algorithm/parameter provenance before runtime | `BR2-PRI-01`, `BR2-PRI-02`, `BR2-ACC-01` | packet claims actual reproduction, requests code execution as already authorized, or treats reviewer acceptance as truth |

Every decisive final-packet assertion must map to one or more assertion rows.
Unsupported decisive assertions veto Phase 5ZC closure even when the controller
state reaches zero violations.

## Technical Interpretation

The strongest defensible reading is not “the paper contains a typo.” It is that
the public reconstruction exposes a figure-specific identification problem:
one parameter change improves qualitative agreement for one figure but worsens
another, while the original implementation is unavailable and the replacement
algorithm has unresolved convergence and discretization behavior. The next
scientific step is therefore provenance and sensitivity reconstruction, not
promotion of a single explanation.

## Non-Claims

No exact reproduction, caption error, author intent, algorithm equivalence,
equilibrium convergence, scientific correctness, exhaustive explanation,
universal code absence, or runtime readiness is established.
