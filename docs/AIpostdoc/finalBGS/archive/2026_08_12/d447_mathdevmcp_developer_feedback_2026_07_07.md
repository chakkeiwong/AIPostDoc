# D447 MathDevMCP Developer Feedback

Date: 2026-07-07

Repository context: BGS final committee report audit under
`docs/AIpostdoc/finalBGS/`.

Primary D447 artifacts:

- `bgs_final_committee_report_d447.tex`
- `bgs_final_committee_report_d447.pdf`
- `d447_derivation_audit_report.md`
- `d447_assumption_and_claim_support_audit.md`
- `d447_math_code_alignment_audit.md`

## Short Verdict

MathDevMCP was useful, but not in the strongest possible way yet.

It was useful as a localization, abstention, and proof-boundary tool. It helped
identify places where the report had to say, in reader-facing prose, that an
equation was a domain derivation, fixed-point accounting diagnostic, or
source-grounded reconstruction rather than a formal proof certificate.

It was not yet useful as a detailed derivation checker for macro-finance
equations. The most common result was an inconclusive or unsupported diagnostic.
That is acceptable and scientifically safer than overclaiming, but the next
version should make abstention more actionable.

## What Worked Well

1. `search_latex` and label-based retrieval made it easy to locate
   high-stakes equation neighborhoods in a very large report.

2. `audit_derivation_label` correctly avoided pretending that DSGE/OBC
   equations were backend-certified proofs when the algebra was outside the
   bounded backend.

3. `audit_math_to_code` exposed an important distinction in the likelihood
   bridge: a value-level snippet at one common parameter vector is not the same
   as a function-level proof over all parameter vectors.

4. The governance policy is right: diagnostic evidence is not proof, and
   expected abstention can be a quality signal.

## Concrete Examples From D447

### Example 1: Likelihood Bridge, Fixed-Point Versus Function-Level Equality

Audited label:

```text
eq:crosscheck-kernel-decomposition
```

Report math:

```text
K_P(theta)-K_D(theta) = (ell_P(theta)-ell_D(theta)) + (pi_P(theta)-pi_D(theta))
```

Code-shaped snippet used in the audit:

```python
kernel_residual = k_p - k_d
likelihood_residual = ell_p - ell_d
prior_residual = pi_p - pi_d
```

Tool result:

```text
structural_mismatch
```

Reason reported: the math contains `theta`, while the snippet is value-level and
does not represent `theta`.

This was genuinely useful. It led D447 to add the reader-facing clarification
that the bridge is a fixed-parameter-vector accounting diagnostic, not proof
that two likelihood functions are identical for every parameter vector.

Suggested improvement:

Add a first-class status for this pattern, for example:

```text
consistent:fixed_point_instance_only
```

or

```text
unverified:function_level_generalization_missing
```

The current `structural_mismatch` is technically defensible, but too blunt. A
human reader could mistake it for a substantive contradiction rather than a
scope mismatch between a function and an evaluated point.

Useful structured output would be:

```json
{
  "status": "unverified:function_level_generalization_missing",
  "matched_terms": ["K_P-K_D", "ell_P-ell_D", "pi_P-pi_D"],
  "missing_generalization_variable": "theta",
  "supports": "fixed-point accounting identity at supplied values",
  "does_not_support": "function-level equivalence for all theta",
  "suggested_report_wording": "This is a matched-point accounting diagnostic, not a proof of likelihood-function equality over the full parameter space."
}
```

### Example 2: OBC Shadow-Rate Rule

Audited labels:

```text
eq:bgs-obc-actual-from-shadow
eq:bgs-obc-shadow-rule-expanded
eq:bgs-obc-policy-shortfall
```

Tool result in D447:

```text
inconclusive; obligations backend_not_encodable
```

This was safe but not very actionable. For the report, the useful conclusion
was that the OBC equations define the economic object being compared: actual
rate, notional shadow rate, and lower-bound shortfall. They do not certify exact
structural validation of the official BGS masks.

Suggested improvement:

Add domain-aware OBC obligation extraction. Even without solving the model, the
tool can identify the complementarity structure:

```text
i_t = max(i_t^*, lower_bound)
s_t = lower_bound - i_t^*
s_t >= 0 only when the lower bound binds
```

Useful structured output would separate:

- algebraic identity obligations;
- inequality/complementarity obligations;
- path/mask obligations;
- solver-approximation obligations;
- empirical counterfactual obligations.

For this report, a better output would have been:

```json
{
  "status": "unverified:domain_obc_path_obligations_required",
  "verified_or_parsed": ["actual-rate/shadow-rate max relation"],
  "missing_obligations": [
    "mask path supplied or reconstructed",
    "regime transition rule specified",
    "perfect-foresight approximation boundary stated",
    "official counterfactual mask exactness not inferred from algebra alone"
  ],
  "suggested_nonclaim": "The equations define the OBC object and accepted approximation boundary; exact official-mask structural validation remains unproved."
}
```

### Example 3: SW/BGS Risk-Premium Conversion

Audited label:

```text
eq:sw-bgs-risk-premium-conversion
```

Tool result:

```text
inconclusive; backend_not_encodable and one not_extracted item
```

This was helpful because it warned us not to overstate the conversion as
machine-certified. D447 added language saying that the paper-versus-code
superscript notation and deposit-return bridge are audit devices, not full
implementation proof.

Suggested improvement:

When a label has a `not_extracted` item, return the exact nearby token/span that
failed extraction and a proposed fallback chunk. In this case, the human task
was not "prove the whole macro block"; it was "locate the unit-conversion and
notation hazard." The tool should help isolate that hazard.

Possible output:

```json
{
  "status": "inconclusive:partial_extraction",
  "extracted_terms": ["r_d", "r_n", "E_t pi_{t+1}", "v_u"],
  "not_extracted_spans": [
    {
      "span": "limiting-case prose or superscript notation",
      "reason": "not equation-normalized"
    }
  ],
  "suggested_audit_question": "Are superscripts variables, source labels, or code-unit annotations?"
}
```

### Example 4: Claim Classification Returned `unsupported`

D447 classification probe:

```text
The D446 report claims the active-lambda paper-shadow surface is a restricted
committee-report candidate, not final full-BGS truth, with exact OBC validation
and Appendix I-L same-object replication retained as nonclaims.
```

Tool result:

```text
unsupported
```

This was conservative, but it blurred several claim types:

- a report-status claim;
- a nonclaim boundary;
- an evidentiary claim;
- a mathematical claim.

Suggested improvement:

`classify_math_claim` should return a multi-axis classification instead of a
single label when the input contains nonclaims or report-status language.

Possible output:

```json
{
  "claim_type": "report_status_and_nonclaim_boundary",
  "mathematical_claim": false,
  "requires_proof_certificate": false,
  "requires_document_evidence": true,
  "document_evidence_needed": [
    "report text explicitly says restricted candidate",
    "report text explicitly preserves exact OBC validation as nonclaim",
    "report text explicitly preserves Appendix I-L same-object replication as nonclaim"
  ],
  "status": "unverified:document_evidence_required"
}
```

This would make the tool more useful for final reports, where many important
claims are not theorems but claim-boundary statements.

### Example 5: Search Mixed D446 And D447

During final readback, `search_latex` over `docs/AIpostdoc/finalBGS/` returned
hits from both `bgs_final_committee_report_d446.tex` and
`bgs_final_committee_report_d447.tex`.

That is understandable, but for versioned report work it creates friction. The
agent must manually distinguish baseline hits from current-draft hits.

Suggested improvement:

Add file filters to `search_latex` and `latex_label_lookup`, such as:

```json
{
  "root": "docs/AIpostdoc/finalBGS",
  "query": "MathDevMCP audit pass",
  "include_globs": ["bgs_final_committee_report_d447.tex"],
  "exclude_globs": ["bgs_final_committee_report_d446.tex"]
}
```

If the API cannot add glob support immediately, a `file` parameter would already
solve most of the issue.

## Highest-Value Improvements

### 1. Make Abstention Actionable

Current output often says:

```text
inconclusive; backend_not_encodable
```

Better output would say:

```text
inconclusive because expectation/timing/max-operator/path-regime obligations are outside backend;
here are the missing obligations;
here is the safest report wording;
here is the smallest next audit.
```

This is the single most important improvement for scholarly report work.

### 2. Distinguish Scope Mismatch From Formula Mismatch

`audit_math_to_code` should distinguish:

- term/sign mismatch;
- normalization mismatch;
- shape mismatch;
- function-versus-value mismatch;
- missing argument/generalization variable;
- implementation omitted term;
- code snippet too small to decide.

The BGS likelihood bridge would then be classified as a scope mismatch, not a
generic structural mismatch.

### 3. Add Report-Claim And Nonclaim Classification

Committee reports contain important statements such as:

```text
This is not exact replication.
This is a restricted reconstruction candidate.
This result is diagnostic only.
This lane is scientifically closed under public/package-local evidence.
```

These are not ordinary mathematical claims. They need a classifier that checks
document support and boundary consistency, not a proof backend.

### 4. Add Version-Aware Search

Long report directories often contain D446, D447, text extracts, logs, and
sidecars. Search tools should support include/exclude globs or exact file
selection so that readback checks do not mix baseline and current-draft hits.

### 5. Return Suggested TeX Repair Snippets

For each diagnostic, the tool could emit a short "safe wording" field. D447
manual repairs had the following form:

```text
This is a domain derivation, not a formal proof certificate.
```

and:

```text
The displayed identity is an accounting device at a common parameter vector,
not a proof that two independently written likelihood functions are identical
for every theta.
```

The tool should not edit the report by itself, but suggested wording would make
the audit-to-repair loop much faster and more consistent.

## Proposed New Tool Or Mode

Add a tool:

```text
audit_report_claim_boundary
```

Inputs:

- TeX root/file;
- claim text or label;
- evidence snippets;
- desired target class: theorem, derivation, diagnostic, reconstruction,
  nonclaim, report-status claim.

Outputs:

- claim class;
- support status;
- missing evidence;
- overclaim risk;
- suggested safe wording;
- whether the issue is mathematical, documentary, numerical, code-alignment, or
  reader-facing.

This would have directly supported the D447 task.

## Bottom Line For Developer Agent

MathDevMCP should keep its conservative proof policy. That part is good.

The improvement is to make conservative abstention more useful: identify the
specific missing obligation, classify the kind of gap, distinguish value-level
diagnostics from function-level proofs, and generate safe report-boundary
wording. In the D447 BGS audit, those changes would have reduced manual
interpretation while preserving the most important scientific safety property:
diagnostics must not become proof by accident.
