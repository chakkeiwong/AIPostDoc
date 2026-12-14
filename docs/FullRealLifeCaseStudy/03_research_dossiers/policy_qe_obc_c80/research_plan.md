
        # Research Plan: Policy, QE, And Lower-Bound/OBC Block C.80

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `policy_qe_obc_c80`

        ## Schema Snapshot

        ```text
        dossier_id: policy_qe_obc_c80
title: Policy, QE, And Lower-Bound/OBC Block C.80
objective_class: research_salvage
objective_rationale: Lower-bound semantics determine whether the policy block is an ordinary Taylor rule, a shadow-rate object, or an occasionally binding complementarity problem.
research_question: What mathematical object corresponds to C.80 and the YAML constraint block, and what can be tested without running pydsge?
economic_object: Shadow rate, constrained policy rate, lower-bound max operator, complementarity inequalities, and QE policy process.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: blocked_pending_evidence
target_chapters: Policy, QE, and the lower bound; alternative worlds; Dynare/TFP readiness.
allowed_integration_mode: blocked_docket_only
critic_decision: veto_runtime_or_implementation_claims_but_accept_math_semantics_subclaim
        ```

        ## Phase 10a Question

        What mathematical object corresponds to C.80 and the YAML constraint block, and what can be tested without running pydsge?

        ## Why This Is In Scope

        Lower-bound semantics determine whether the policy block is an ordinary Taylor rule, a shadow-rate object, or an occasionally binding complementarity problem.

        ## Required Witnesses

        - phase4_obc_semantics_gate/obc_complementarity_gate_iteration_8.md
- tree_search_iteration_9_safe_action_queue_report.md
- public pydsge documentation captured under 00_sources/external_docs
- problem_cards bgs-problem-0001

        ## Known Results Entering The Dossier

        - A max rule is mathematically equivalent to two inequalities plus one product-zero condition.
- Product-zero alone is incomplete because it omits inequality/regime restrictions.
- YAML r=rn plus x_bar is supported as a pydsge-style source-level OBC representation, but runtime behavior is unvalidated.

        ## Required Work To Admit As Full Thesis Chapter

        - typed OBC inspector for YAML/model specs
- runtime semantics validation in pydsge or an approved equivalent
- inequality metadata carried into DynareMCP diagnostics
- full policy/QE closure beyond the C.80 semantics object

        ## Next Research/Proof/Evidence Action

        Build a typed OBC/complementarity inspector and a tiny approved runtime fixture before implementation claims.

        ## Forbidden Local Optimization

        - Do not claim OBC runtime correctness from a placeholder equality or product-zero residual test.
