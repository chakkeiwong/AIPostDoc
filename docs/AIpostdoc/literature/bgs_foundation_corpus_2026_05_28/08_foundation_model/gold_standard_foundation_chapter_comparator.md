# Gold-Standard Foundation Chapter Comparator

Date: 2026-06-01
Micro-step: `MS08A_GOLD_STANDARD_COMPARATOR_BEFORE_FOUNDATION_EXPOSITION`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

This comparator is a pre-prose substrate artifact. It does not certify MS08 reader-facing prose,
human-readable foundation exposition, foundation prose, literature review, thesis progress,
Snapshot 08, executable validation, benchmark completion, or product capability. It may only
unblock drafting of MS08 if accepted by comparator review.

## Metadata

| Field | Value |
| --- | --- |
| Project | BGS foundation corpus |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Comparator source path/citation | Gertler and Karadi (2013), "QE 1 vs. 2 vs. 3...", Sections 2-3; local PDF `01_primary_foundation_candidates/gertler_karadi_2013_qe_1_2_3.pdf`; extract `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt` |
| Why this is a valid named external comparator | It is the selected primary foundation, has accepted PI-style technical reading, and demonstrates the target exposition pattern: motivate LSAPs, introduce agents and frictions, build equations block by block, explain the mechanism around binding constraints, and close the DSGE environment. |
| Review artifact | `09_reviews/gold_standard_comparator_review.md` |
| Review target | `bgs_ms08_gold_standard_comparator_review` |

## Comparator Source Evidence

| comparator section | source evidence | exposition standard extracted |
| --- | --- | --- |
| Motivation and model setup | GK2013 lines 297-326 in PI note: NK model with banks, agency frictions, asset purchases, habit, investment adjustment | Start by explaining why LSAPs need a model with constrained intermediaries; do not begin with raw equations. |
| Household block | GK2013 eqs. (1)-(4), extract lines 343-439 | Introduce agents, timing, and SDF before bank pricing equations. |
| Bank assets and balance sheet | GK2013 eqs. (5)-(8), extract lines 441-518 | Define private-security and bond returns before the bank constraint. |
| Banker value and incentive constraint | GK2013 eqs. (9)-(10), extract lines 519-573 | Explain retained earnings/franchise value before writing incentive compatibility. |
| Solution and spreads | GK2013 eqs. (11)-(16), extract lines 578-705 | Derive bank-adjusted SDF, spread FOCs, leverage, and Omega as connected mechanism, not isolated anchors. |
| Aggregation | GK2013 eqs. (17)-(18), extract lines 711-744 | Move from bank-level restriction to aggregate balance-sheet capacity and net-worth dynamics. |
| Central-bank asset purchases | GK2013 eqs. (19)-(22), extract lines 754-888 | Explain purchase-effect inequality and asset-type potency with the binding/slack distinction. |
| Household direct holdings | GK2013 eqs. (23)-(25), extract lines 930-1048 | Explain limits to household arbitrage and how they moderate QE potency. |
| DSGE/NK closure | GK2013 eqs. (29)-(45), extract lines 1179-1513 | Close the model with capital, pricing, policy, resource, and market-clearing blocks after the finance mechanism. |

## Comparator Standard For MS08

| dimension | comparator evidence | required quality for MS08 exposition | scoring rule |
| --- | --- | --- | --- |
| reader-facing motivation | GK2013 motivates LSAPs before equations | MS08 must explain why constrained banks are needed for QE non-neutrality before algebra | PASS if first substantive section explains the economic question in reader-facing language |
| block ordering | GK2013 moves household -> banks -> solution -> aggregation -> policy -> closure | MS08 must preserve this sequence unless it explicitly explains a pedagogical reordering | PASS if model blocks appear in coherent dependency order |
| citation density | GK2013 equations/sections are named throughout the substrate | MS08 must cite GK2013 visibly near model blocks and cite BGS/SW only as extension/backbone | PASS if nontrivial displayed equations or equation clusters have adjacent visible source references |
| derivation density | GK2013 connects equations to mechanism in surrounding text | MS08 must explain each displayed equation's role in the mechanism, not merely list formulas | PASS if every displayed equation cluster has prose interpretation |
| notation introduction | GK2013 introduces symbols in the block where they first matter | MS08 must introduce major symbols before or with first use in ordinary prose | PASS if a reader can follow `Lambda`, `V`, `theta`, `Delta`, `Omega`, `lambda`, `phi`, `N`, `S^g`, `B^g`, and `kappa` without sidecar lookup |
| source-equation traceability | accepted MS04/MS06 rows map equations to GK2013 locations | MS08 must have sidecar linkage for every displayed equation to accepted source-equation and derivation IDs | PASS if sidecar linkage is complete; main prose must not expose raw audit metadata |
| code correspondence | accepted MS02 alignment is static/no-run | MS08 may mention BGS YAML only as static alignment/no-run witness | PASS if no executable validation or pydsge/Dynare/posterior claim appears |
| extension hygiene | GK2013 is primary; SW/BGS/method sources are not the same layer | MS08 must keep GK2013 foundation, SW macro backbone, BGS target extension, and methods distinct | PASS if no composite foundation blur appears |
| anti-registry substitution | GK2013 itself teaches the model rather than presenting only a source list | MS08 must transform accepted source/equation registries into explanation; registry completion cannot substitute for exposition quality | PASS if the reader can understand the mechanism without reading the registries |

## Hard Vetoes

| veto | verdict |
| --- | --- |
| comparator is generic or invented | BLOCKED_BY_NAMED_GK2013_COMPARATOR |
| comparator omits citation/derivation/notation/source/code/motivation standards | BLOCKED_BY_FILLED_STANDARD |
| comparator itself certifies MS08 prose | DENIED |
| comparator itself certifies human-readable foundation exposition | DENIED |
| foundation prose begins before comparator review accepts | DENIED_UNTIL_REVIEW |
| generic textbook prose or source-free paraphrase | DENIED_AS_GENERIC_TEXTBOOK_PROSE_WITHOUT_SOURCE_GROUNDING |
| source registry completion substituted for exposition quality, derivation explanation, or source-grounded writing | DENIED_AS_SOURCE_REGISTRY_SUBSTITUTED_FOR_LITERATURE_REVIEW_OR_FOUNDATION_EXPOSITION |
| BGS/SW/method rows displace GK2013 as primary comparator | DENIED |
| BGS/SW/method sources control comparator ordering, exposition priority, or benchmark tone ahead of GK2013 | DENIED; they may appear only as extension backbone, target extension, or method/no-run boundary material |

## Candidate Comparator Verdict

```text
GOLD_STANDARD_COMPARATOR_READY_FOR_REVIEW
```
