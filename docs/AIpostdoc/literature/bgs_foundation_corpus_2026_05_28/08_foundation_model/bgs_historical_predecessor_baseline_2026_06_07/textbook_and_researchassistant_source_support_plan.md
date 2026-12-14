# Textbook And ResearchAssistant Source Support Plan

Date: 2026-06-07

Scope:

```text
support sources for predecessor derivation, not substitutes for source-led reconstruction
```

## Local Textbook Inventory Summary

Local textbooks and notes exist under:

```text
.localsources/textbooks/
```

Relevant local families found in the bounded inventory:

| support_id | local source family | likely support role | boundary |
| --- | --- | --- | --- |
| `TB-GALI` | `An Introduction to the New Keynesian Framework and Its applications 2nd Edition Gali(15).pdf` | NK/Calvo/Taylor rule bridge | support SW/GK derivation, not BGS baseline |
| `TB-ROMER` | `Advanced Macroeconomics, 4th edition Romer(12).pdf` | first-year macro Euler, investment, policy context | support reader bridge only |
| `TB-LJUNGQVIST` | `Recursive Macroeconomic Theory ... Ljungqvist*.pdf` | recursive value notation and asset-pricing logic | bridge for dynamic programming/SDF |
| `TB-WICKENS` | `Macroeconomic Theory a dynamic general equilibrium approach 2nd edition Wickens(12).pdf` | DSGE macro derivation support | bridge only |
| `TB-TORRES` | `Introduction to Dynamic Macroeconomic General Equilibrium Models Torres(16).pdf` | DSGE basics and notation | bridge only |
| `TB-VILLAVERDE` | `Solution and estimation methods for DSGE Models Villaverde(16).pdf` | solution/estimation method background | method context, not runtime validation |
| `TB-HERBST` | `basyesian estimation of DSGE models Herbst(16).pdf` | Bayesian DSGE estimation background | method context, no BGS posterior claim |
| `TB-OPT` | `.localsources/textbooks/optimization/*.pdf` | FOC/KKT/envelope theorem support | bridge for multipliers and FOCs |

## ResearchAssistant Availability

ResearchAssistant exists at:

```text
/home/chakwong/python/ResearchAssistant
```

README inspection shows it can ingest local PDFs, parse PDFs, cache source/PDF records, and export
local paper context. The relevant commands include:

```text
scripts/ra-dev version
ra ingest --pdf /path/to/paper.pdf --query "paper title or topic"
ra parse-pdf --pdf /path/to/paper.pdf
ra export-context --review-status approved --output /tmp/paper_context.json
```

This execution block did not run ResearchAssistant because the immediate frontier was baseline
ranking from already accepted source notes and local file inventory. ResearchAssistant is useful in
the next derivation package if a textbook or paper PDF needs structured local extraction.

## Source-Use Rules

| rule | requirement |
| --- | --- |
| source controls | SW/GK/BGS predecessor papers control equation order and notation |
| textbooks support | textbooks explain assumed toolkit gaps only where a predecessor transition needs it |
| no prose copying | equations/sequence may be study-copied with attribution; final prose must be original |
| local extraction | if ResearchAssistant is used, outputs must be stored as inspectable artifacts, not hidden context |
| no promotion | textbook support cannot certify BGS model correctness, runtime readiness, or thesis progress |

## Recommended Next Use

```text
Use ResearchAssistant or direct pdftotext only for bounded extraction of the SW2007 `.mod` study-copy
support and selected textbook bridge sections after the SW executable witness is stored or a
no-fetch certificate is written.
```

## Verdict

```text
TEXTBOOK_SUPPORT_AVAILABLE
RESEARCHASSISTANT_AVAILABLE_OPTIONAL
TEXTBOOKS_NOT_SUBSTITUTES_FOR_PREDECESSOR_SOURCE_DERIVATION
```
