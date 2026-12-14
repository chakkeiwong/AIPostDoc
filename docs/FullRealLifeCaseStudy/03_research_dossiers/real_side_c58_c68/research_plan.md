
        # Research Plan: Real-Side Block C.58-C.68

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `real_side_c58_c68`

        ## Schema Snapshot

        ```text
        dossier_id: real_side_c58_c68
title: Real-Side Block C.58-C.68
objective_class: research_salvage
objective_rationale: The real side determines whether the banking/QE mechanism can be embedded in a coherent DSGE model rather than a financial sub-block toy.
research_question: Which investment, capital, utilization, production, resource, price, and wage equations are reconstructed, and which remain diagnostic only?
economic_object: Investment adjustment, capital accumulation, effective capital, utilization, production, resource constraint, price Phillips curve, and wage Phillips curve.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: blocked_pending_derivation
target_chapters: Production, capital, prices, and wages; candidate specification; Dynare portfolio.
allowed_integration_mode: blocked_docket_only
critic_decision: veto_full_chapter_input
        ```

        ## Phase 10a Question

        Which investment, capital, utilization, production, resource, price, and wage equations are reconstructed, and which remain diagnostic only?

        ## Why This Is In Scope

        The real side determines whether the banking/QE mechanism can be embedded in a coherent DSGE model rather than a financial sub-block toy.

        ## Required Witnesses

        - phase3d_math/mathematical_validation_report.md
- phase4_auto_subset/bgs_auto_subset_annotated_note.tex
- phase4_real_side_frontier/real_side_frontier_iteration_6.md
- phase4_household_labor_frontier/household_labor_frontier_iteration_7.md

        ## Known Results Entering The Dossier

        - Several C.58-C.68 mappings pass under beta-bar, effective-capital, and marginal-cost conventions.
- Iteration 7b reached a diagnostic 75-equation/75-variable source-parity branch after helper definitions, but this is not closure.

        ## Required Work To Admit As Full Thesis Chapter

        - primitive derivation of investment adjustment cost and capital law
- Calvo price and wage Phillips curve derivations
- effective-capital notation proof across paper and YAML
- resource-constraint normalization proof
- steady-state and determinacy tests after closure

        ## Next Research/Proof/Evidence Action

        Turn diagnostic mappings into primitive derivation tasks, then rank real-side branch candidates by closure and economic relevance.

        ## Forbidden Local Optimization

        - Do not promote real-side source parity to corrected real-side model status.
