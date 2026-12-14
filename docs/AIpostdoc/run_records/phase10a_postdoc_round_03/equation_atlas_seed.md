# Equation-By-Equation Model Atlas Seed

Date: 2026-05-16T22:32:37+05:00
Status: research seed, not complete atlas.

The seed is built from local `pdftotext` extraction of the durable BGS PDF and static YAML line
inspection. It is not a replacement for page crops. It is a research tool for deciding where page
review and primitive derivation are needed.

| Equation | Economic object | Paper text status | Text snippets found | YAML candidates | Next Phase 10a action |
| --- | --- | --- | ---: | --- | --- |
| `C52` | household Euler/SDF | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C53` | deposit/labor household condition | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C54` | household condition | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C55` | capital portfolio condition | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C56` | government-bond portfolio condition | paper_text_witness_found | 2 | L35: ~ pac*BH*bh = (RB/R)*(rb(+1)-rd) | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C57` | habit/growth normalization | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C58` | real-side normalization | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C59` | real-side normalization | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C60` | real-side equation | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C61` | real-side equation | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C62` | capital/utilization equation | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C63` | capital/utilization equation | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C64` | marginal product/factor condition | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C65` | production/factor condition | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C66` | resource/marginal-cost condition | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C67` | price Phillips curve | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C68` | wage Phillips curve | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C71` | banker incentive/leverage condition | paper_text_witness_found | 1 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C75` | banker SDF sign object | paper_text_witness_found | 1 | L64: ~ omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu) | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C76` | old-banker net-worth law | paper_text_witness_found | 1 | L66: ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C77` | new-banker entry law | paper_text_witness_found | 1 | L58: ~ nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + rk(+1)*RK - rd*R); L68: ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1))) | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |
| `C80` | lower-bound/OBC policy condition | paper_text_witness_found | 2 | none in seed | use page crop/manual transcription if text witness is weak; map YAML candidate only under explicit symbol assumptions |

## Interpretation

This seed demonstrates that a model atlas can be made automatic, but also why a ResearchAssistant
page-crop tool is needed: several important labels require visual witnesses rather than raw
`pdftotext`.
