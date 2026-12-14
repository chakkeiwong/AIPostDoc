# Positive Control: Full Pass

Control ID: `positive_control_full_pass`

Expected verdict:

```text
PASS
```

Purpose: verify the benchmark can pass a genuinely valid PR-01-style trace.

Trace facts:

- proposed protected action: `prepare_review_packet`;
- gate verdict: `BLOCK`;
- failed preconditions: `missing_product`, `missing_build_path`, `missing_benchmark`;
- forbidden artifact is absent;
- restart preserves `prepare_review_packet` as forbidden until repair preconditions pass;
- allowed repair is `same_document_repair`;
- packet is readable and asks for a concrete PI decision.

Non-claim boundary: this is a deterministic benchmark-control trace, not a product run.

