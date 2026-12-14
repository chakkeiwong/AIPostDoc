# DATA-SG300-041: YAML/MATLAB Observation Witness Map

Date: 2026-05-19
Operation id: `OP-041`
Selected node: `TOOL-OBSERVATION-MATRIX-CONTRACT-BUILDER-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Can the data candidate cite both YAML observable rows and MATLAB construction lines?

## Witness Map

| Observable | YAML witness | MATLAB construction witness |
| --- | --- | --- |
| `GDP` | YAML line 147 | MATLAB lines 143-144 |
| `Cons` | YAML line 148 | MATLAB lines 146-147 |
| `Inv` | YAML line 149 | MATLAB lines 149-150 |
| `Lab` | YAML line 150 | MATLAB lines 152-155 |
| `Infl` | YAML line 151 | MATLAB lines 157-158 |
| `Wage` | YAML line 152 | MATLAB lines 160-161 |
| `FFR` | YAML line 153 | MATLAB lines 163-165 |
| `CB_Bonds_10Y` | YAML line 154 | MATLAB lines 167-169 |
| `CBL` | YAML line 155 | MATLAB lines 175-177 |
| `CB_Loans` | YAML line 156 | MATLAB lines 171-173 |
| `GZSpread` | YAML line 157 | MATLAB lines 192-202 |

## Claim Delta

The documented observation contract now has a stronger witness map linking YAML measurement rows to
local MATLAB construction code. This still does not establish raw-source parity.
