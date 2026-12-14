# Learner Reconstruction Notes For Chapter 1

Date: 2026-06-03

Micro-step:

```text
MS00D2_BGS_CANONICAL_GK2013_STUDY_COPY
```

## Authority Boundary

These notes are a learner's reconstruction plan for a future reader-facing Chapter 1. They are not
Chapter 1, not thesis progress, and not a Snapshot authorization artifact. They say how the next
writing step should use the study-copy layer.

## Common-Sense Thesis For Chapter 1

Chapter 1 should make one idea clear before doing anything BGS-specific:

```text
QE is non-neutral in the GK2013 benchmark only because private arbitrage is limited.
Banks have limited balance-sheet capacity because their deposit funding is constrained by
banker moral hazard. Households may also have limited direct arbitrage because of transaction
costs. Central-bank purchases matter when these private arbitrage limits bind.
```

Everything else in the chapter should support that idea.

## Recommended Chapter 1 Structure

| chapter section | source sequence | writing instruction |
| --- | --- | --- |
| Why the benchmark is GK2013 | `CSC-GK2013-001` to `CSC-GK2013-016` | State that BGS extends GK/SW, but the reader first needs the canonical two-asset LSAP model. |
| Household pricing kernel | `CSC-GK2013-001` | Derive the safe Euler/SDF in ordinary language; say this is the no-friction benchmark for spreads. |
| Two asset returns | `CSC-GK2013-002` | Define private securities and long bonds before showing any bank constraint. |
| Bank balance sheet and net worth | `CSC-GK2013-003` | Slow down on timing: assets held yesterday create net worth today. |
| Banker value and incentive constraint | `CSC-GK2013-004` | Explain exit/survival/franchise value, then depositor participation. |
| Bank SDF and spreads | `CSC-GK2013-005` to `CSC-GK2013-006` | Show why the bank prices assets with an augmented SDF and why spreads contain `\lambda/(1+\lambda)`. |
| Aggregate capacity | `CSC-GK2013-007` | Show individual-to-aggregate movement and why net worth is aggregate capacity. |
| Central-bank purchases | `CSC-GK2013-008` to `CSC-GK2013-009` | Derive the purchase-effect inequality by substitution, then discuss private-security versus bond purchases. |
| Household direct holdings | `CSC-GK2013-010` to `CSC-GK2013-011` | Explain `\kappa` as the household-arbitrage limit; do not claim QE is always powerful. |
| DSGE closure | `CSC-GK2013-012` to `CSC-GK2013-016` | Keep the macro closure sufficient but not encyclopedic; highlight the transmission from spreads to investment/output/policy. |
| Bridge to BGS | `CSC-BGS-EXT-001`; `CSC-CODE-001` | Only after GK2013 is understood, map BGS as SW/GK/ZLB/liquidity/observable extension with no-run code boundary. |

## What To Copy

Copy, with citation and clean notation:

| source element | copy policy |
| --- | --- |
| equation order | Follow GK2013 order by default. |
| notation | Borrow GK2013 notation by default. |
| core displayed equations | Reproduce source-grounded equations with normal citations and labels. |
| compact derivation steps | Expand them in original prose, not by quoting source prose. |
| typo fixes | Use clean corrected notation with log reference where needed. |

Do not copy source prose verbatim except for short attributed quotations within normal scholarly
limits. The intended voice is: "I am reconstructing this canonical model for a reader," not "I am
paraphrasing a paper section mechanically."

## Places Where Chapter 1 Should Be More Helpful Than The Paper

| paper compression | Chapter 1 expansion |
| --- | --- |
| Banker value appears quickly before the incentive constraint. | Explain why retained earnings and survival probabilities create franchise value. |
| The denominator `1+\lambda_t` appears in spread FOCs. | Give an intuitive Lagrangian/marginal-funding explanation; cite eqs. (12)-(13). |
| `\Omega_t` is introduced as a shadow value. | Explain exit value one versus continuation value above one. |
| The leverage restriction is written compactly. | State binding/slack cases and the meaning of adjusted assets. |
| The QE inequality is a short substitution. | Show the substitution from `S^p=S-S^g` and `B^p=B-B^g` into aggregate bank capacity. |
| Household direct holdings are introduced later. | Explain why the earlier model is a limiting case and why household arbitrage can undo QE. |
| Closure equations are listed quickly. | Summarize how capital, Calvo pricing, policy, and resource constraints turn the banking channel into a DSGE. |

## Reader-Facing Rules

| rule | required behavior |
| --- | --- |
| citations | Use normal citations such as GK2013 eq. (10), not raw audit IDs in the body. |
| equation labels | Use readable LaTeX labels; keep raw audit metadata in comments/sidecars if needed. |
| notation | Use the canonical notation map unless a local deviation improves readability and is explained. |
| derivation | Make each displayed equation either a source equation, a named transformation, or a needed bridge. |
| code | State no direct GK2013 code is locally available; BGS YAML is extension/static alignment. |
| thesis progress | Do not claim until the actual Chapter 1 body changes and rendered output are inspected. |

## Open Questions For Later Writing

| question | current status | next handling |
| --- | --- | --- |
| Should Chapter 1 include every GK2013 closure equation? | Not necessarily; it should include enough closure to make the banking channel DSGE-complete. | Use closure section with selected displayed equations and source references. |
| Should Chapter 1 use `\phi` or `\varphi` for LSAP shares? | Study-copy logs likely source/extraction ambiguity. | Use distinct notation and explain if deviating from source glyphs. |
| Should the BGS extension map be in Chapter 1 or Chapter 2? | Chapter 1 should include a short bridge only. | Keep detailed BGS empirical/ZLB mapping for later extension chapter or appendix. |
| Is executable validation needed before final thesis claim? | Yes for stronger claims, but not authorized here. | Create later permission-gated executable/no-run plan. |

## Learner Verdict

```text
learner_reconstruction_notes_ready_to_feed_MS08_chapter1_polished_annotated_GK2013_reconstruction
```
