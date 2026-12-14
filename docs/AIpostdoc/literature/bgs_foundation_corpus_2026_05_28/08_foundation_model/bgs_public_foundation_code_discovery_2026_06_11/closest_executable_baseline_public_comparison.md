# Closest Executable Baseline Public Comparison

Date: 2026-06-11

Question:

```text
After bounded public source discovery, what is the best executable/source baseline path for BGS?
```

## Comparison Table

| candidate path | public code/source evidence found | fit to BGS macro block | fit to BGS bank/QE mechanism | executable/source status | verdict |
| --- | --- | --- | --- | --- | --- |
| `SW2007/Pfeifer Dynare .mod macro backbone + GK2011/GK2013 source-led bank/QE graft` | `PUB-WIT-SW-PFEIFER-README`, `PUB-WIT-SW-PFEIFER-API`, `PUB-WIT-SW-PFEIFER-MOD`; no direct GK code found | high | high only after GK graft | concrete public SW `.mod`; GK derivation source-led, not code-led | `PUBLIC_SEARCH_SUPPORTS_EXISTING_CLOSEST_EXECUTABLE_PATH` |
| `GK2013 standalone executable baseline` | no direct public GK2013 code witness found in bounded search; GK2013 paper remains primary source | medium | high | source-led paper foundation, no direct public executable witness in this run | `PRIMARY_ECONOMIC_FOUNDATION_NOT_CLOSEST_EXECUTABLE_PATH` |
| `GK2011 standalone executable baseline` | no direct public GK2011 code witness found in bounded search | low-medium | medium-high for ancestor bank mechanism | source-led lineage only | `LINEAGE_SOURCE_NOT_EXECUTABLE_BASELINE` |
| `BGS official projectlib YAML/pydsge` | `PUB-WIT-BGS-README`, `PUB-WIT-BGS-API`, `PUB-WIT-BGS-YAML` | high surface match | high surface match | official target implementation witness; runtime blocked by package installs/large files | `TARGET_AUDIT_WITNESS_NOT_CONCEPTUAL_BASELINE` |
| `OccBin/GI/Boehl method-layer code` | existing local OccBin and BGS/pydsge method records; not refreshed beyond BGS readme in this packet | method only | method only | method/runtime layer, not economic baseline | `METHOD_LAYER_ONLY` |

## Interpretation

The public-search update supports the earlier local ranking. The strongest public executable witness
for a starting code structure remains the SW2007/Pfeifer Dynare `.mod` family. The strongest
economic foundation remains GK2013, but this run did not identify a direct public GK2013 executable
package. Therefore the executable path should not be "run GK2013 code"; it should remain:

```text
study-copy SW2007/Pfeifer macro `.mod`
derive GK2011/GK2013 bank/QE source sequence
write an explicit SW-GK interface/delta contract
then map BGS official YAML/paper rows as target deltas and branch witnesses
```

## Verdict

```text
PUBLIC_SEARCH_SUPPORTS_SW2007_MOD_PLUS_GK_SOURCE_GRAFT_AS_CLOSEST_EXECUTABLE_SOURCE_PATH
GK2013_REMAINS_PRIMARY_ECONOMIC_FOUNDATION
BGS_PROJECTLIB_REMAINS_TARGET_AUDIT_WITNESS
NO_DIRECT_GK2011_GK2013_CODE_FOUND_IN_BOUNDED_PUBLIC_SEARCH
```

This does not prove that no GK code exists. It says only that the bounded public-search packet did
not find an authoritative direct GK executable witness strong enough to displace the SW2007/Pfeifer
macro-backbone plus GK source-led graft path.

