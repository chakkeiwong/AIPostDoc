# BANK-SG300-102: C.77 Source-Generation Status V3

Date: 2026-05-20
Operation id: `OP-102`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-02`
Primary node: `BANK-SG300-C77`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

After C.75 local source drilling is parked, what is the next honest status of C.77?

## Evidence Stack

- Primitive paper source C.25 states new bankers receive a share of last period banking-sector
  asset holdings.
- Rendered C.77 uses bank-held variables `kb` and `bb`.
- YAML and iter07-b use aggregate `k` and `b`.
- Prior residual certificates show the two are not generic aliases.
- Special-case restrictions can make the residual vanish, but those restrictions are not
  source-admitted.

## Status

`C77-PAPER-BANK-HELD` remains the dominant source world. `C77-YAML-AGGREGATE` survives as a
restricted runtime/source-generation world, not as a generic identity and not as a proven bug.

## Claim Delta

The banking frontier shifts from C.75 source absence to C.77 runtime/source-generation evidence.
This is useful because it avoids drilling further into missing C.75 TeX while preserving a central
banking implementation fork.
