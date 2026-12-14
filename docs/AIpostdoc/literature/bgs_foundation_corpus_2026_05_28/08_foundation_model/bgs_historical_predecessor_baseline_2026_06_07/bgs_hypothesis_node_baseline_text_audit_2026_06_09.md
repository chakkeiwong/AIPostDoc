# BGS Hypothesis Node Baseline-Text Audit

Date: 2026-06-09

Trigger:

```text
user_question_are_those_hypothesis_nodes_correct_when_nodes_lacked_baseline_text
```

## Verdict

```text
NODE_REGISTRY_NOT_CERTIFIED_AS_CORRECT
PROVISIONAL_NODE_SEEDS_PENDING_BASELINE_TEXT_GROUNDING
```

The current hypothesis nodes are useful as routing seeds, but they are not yet correct in the
strong scholarly sense. The first node registry created reasonable ambiguity families from the BGS
annotation and prior artifacts, but it did not include enough baseline text for each node. A
baseline-first reconstruction should not expand or rank nodes as if they are established until each
node carries source text/equations and predecessor text/equations.

## Required Baseline-Text Packet

Each live node needs:

```text
node_id
BGS source excerpt or exact equation text/location
predecessor baseline text or exact equation anchor
code/YAML witness text when relevant
why the ambiguity follows from those texts
candidate worlds derived from those texts
what remains summary-only or uninspected
```

## Node Audit Table

| node_id | current usefulness | missing baseline text | corrected status | required repair |
| --- | --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | useful and high-priority because C.75/YAML conflict is real | needs compact text packet quoting/paraphrasing C.34, C.37, C.75, C.76, YAML line 64, and GK/SDF predecessor anchor | `provisional_high_priority` | create baseline-text card before author-code/erratum inspection |
| `BGS-NODE-L68-C77-ASSET-BASE` | useful; branch already has source/YAML mismatch evidence | needs exact BGS C.25/C.77 text, YAML line 68 text, GK new-bank net-worth predecessor text | `provisional_source_favored` | create baseline-text card before using source-favored branch as planning default |
| `BGS-NODE-CBL-SCALING` | useful; source-static note exists | needs one compact card bringing together C.27/C.41/C.71/C.76/C.81 and YAML lines 56/66/133/136/155 | `provisional_static_pass` | convert liquidity note into node baseline-text packet |
| `BGS-NODE-OBC-ZLB` | useful as a boundary node | needs BGS C.40/C.80 text, YAML constrained-row text, and OccBin/Boehl method anchor text | `provisional_method_boundary` | create method-boundary text packet; no runtime |
| `BGS-NODE-SW-MACRO-BLOCK` | useful as broad block, too broad for a single node | needs partition into subnodes or a baseline packet citing C.7-C.21/C.52-C.68 against SW/Pfeifer rows | `provisional_block_node_too_coarse` | split or create block-level baseline text before using for expansion |
| `BGS-NODE-EQ8-CAPITAL-LAW` | useful because SW source/code warning is real | needs exact BGS C.59 text and SW/Pfeifer capital-law text/warning | `provisional_branch_warning` | create baseline-text card before branch scoring |
| `BGS-NODE-HH-DIRECT-HOLDINGS` | useful; mini-derivation exists | needs exact BGS C.2/C.5-C.6/C.50-C.56/C.82-C.85 and GK direct-holdings text | `provisional_static_closed` | convert mini-derivation into node baseline-text card |
| `BGS-NODE-HOUSEHOLD-HABIT-MRS` | low-priority but plausible | needs exact C.52-C.57 text, SW household baseline text, and old C.57 ambiguity evidence | `provisional_low_priority` | do not expand until candidate row depends on it |
| `BGS-NODE-QE-SCALING-OBSERVABLES` | useful boundary node | needs exact C.41-C.43/C.82-C.85/C.94-C.96 text and YAML observable text | `provisional_measurement_boundary` | create baseline-text card before measurement/code work |
| `BGS-NODE-EMPIRICAL-METHOD-LAYER` | useful as forbidden-restart boundary | needs BGS method text, Boehl/Boehl-Strobel method anchors, and estimation-script witness text | `provisional_no_run_boundary` | text packet only; no pydsge/runtime |
| `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | useful extension flag | needs exact Appendix I.1-I.2 text and Sims-Wu/source anchor text | `provisional_extension` | defer unless extension selected |

## Corrected Next Action

The correct next action is not line-64 expansion yet. It is:

```text
NODE_BASELINE_TEXT_GROUNDING_PASS
```

Minimum useful bundle:

```text
1. Create baseline-text cards for the three highest-value nodes:
   - BGS-NODE-L64-C75-SIGN
   - BGS-NODE-L68-C77-ASSET-BASE
   - BGS-NODE-CBL-SCALING
2. Patch the node registry statuses after the cards exist.
3. Rerank nodes only after the text cards are inspected.
```

## Non-Claims

```text
NO_NODE_CORRECTNESS_CERTIFIED
NO_SELECTED_NODE_EXPANSION_AUTHORIZED
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_RUNTIME_VALIDATION
NO_YAML_EDIT_AUTHORIZED
```
