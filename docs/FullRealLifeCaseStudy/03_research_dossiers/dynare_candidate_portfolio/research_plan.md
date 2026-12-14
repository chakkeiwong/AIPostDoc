
        # Research Plan: Dynare .mod Candidate Portfolio And Promotion Ladder

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `dynare_candidate_portfolio`

        ## Schema Snapshot

        ```text
        dossier_id: dynare_candidate_portfolio
title: Dynare .mod Candidate Portfolio And Promotion Ladder
objective_class: tool_design
objective_rationale: Diagnostic .mod files are valuable research instruments if their assumptions, pros, cons, and promotion gates are fully documented.
research_question: What diagnostic .mod candidates exist, what did they test, and why is no implementation-ready Dynare model currently justified?
economic_object: Fourteen diagnostic_candidate_mod.mod files, seventeen branch reports, source/timing/residual diagnostics, and promotion criteria.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: admitted
target_chapters: Dynare candidate portfolio; implementation readiness; appendices.
allowed_integration_mode: full_chapter_input
critic_decision: accept_as_diagnostic_portfolio_chapter_with_no_implementation_claim
        ```

        ## Phase 10a Question

        What diagnostic .mod candidates exist, what did they test, and why is no implementation-ready Dynare model currently justified?

        ## Why This Is In Scope

        Diagnostic .mod files are valuable research instruments if their assumptions, pros, cons, and promotion gates are fully documented.

        ## Required Witnesses

        - 05_dynare_model/mod_candidate_portfolio.md
- 05_dynare_model/branches/*/branch_report.md
- 05_dynare_model/branches/*/diagnostic_candidate_mod.mod
- 05_dynare_model/branch_scorecard*.md
- 05_dynare_model/blocked_dynare_status.md

        ## Known Results Entering The Dossier

        - There are 17 branch reports and 14 generated diagnostic .mod files.
- Implementation-ready .mod files: zero.
- Candidate groups include banking sub-blocks, surrounding financial closure, real-side frontier, and OBC fixtures.

        ## Required Work To Admit As Full Thesis Chapter

        - None recorded.

        ## Next Research/Proof/Evidence Action

        Use the admitted portfolio chapter to guide next-phase branch tests: steady state, determinacy, OBC semantics, and state-space/data gates.

        ## Forbidden Local Optimization

        - Do not call any diagnostic candidate the corrected BGS model.
- Do not infer TFP or likelihood readiness from .mod existence.
