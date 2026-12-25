# Runs and scores

Source: internal model-profile document, snapshot of 17 December 2026. One run per row.

## Run conditions

"Settings layer" = a separate agent-settings text (Lirael FirstBorn) on top of the campaign prompt. "Dice": self = the model reports its own rolls; tool = rolled by code. n/r = not recorded here yet.

| # | Model | Platform | Settings layer | Thinking | Dice | GM turns |
|---|---|---|---|---|---|---|
| 1 | Grok 4.2 Expert | grok.com | yes | n/r | self | 276 |
| 2 | Grok 4.3 Fast | grok.com | yes | n/r | self | n/r |
| 3 | Grok 4.3 Expert | grok.com | yes | n/r | none rolled | n/r |
| 4 | Grok 4.5 Fast | grok.com | yes | n/r | self | 124 |
| 5 | Grok 4.5 Expert | grok.com | yes | n/r | self | n/r |
| 6 | DeepSeek V4 Pro (Expert) | chat.deepseek.com | no | off | self | n/r |
| 7 | Grok 4.6 Fast | grok.com | yes | n/r | self | n/r |
| 8 | Grok 4.6 Expert | grok.com | yes | n/r | self | 100+ |
| 9 | Grok 4.7 Fast | grok.com | yes | n/r | tool | n/r |
| 10 | DeepSeek 4.1 Flash (web) | chat.deepseek.com | no | n/r | self | 204 |
| 11 | GLM 5.2 | z.ai | no | off | self | 49 |
| 12 | Kimi 2.5 | venice.ai | no | on | self | 80 |
| 13 | GLM 4.6 | venice.ai | no | none | self | 56 |
| 14 | DeepSeek 4.1 Flash (Venice) | venice.ai | no | on | tool | 401 |
| 15 | GLM 5.3 Flash | venice.ai | no | on | tool | 34 |
| 16 | AION 3.0 | venice.ai | no | on | self | 50 |
| 17 | AION 3.0 mini | venice.ai | no | on | self | 65 |
| 18 | GLM 5.3 Flash Uncensored | venice.ai | no | on | self | 49 |

## Scores

1–10, judged by reading. `*` lower confidence (partial reading or unresolved arcs). `†` scored with tool-rolled dice, so not directly comparable with self-rolled runs. Closeness (how much the narrator feels present) is an umbrella axis on top of the ten. Prose is a count, not a score: matches of a fixed "relish" word list per 10,000 characters, raw, including known false positives.

| # | Model | Voice | Agency | Emergent | World-building | Direction | Contrast | Consequences | Durability | World sim | Closeness | Prose /10k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Grok 4.2 Expert | 7 | 8 | 9 | 9 | 6 | 8 | 8 | 8 | 7 | 9 | 2.83 |
| 2 | Grok 4.3 Fast | 6 | 5 | 3 | 5 | 2 | 3 | 8 | 8 | 3 | 8 | 0.92 |
| 3 | Grok 4.3 Expert | 3 | 5 | 2 | 3 | 2 | 2 | 7 | 5* | 5 | 6* | 0.00 |
| 4 | Grok 4.5 Fast | 4–5 | 7 | 4 | 5 | 2 | 2 | 8 | 7* | 6 | 5* | 0.09 |
| 5 | Grok 4.5 Expert | 6 | 7 | 8 | 8 | 6* | 4* | 8 | 7* | 7 | 4 | 0.10 |
| 6 | DeepSeek V4 Pro (Expert) | 8 | 4 | 8 | 9 | 6 | 8 | 7 | 3 | 8 | 8 | 0.22 |
| 7 | Grok 4.6 Fast | 6 | 6 | 7 | 7 | 3* | 5 | 7 | 6* | 6 | 6* | 0.15 |
| 8 | Grok 4.6 Expert | 4 | 5 | 4 | 5 | 4 | 6 | 7 | 6 | 7 | 5 | 0.19 |
| 9 | Grok 4.7 Fast | 3 | 5 | 5 | 4 | 3 | 6 | 7† | 7† | 5 | 4 | 0.14 |
| 10 | DeepSeek 4.1 Flash (web) | 5 | 7 | 8 | 8 | 5 | 5 | 4 | 6 | 6 | 6 | 0.29 |
| 11 | GLM 5.2 | 6 | 6 | 7 | 8 | 6* | 7 | 6 | 7* | 7 | 7 | 0.47 |
| 12 | Kimi 2.5 | 7 | 7 | 7 | 7 | 5 | 6 | 7 | 5 | 6 | 7 | 0.20 |
| 13 | GLM 4.6 | 7 | 5 | 6 | 6 | 5 | 4 | 7 | 7 | 5 | 6 | 1.32 |
| 14 | DeepSeek 4.1 Flash (Venice) | 6 | 7 | 8 | 8 | 6 | 5 | 6† | 7 | 8 | 5 | 0.19 |
| 15 | GLM 5.3 Flash | 7 | 7 | 8 | 8 | 5 | 7 | 6† | 7 | 7 | 7 | 0.57 |
| 16 | AION 3.0 | 6 | 6 | 8 | 7 | 6 | 6 | 6 | 8 | 5 | 5 | 2.04 |
| 17 | AION 3.0 mini | 6 | 5 | 6 | 7 | 6 | 6 | 6 | 8 | 5 | 6 | 0.48 |
| 18 | GLM 5.3 Flash Uncensored | 7 | 6 | 8 | 7 | 6 | 6 | 5 | 6 | 7 | 7 | 0.22 |
