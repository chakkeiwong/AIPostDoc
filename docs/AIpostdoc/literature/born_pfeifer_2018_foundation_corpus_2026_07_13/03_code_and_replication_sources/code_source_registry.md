# Code Source Registry

Date: 2026-07-13

Status: `SOURCE_INSPECTED_NOT_EXECUTED`

| Code source ID | Provenance | Pin | Inspected blocks | Scientific role | Execution status |
| --- | --- | --- | --- | --- | --- |
| `BP-CODE-WAGEPC` | authors' dedicated `JohannesPfeifer/wage_pc` repository | commit `a2307960bbb4d6f756704b33bf50d504b99dec9b` | `main_Wage_PC_Calvo_Rotemberg.m`, `compute_Rotemberg_parameter.m` | paper Table 2 and equations (2.22)-(2.23) mapping | not executed |
| `BP-CODE-WELFARE-CURRENT` | repository named in the published article and maintained by coauthor Johannes Pfeifer | commit `26c21f79e4c6a6b19b18e6330edc5b23489907a4`; SHA-256 `be99a5d1...` | same-slope composite rule, parameter block, slope mapping, order-2 welfare calls, efficient runner graph | current corrigendum-aligned Tables 4-6 implementation witness | not executed |
| `BP-CODE-WELFARE-PRE` | same repository immediately before correction | commit `05a8f0aac524434f4e83aaeeed3460a6fabc1bb3`; SHA-256 `403abc54...` | strict and flexible cross-weight composite rules | historical/pre-fix witness that also matches Gali equation (36) weights | not executed |
| `BP-CODE-FIX` | public GitHub commit | `ed412266ddbd417722619514f1216b4e366aeb80` | two exponent swaps plus correction note | exact code-change provenance; not mathematical authority | metadata/patch only |
| `BP-CODE-IRF` | same author-designated repository | commit `26c21f79...`; model blob `8c32dc99...` | Figure 1 runner and monetary-policy model | optional first-order dynamics branch | not selected as first runtime target; not executed |

The repository identity is stronger than the Hansen pilot's third-party code
route, but author provenance does not certify mathematical correctness or
runtime reproducibility. In particular, `current` means current upstream
state, not scientifically adjudicated target truth.
