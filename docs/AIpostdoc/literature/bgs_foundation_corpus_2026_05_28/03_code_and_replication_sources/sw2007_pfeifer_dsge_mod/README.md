# SW2007 Pfeifer DSGE_mod Witness

Date stored: 2026-06-07

Purpose:

```text
closest executable macro-backbone witness for BGS historical predecessor reconstruction
```

## Stored Files

| file | role |
| --- | --- |
| `Smets_Wouters_2007_45.mod` | Dynare `.mod` witness for Smets and Wouters (2007), compatible with Dynare 4.5 onwards |
| `github_listing.html` | access snapshot of the GitHub folder listing |
| `dynare_forum_smets_wouters_thread_18637.html` | Dynare Forum thread snapshot pointing users toward the Pfeifer repository for SW files |
| `zenodo_record_10050070.html` | Zenodo record snapshot for the broader `DSGE_mod` archive |

## Provenance

| field | value |
| --- | --- |
| raw URL | `https://raw.githubusercontent.com/JohannesPfeifer/DSGE_mod/master/Smets_Wouters_2007/Smets_Wouters_2007_45.mod` |
| repository | `https://github.com/JohannesPfeifer/DSGE_mod` |
| repository HEAD observed | `26c21f79e4c6a6b19b18e6330edc5b23489907a4` |
| local SHA-256 | `dd1c0498262cd546404e9bf7a2d533ba5d8044a792626269aa4bad935258efb4` |
| local file size | `21236 bytes` |
| license note from file | GPL notice in file header |
| author/update note from file | original Smets/Wouters file updated by Johannes Pfeifer |

## File Header Notes

The file header says it provides replication files for Smets and Wouters (2007) compatible with
Dynare 4.5 onwards. It also warns that full replication requires the original AEA replication files
and includes source-code/paper discrepancy notes for the risk-premium process, equation (8), mode
values, prior labels, and prior distribution details.

These notes are useful for BGS because the `.mod` is a strong macro-backbone witness but not an
oracle. It must be study-copied and source-aligned before any BGS candidate uses it.

## Non-Run Boundary

```text
STORED_EXECUTABLE_WITNESS_ONLY
NO_DYNARE_RUN
NO_SW2007_REPLICATION_CLAIM
NO_BGS_EXECUTABLE_BASELINE_CLAIM
```
