
        # Research Plan: TFP, State-Space, And Likelihood Readiness Contract

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `tfp_likelihood_readiness`

        ## Schema Snapshot

        ```text
        dossier_id: tfp_likelihood_readiness
title: TFP, State-Space, And Likelihood Readiness Contract
objective_class: research_salvage
objective_rationale: The long-run DynareMCP goal is Python/TFP macro model development, but TFP readiness must be gated by model closure and data semantics.
research_question: What exact gates block a TFP state-space likelihood/filter implementation?
economic_object: State vector, transition equations, observables, measurement equations, missingness, covariance, reference likelihood, and HMC/posterior targets.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: blocked_pending_evidence
target_chapters: Likelihood and TFP readiness; implementation status; next work.
allowed_integration_mode: blocked_docket_only
critic_decision: veto_tfp_readiness_claim
        ```

        ## Phase 10a Question

        What exact gates block a TFP state-space likelihood/filter implementation?

        ## Why This Is In Scope

        The long-run DynareMCP goal is Python/TFP macro model development, but TFP readiness must be gated by model closure and data semantics.

        ## Required Witnesses

        - 03_dynaremcp/state_space_skeleton.json
- 03_dynaremcp/reference_likelihood_validation.json
- 07_process_logs/state_space_likelihood_readiness.md
- 06_tfp_contract/final_tfp_port_decision.md

        ## Known Results Entering The Dossier

        - TFP and likelihood readiness are blocked by model and data gates.
- No posterior/HMC parity or production filter validation was run.

        ## Required Work To Admit As Full Thesis Chapter

        - closed reconstructed model
- fixed state ordering and transition map
- approved observable/data contract
- measurement covariance and missing-data policy
- reference likelihood/filter parity target

        ## Next Research/Proof/Evidence Action

        After a closed branch survives, build a typed state-space skeleton and a small reference likelihood parity test.

        ## Forbidden Local Optimization

        - Do not claim TFP readiness or real-data likelihood/filter validation.
