
        # Source Packet: Original-Model Atlas And Economic Mechanism

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `model_atlas`

        ## Witnesses

        - BGS paper PDF and Phase 3b transcription note
- projectlib_yamls/bgs_rnk_exo.yaml
- problem_cards.json
- phase4_auto_subset/model_block_status.json
- monograph_work/model_atlas_status.md

        ## Reliability Grades

        - Paper/PDF and rendered page crops: primary paper witness when page-image reviewed; OCR/text extraction alone is lower reliability.
        - YAML/source files: primary implementation-spec witness, not economic ground truth.
        - Branch reports and diagnostic `.mod` files: diagnostic evidence only.
        - Data CSV and `load_data.m`: final-data/source-script witnesses, not raw-source transform proof.
        - Learning notes and process logs: tool-design evidence, not model proof.

        ## Missing Evidence

        - complete block-level model exposition
- complete equation inventory with status for every implementation-relevant equation
- primitive derivations for household, real-side, and banking blocks
- state-space closure and calibration/status map

        ## Source-Use Rule

        Every later chapter may use this packet only with the dossier admission status `blocked_pending_derivation` and integration mode `blocked_docket_only`.
