# ON-DYN-01 Branch-Specific Dynare Candidate Gate Portfolio

Date: 2026-05-18
Target class: `evidence_docket`
Objective class: `research_salvage` and `tool_design`
Status: `admitted_diagnostic_portfolio_no_implementation_ready_mod`

## Controller Header

```text
node_id: ON-DYN-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can the diagnostic `.mod` portfolio be ranked and gated without promoting any
  branch to implementation-ready status?
selection_score: 12
round_budget: 3
rounds_used: 3
disposition: admitted_diagnostic_portfolio_no_implementation_ready_mod
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/source_witness_packet.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_7.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md`

Commands run in this node:

```text
find docs/FullRealLifeCaseStudy/05_candidate_mods/branches -name branch_report.md | wc -l
find docs/FullRealLifeCaseStudy/05_candidate_mods/branches -name diagnostic_candidate_mod.mod | wc -l
find docs/FullRealLifeCaseStudy/05_candidate_mods/branches -maxdepth 2 -name branch_report.md -printf '%h\n' | sort
find docs/FullRealLifeCaseStudy/05_candidate_mods/branches -maxdepth 2 -name diagnostic_candidate_mod.mod -printf '%h\n' | sort
```

Inventory:

- branch reports: 17;
- diagnostic `.mod` files: 14;
- implementation-ready `.mod` files: 0.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `DYN-W1-DIAGNOSTIC-PORTFOLIO` | the `.mod` files are branch microscopes for hypothesis worlds | `admitted` |
| `DYN-W2-ITER07B-LEADING-DIAGNOSTIC` | `bgs-branch-iter07-b` is currently the broadest source-backed diagnostic branch | `admitted_diagnostic_only` |
| `DYN-W3-OBC-FIXTURE-FAMILY` | iteration-9 branches are OBC semantic fixtures | `admitted_diagnostic_only` |
| `DYN-W4-IMPLEMENTATION-READY` | some branch is ready as a production BGS Dynare model | `rejected_currently` |

## Round 2: Gate Analysis

### Current Branch Families

| Family | Branches | Current use |
| --- | --- | --- |
| static/pruned | `iter01-a`, `iter01-b`, `iter01-c` | early evidence and pruning, no `.mod` |
| banking C.76/C.77 | `iter02-a`, `iter02-b` | paper-bank-held vs YAML-aggregate entry fork |
| banking C.75/C.77 | `iter03-a`, `iter03-b`, `iter03-c` | sign and asset-base worlds |
| financial closure slice | `iter05-a` | witnessed financial/QE closure with reduced real-side drivers |
| real-side frontier | `iter06-a`, `iter06-b`, `iter06-c` | controlled real-side expansion |
| household/YAML frontier | `iter07-a`, `iter07-b` | broad source-parity diagnostics, `iter07-b` reaches 75/75 source count |
| OBC fixtures | `iter09-obc-max`, `iter09-obc-product`, `iter09-obc-placeholder` | lower-bound semantics test instruments |

### Promotion Ladder

The honest promotion ladder for each branch is:

```text
parse_ok
count_ok
timing_source_smoke_ok
zero_placeholder_residual_ok
steady_state_ok
determinacy_ok
obc_runtime_ok
data_contract_ok
likelihood_ready
implementation_ready
```

The current portfolio has evidence for early badges on several branches. It does not have admitted
steady-state, determinacy, OBC runtime, production data, likelihood, or implementation-ready gates.

### Candidate Ranking

| Rank | Candidate | Strength | Blocking gates |
| ---: | --- | --- | --- |
| 1 | `bgs-branch-iter07-b` | broadest source-backed diagnostic branch, 75/75 source count | unsupported residuals, no steady state, no determinacy, OBC runtime/data/likelihood blocked |
| 2 | `bgs-branch-iter05-a` | useful financial/QE closure slice | real-side drivers reduced/exogenous; no full closure |
| 3 | `bgs-branch-iter03-a` | dominant banking sign/asset-base branch | no global closure, OBC, data, or solve gates |
| 4 | `bgs-branch-iter09-obc-*` | clear semantic fixture family | not a dynamic model and no OBC runtime validation |
| 5 | `bgs-branch-iter06-c` | real-side frontier branch | primitive coefficient derivations incomplete |

The ranking is for next test selection, not correctness.

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. The case study contains an auditable diagnostic portfolio: 17 branch reports and 14 diagnostic
   `.mod` files.
2. The `.mod` files encode distinct hypothesis worlds and fixtures, not a single corrected model.
3. `bgs-branch-iter07-b` is the leading broad diagnostic candidate, but not solved or
   implementation-ready.
4. No branch currently passes the promotion ladder through steady-state, determinacy, OBC runtime,
   data contract, likelihood, and implementation readiness.

Rejected world:

- `DYN-W4-IMPLEMENTATION-READY` is rejected as a current claim.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-DYN-01a-STEADY-STATE-GATE` | define branch-specific steady-state assumptions and solve/check only if allowed |
| `ON-DYN-01b-DETERMINACY-GATE` | run solution/determinacy only after steady-state and closure assumptions are explicit |
| `ON-DYN-01c-OBC-INTEGRATION` | link branches to typed OBC fixture outcomes |
| `ON-DYN-01d-DATA-MEASUREMENT-BINDING` | bind model observables to the admitted data contract before likelihood work |

`.mod` candidate/no-mod decision:

- No new `.mod` candidate is needed. The existing portfolio is adequate for current branch
  coverage.
- No branch is promoted to implementation-ready. Any future promotion must state the exact branch,
  closure assumptions, steady state, determinacy diagnostics, OBC semantics, data contract, and
  reviewer result.

Disposition:

```text
admitted_diagnostic_portfolio_no_implementation_ready_mod
```

Forbidden claims:

- final corrected BGS `.mod`;
- production Dynare readiness;
- using source-parity or residual smoke as steady-state evidence;
- TFP or likelihood readiness from `.mod` existence.

Tool-design lesson:

DynareMCP should expose branch badges as first-class schema fields and make promotion impossible
unless all required gates are present. The orchestrator should rank diagnostic candidates by next
test value, not by local artifact completeness.
