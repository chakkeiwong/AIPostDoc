# ResearchAssistant Preflight

Date: 2026-06-06

Workspace:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace
```

Commands run:

```text
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace doctor --matrix
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace parser-tool-matrix
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace parse-pdf --pdf .localsources/textbooks/optimization/Euler\ Equation\ and\ Transversality\ conditions\ Ireland\(24\).pdf
/home/chakwong/miniconda3/envs/tfgpu/bin/ra --root docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/textbook_corpus_analysis_2026_06_06/ra_workspace parse-pdf --pdf .localsources/textbooks/An\ Introduction\ to\ the\ New\ Keynesian\ Framework\ and\ Its\ applications\ 2nd\ Edition\ Gali\(15\).pdf
```

## Result

| item | status |
| --- | --- |
| ResearchAssistant CLI | available at `/home/chakwong/miniconda3/envs/tfgpu/bin/ra` |
| offline mode | `true` |
| default external-provider behavior | no default individual-release workflow sends papers or notes externally |
| providers enabled | `false` |
| `pdftotext` | available |
| `markitdown` | unavailable |
| `marker_single` | unavailable |
| `magic-pdf` | unavailable |
| PDF text ingest workflow | warning status because optional parser tools are missing |
| parser confidence on Ireland note | low |
| parser confidence on Gali textbook | low |
| manual review requirement | true |

## Interpretation

ResearchAssistant is useful here as a local lifecycle and parser sanity tool. It is not a
mathematical extraction certificate. The parse checks confirm that `pdftotext` can recover
large bodies of text from both a short course note and a larger textbook, but metadata,
equation recovery, citations, and section headings remain unreliable.

Therefore, this package relies on manually inspected `pdftotext` line windows as provisional
anchors. Before any TeX repair claims full source closure, those anchors should be checked
against PDF page images or a higher-quality parser output.
