# D268 Sampler Access Certificate For Exact Tables 1--2

Date: 2026-07-01

## Question

Is exact author `mcmc_summary()` regeneration of RES Tables 1--2 blocked
because the sampler file is unavailable, or only because it has not been
captured locally?

## Local Corpus Status

The exact author sampler file expected by the code is:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_sampler.h5
```

Current local status: absent.

The captured local output directory contains:

```text
bgs_final0_meta.npz
bgs_final0_res.npz
```

The earlier D267 no-sampler certificate is therefore valid only as a local
package/corpus certificate: exact table regeneration cannot run from the
currently captured local package.

## Public Source Status

The project-local copy of the author README states that, to replicate the
estimation results using the authors' estimation, three files should be
downloaded into the `output` folder:

```text
http://gregorboehl.com/data/bgs_final0_meta.npz
http://gregorboehl.com/data/bgs_final0_res.npz
http://gregorboehl.com/data/bgs_final0_sampler.h5
```

A bounded HEAD probe of the sampler URL was run on 2026-07-01 HKT:

```text
curl -L -I --max-time 20 http://gregorboehl.com/data/bgs_final0_sampler.h5
```

Observed response:

```text
HTTP/1.1 200 OK
Last-Modified: Mon, 21 Mar 2022 17:54:56 GMT
ETag: "1a8c4ad0-5dabe31b2dc00"
Accept-Ranges: bytes
Content-Length: 445401808
Content-Type: application/mipc
```

## Decision

The exact Tables 1--2 route is not finally blocked by public unavailability.
It is blocked in the current local package because `bgs_final0_sampler.h5` has
not been downloaded or captured.

The next valid action, if the senior PI wants exact author `mcmc_summary()`
regeneration, is a separately authorized large public download of the
445,401,808-byte sampler file followed by a bounded exact-table rerun.

## Nonclaims

This certificate does not claim that the sampler contents are valid, complete,
or sufficient until downloaded, hashed, inspected, and run. It does not claim
publication-grade posterior convergence or full paper replication. It only
corrects the blocker state from "missing locally" to "available by author-listed
large public download, pending authorization and rerun."
