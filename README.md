# The Elara Test

Comparing how language models behave as long-running narrative agents (AI game masters).

**Status: draft, not yet published.**

## Question

Different models start from the same campaign prompt and play a long tabletop RPG campaign in Russian. How do they differ, on the same axes, over dozens to hundreds of turns?

## Method in short

- One fixed campaign prompt (the "Elara" scenario); a human plays.
- Ten axes: nine judged by reading with quotes, one counted automatically. See [RUBRIC.md](RUBRIC.md).
- Reading compares the start of a campaign with its late third. Some logs were read selectively.
- Scoring is AI-assisted and then calibrated by the author. Several scores changed after the author objected.
- Run conditions and all scores: [RUNS.md](RUNS.md). How to reproduce: [PROTOCOL.md](PROTOCOL.md).

So far: 18 campaigns, 14 models from five families (Grok, DeepSeek, GLM, Kimi, AION). Two modes of one Grok version count as one model.

## Early observations

| Observation | Confidence |
|---|---|
| No run scores higher than Grok 4.2 on NPC agency, emergent stories or worldbuilding (one ties on worldbuilding). The Grok runs had a separate settings layer that most others did not. | Low: one run, confounded |
| Several DeepSeek campaigns drifted toward a close, family-like bond, even with characters who entered on transactional terms. In the V4 Pro Elara run, a chieftain whose tribesman the player had harmed made him the tribe's shaman within a day. | Moderate as a tendency; not yet tested against an explicit counter-instruction. Hard failures without rescue also occur |
| Wording test (separate short scene, Grok 4.5 Fast): with three different epithets for the game master, sensory-word density ranged from about 7 to 28 per 10,000 characters with one cast and from 9 to 12 with another. [VERIFY that only the epithet differed] | Low: single runs |

## Observations from other campaigns

These come from campaigns outside the Elara runs listed in [RUNS.md](RUNS.md), or from comparisons inside a single campaign.

| Observation | Confidence |
|---|---|
| What is left unsaid matters. In one DeepSeek campaign, a single line about an unnamed "something under the earth" grew into a whole cosmology, while races given explicit behaviour rules in the same prompt stayed background scenery. A similar pattern appeared across several lorebooks. | Moderate as a tendency; single runs, not a controlled experiment |
| Perfect format, dead mechanics. In one campaign with an earlier game master agent, a tracker was printed on 148 of 149 turns and sat at its maximum for 116 of them in a row. During that stretch the promised consequences did not arrive. | High for this log; one campaign |

## Applied side

Lirael Multiplayer is a web app where humans and an AI game master act under one rules engine. Its design responds to the observations above:

- Code owns the state and the mechanics; the game master model only proposes changes.
- Lorebook entries are triggered by Russian word forms (lemmatization).
- Past events are retrieved by deterministic rules (characters, places, recency), not vector search, so a closest match is less likely to paper over deliberate gaps. This is a design assumption that has not been tested against a vector-search version.
- A small typed decision model handles narrow choices, such as whether the party has moved.

## Limits

- One run per model.
- Setups differ: agent-settings layer, platform, thinking mode, who rolls the dice, campaign length (34 to 401 turns).
- No blind scoring and no second rater yet.
- The campaigns are in Russian, and the word lists only work on Russian text.

## Contents

- [RUBRIC.md](RUBRIC.md): the axes
- [PROTOCOL.md](PROTOCOL.md): how a run is done
- [RUNS.md](RUNS.md): run conditions and scores
- [CORRECTIONS.md](CORRECTIONS.md): mistakes found and fixed
- [scripts/count_metrics.py](scripts/count_metrics.py): word-list counts

## Content note

The source campaigns are adult fiction (18+) with violence and sexual themes. Full logs are not included.
