# Input Manifest: D6 Eight-Candidate Comparator Rerun

Date: 2026-06-18

## Source Inputs

| input id | path | role |
| --- | --- | --- |
| `IN-D5-CLOSE` | `../bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/close_record.md` | immediate same-candidate predecessor |
| `IN-D5-NEXT` | `../bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/next_boundary.md` | recommends D6 comparator rerun |
| `IN-LADDER-CONTRACT` | `../bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` | D0-D8 ladder |
| `IN-PRIOR-CANDIDATES` | `../bgs_executable_candidate_convergence_ladder_2026_06_14/run/cand_l64*.mod` | prior generated candidate files reused as audited inputs |
| `IN-PRIOR-MANIFEST` | `../bgs_executable_candidate_convergence_ladder_2026_06_14/candidate_generation_manifest.md` | candidate branch vectors and hashes |

## Candidate Hashes

| candidate | L64 | L68 | EQ8 | sha256 |
| --- | --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | A | A | A | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| `cand_l64a_l68a_eq8b` | A | A | B | `ed4556c52e83710999b6dc948e29ede9951c5d455835abd3f1b78919b24ecb4f` |
| `cand_l64a_l68b_eq8a` | A | B | A | `87295e6cde2313ddf554002def90052864bdefa4c97cf0b494bf2aa588e50dcd` |
| `cand_l64a_l68b_eq8b` | A | B | B | `a78754f06fbacad456e342d4efaef1d4464de5851fa157652e199035b5d5f287` |
| `cand_l64b_l68a_eq8a` | B | A | A | `1d3014c535248b39841fe0e81c4532ae58ef3707bbc7849a5fa95b78fb6149ef` |
| `cand_l64b_l68a_eq8b` | B | A | B | `f794c14282234a4e51fea71f3aaa713fb83ba0abe8ddcea1e865a651894ea183` |
| `cand_l64b_l68b_eq8a` | B | B | A | `e57c6fbd1b3983641de537d3148ff55923277da26da4b779219273df1cbed175` |
| `cand_l64b_l68b_eq8b` | B | B | B | `34e67f38e690f69a4103e132f942949086d3ec396d5fad0e29ce629b0b271bb4` |

## Input Boundary

The D6 package copies the prior eight candidate files byte-identically. It does not generate,
repair, or edit candidates.

`L64-C` is not an executable candidate because it remains a source-boundary ambiguity rather than a
precise third source equation.

