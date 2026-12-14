# Phase 5C Source-Discovery Packet Fresh Codex Review

Date: 2026-07-13

Reviewer class: bounded read-only fresh Codex reviewers; root Codex retained
sole implementation, validation, authorization, and execution authority.

Review target: Phase 5C public-metadata discovery only. This is not source
capture, source selection, task construction, evaluator custody, a model
action, `F2`, or `F6`.

## Frozen Target

- packet manifest:
  `68579a71129dbf68c1d927385a7116828e8d330353126a43a7147b39163a60b2`;
- authorization request:
  `f7076f2dcfd8b572978f0296a89400ec42c078b665f7e593f7737bebec70b648`;
- contract:
  `f1c8889f76427d367780b18aeb55469289ea94b37fbe081f069ab0b96dabb408`;
- fixed runner:
  `7df192a4f95e404d01a81e5825d106c0f2ce09e3bc56157f5bc166e343dfc666`;
- packet validator:
  `5b04e7d0c11d1a5f1c3e802eb66b969e81e8e581f44180aed78014a5371b52c1`;
- mutation tests:
  `16b90c6e9efe872ebf1c42341bd2ff0701da5ca03d90be59d726bc865d95700f`;
- access-record schema:
  `76765d0ac7a33dc3f2fbf0e80eb23c39fd166e4879d20377eee8daaf0c5f40ef`;
- authorization-record schema:
  `a88aa8840faa281c2dfd4e489bb64f3ad1c49c324f428da9824ea3ea0c3ec001`;
- inventory schema:
  `8b2e455767a2e7520886037660babc01c45438c7c2c801d9922ab8a643bb2400`;
- run-manifest schema:
  `aa299dfe39ae39729953662594c96fc8c5e476a2cf519aa2afdb97ab81b693b2`.

## Review And Repair History

1. The first draft allowed a broad 48-request source-search surface. Review
   returned `REVISE`: the query set was not fixed and enforced at set level,
   and the draft could select sources before the development-exclusion corpus
   was frozen.
2. The packet was narrowed to exactly 16 frozen generic metadata queries on
   `api.openalex.org`, `api.crossref.org`, and `api.github.com`. The new scope
   retains metadata JSON only and forbids discovered-source capture,
   classification, primary/reserve selection, task/evaluator creation,
   custody action, and model action.
3. A focused security review returned `REVISE` with two material findings.
   The inventory allowed extra authority/claim fields, and authorization-time
   path validation could race later path rereads.
4. The same packet was repaired with `additionalProperties: false`, exact
   false/zero authority constants, descriptor-relative `O_NOFOLLOW` parent
   and final-component opens, `fstat` regular-file checks, retained byte
   snapshots for the manifest, contract, authorization, and schemas, exact
   path/hash checks, and enumerated sanitized error codes.
5. Focused follow-up review found both issues resolved and returned:

```text
AGREE
```

The final reviewer stated that the supplied hashes matched and found no
material repair regression. Acceptance tests below were run by root Codex and
are not attributed to the reviewer.

## Local Verification History

Failed intermediate runs remain diagnostic evidence only:

- `5 failed, 5 passed`: temporary-path fixture mismatch;
- `10 errors, 5 passed`: obsolete temporary-manifest constant;
- `19 passed, 1 failed`: remaining fixture/schema mismatch.

Final acceptance evidence:

- packet validator: accepted, zero errors, every authority false/zero;
- mutation/security suite: `21 passed`;
- compilation: PASS;
- `git diff --check`: PASS;
- authorization record: absent;
- discovery run root: absent.

## Verdict Scope

`AGREE` applies only to the frozen, non-selecting metadata-discovery packet as
an authorization-ready local artifact. It provides no authorization. It does
not establish source novelty, held-out status, source correctness, exact
source bytes, independent custody, task quality, task construction, model
behavior, comparison, G3/G4, product/funding readiness, science, or a longer
safe supervision interval.
