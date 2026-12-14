# DATA-SG300-093: Final CSV Sample-Window Packet

Date: 2026-05-19
Operation id: `OP-093`
Selected node: `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `data_measurement_contract_operation`

## Research Question

What sample-window evidence is locally available for the final CSV fixture?

## Evidence

The final CSV has 187 observations from:

```text
first observation: 1-apr-73
last observation: 01-Oct-2019
```

The source script chooses:

```text
strt = '01-Jan-1973'
ennd = '01-Oct-2019'
```

and then saves `data.date1(2:end)` after growth-rate construction, explaining why the first saved
observation follows the start date.

## Claim Delta

The final fixture sample window is documented. This is still not raw parity, because FRED and
manual raw sources are absent locally.
