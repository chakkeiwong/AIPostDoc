
        # Hypothesis Tree: Policy, QE, And Lower-Bound/OBC Block C.80

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `policy_qe_obc_c80`

        ## Candidate Worlds

        - literal max lower-bound world
- shadow-rate plus OBC runtime world
- product-zero complementarity world with missing inequalities
- unconstrained placeholder equality world
- paper/YAML inconsistency world only after OBC semantics fail

        ## Current Surviving/Rejected State

        - A max rule is mathematically equivalent to two inequalities plus one product-zero condition.
- Product-zero alone is incomplete because it omits inequality/regime restrictions.
- YAML r=rn plus x_bar is supported as a pydsge-style source-level OBC representation, but runtime behavior is unvalidated.

        ## Rejection Discipline

        A world is rejected only after the exact algebraic, timing, dimensional, source-witness,
        branch-diagnostic, or data-contract test rejects that world. Failure of one witness is not
        failure of the paper or codebase.

        ## Current Dossier Decision

        Admission status: `blocked_pending_evidence`.

        Integration mode: `blocked_docket_only`.
