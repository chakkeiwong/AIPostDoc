
            # Phase 10a Research Dossier Index

            Date: 2026-05-16T14:51:04+08:00
            Pilot root: `/tmp/dynaremcp_bgs_real_test`
            Governing plan: `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`

            ## Execution Result

            - Dossiers created: 12
            - Admitted constrained dossiers: 3
            - Blocked/revise dossiers: 9
            - Full BGS corrected-model dossiers admitted: 0
            - Implementation-ready Dynare/TFP dossiers admitted: 0

            ## Dossiers

            | Dossier | Title | Objective class | Admission status | Integration mode | Critic decision |
            | --- | --- | --- | --- | --- | --- |
            | `model_atlas` | Original-Model Atlas And Economic Mechanism | `research_salvage` | `blocked_pending_derivation` | `blocked_docket_only` | veto_full_chapter_input |
| `notation_timing_measurement` | Notation, Timing, Units, Normalizations, And Measurement Dictionary | `research_salvage` | `blocked_pending_evidence` | `blocked_docket_only` | veto_full_chapter_input |
| `household_c52_c57` | Household Block C.52-C.57 | `research_salvage` | `blocked_pending_derivation` | `blocked_docket_only` | veto_full_chapter_input |
| `real_side_c58_c68` | Real-Side Block C.58-C.68 | `research_salvage` | `blocked_pending_derivation` | `blocked_docket_only` | veto_full_chapter_input |
| `banking_c71_c75_c76_c77` | Banking And Intermediary Block C.71, C.75, C.76, C.77 | `research_salvage` | `blocked_pending_derivation` | `blocked_docket_only` | veto_full_chapter_input_but_accept_selected_proofs_as_subclaims |
| `policy_qe_obc_c80` | Policy, QE, And Lower-Bound/OBC Block C.80 | `research_salvage` | `blocked_pending_evidence` | `blocked_docket_only` | veto_runtime_or_implementation_claims_but_accept_math_semantics_subclaim |
| `measurement_data_likelihood` | Measurement, Data, And Likelihood Target | `research_salvage` | `blocked_pending_evidence` | `blocked_docket_only` | veto_production_data_or_likelihood_claims |
| `annotated_candidate_spec` | Annotated Candidate Specification And Equation-Status Table | `research_salvage` | `blocked_pending_derivation` | `blocked_docket_only` | veto_corrected_spec_claim |
| `alternative_world_tree` | Alternative-World Tree And Branch-Pruning Evidence | `tool_design` | `admitted` | `full_chapter_input` | accept_as_diagnostic_method_chapter_not_as_model_truth |
| `dynare_candidate_portfolio` | Dynare .mod Candidate Portfolio And Promotion Ladder | `tool_design` | `admitted` | `full_chapter_input` | accept_as_diagnostic_portfolio_chapter_with_no_implementation_claim |
| `tfp_likelihood_readiness` | TFP, State-Space, And Likelihood Readiness Contract | `research_salvage` | `blocked_pending_evidence` | `blocked_docket_only` | veto_tfp_readiness_claim |
| `tool_design_lessons` | Tool-Design Lessons And MCP Requirements | `tool_design` | `admitted` | `full_chapter_input` | accept_as_tool_design_chapter |

            ## Interpretation

            Phase 10a confirms the root-cause diagnosis: the final monograph cannot be written as a
            thesis-grade artifact by polishing logs. Most economic-model dossiers remain blocked
            pending derivation, evidence, runtime semantics, or data semantics. The admitted dossiers
            are method/tool-design or diagnostic-portfolio inputs whose claims are intentionally
            constrained.
