# Snapshot 06 Execution Plan

Date: 2026-05-22

## Skeptical Plan Audit

The main failure risk is repeating Snapshot 03/04 behavior: producing a polished document that does not actually consume the research corpus. The second risk is treating all 406 rows as equal and spending the body budget on low-value administrative artifacts. The plan therefore separates mandatory disposition from thesis authorship: every live artifact gets an individual disposition, but body integration is concentrated on artifacts that can change equations, propositions, tables, or claim status.

The Snapshot 05 denominator is preserved. Snapshot 05 declared 526 relevant files, dispositioned 200, and left 406 live artifacts. Because Snapshot 05 did not preserve an explicit 326-row unprocessed list, Snapshot 06 reconstructs the live backlog as: the 80 Snapshot 05 `defer_blocked` rows plus the next 326 highest-ranked relevant files under the declared corpus roots after removing the 200 Snapshot 05 ledger paths. The ranking rule follows Snapshot 05: SG300 synthesis, SG300 nodes, SG300 candidate models and closeout files, Stopguard150, UCB150, dossiers, proposition packets, candidate mods, then final LaTeX.

## Objective-Output Contract Summary

The contracted output is a thesis-body delta: `thesis_snapshot_06.tex` and compiled PDF that improve Snapshot 05 by integrating the live artifact backlog into reader-facing macro-finance chapters. Ledgers are instruments, not success criteria.

## Backlog Reconstruction

- Snapshot 05 processed: 200 artifacts.
- Snapshot 05 deferred: 80 artifacts.
- Reconstructed unprocessed relevant artifacts: 326 artifacts.
- Snapshot 06 Pass 1 live backlog: 406 artifacts.
- Category distribution: {'cross-cutting': 89, 'data/OBC/likelihood': 92, 'Dynare/mod': 25, 'banking': 45, 'household': 65, 'real side': 78, 'tool design': 12}.

## Candidate Action Tree

| Strategy | Description | contract_satisfaction | expected_body_delta | expected_math_delta | expected_reader_value | integration_feasibility | risk_of_fake_progress | Decision |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A | Process all 406, integrate only 30, leave most deferrals for future. | 0.70 | 0.70 | 0.65 | 0.68 | 0.90 | 0.35 | rejected: too much deferral |
| B | Process all 406, then force deferred artifacts through Pass 2/3 and integrate at least 40 total. | 0.90 | 0.88 | 0.82 | 0.88 | 0.78 | 0.18 | selected |
| C | Ignore ledgers and rewrite narrative chapters directly. | 0.45 | 0.70 | 0.60 | 0.65 | 0.85 | 0.70 | rejected: loses artifact accountability |

## Selected Action

Strategy B. It preserves the blunt quantitative discipline while using the second and third pass to prevent endless `defer_blocked` recycling.

## How Deferrals Are Forced

Pass 1 may use `defer_blocked` only as a temporary staging label. Pass 2 must convert each Pass 1 deferral to `integrate_now`, `reject_not_useful_this_round`, `duplicate_or_superseded`, `disputed_needs_human_decision`, or `defer_blocked_only_with_named_missing_child_artifact`. Pass 3 converts remaining deferred items into `defer_blocked_final` with an exact missing child artifact, not a vague excuse.

## Chapter Authorship Targets

- Banking: add source-domain, CBL-scale, and C.77 restriction material.
- Household: add multiplier/labor, portfolio, RANK/H2M, and banking-SDF bridge material.
- Real side: add primitive-debt and coefficient-map ladder material.
- Data/OBC/likelihood: add state-order, OIX/name-index, helper, and no-likelihood material.
- Dynare/mod: add no-promotion, residual-smoke, and source-value trace material.
- Tool design: add acceptance-test queue tied to exact thesis blockers.
- Cross-chapter synthesis: add source-witness, competing-world, rejected-world, and claim-status machinery.
