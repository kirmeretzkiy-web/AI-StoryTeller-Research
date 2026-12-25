I'm Kyrylo, an independent researcher working on context engineering for long-running AI agents: what goes into a model's context, how it is worded, and how that shapes behaviour over hundreds of turns. My testbed is Russian-language tabletop RPG campaigns run by an AI game master.

**The Elara Test.** Different models start from the same campaign prompt and are compared on the same ten axes, including voice, NPC agency, emergent stories, worldbuilding, durability of consequences and world simulation. So far: 18 campaigns of 34 to 401 turns, 14 models from five families (Grok, DeepSeek, GLM, Kimi, Aion). Nine axes are judged by close reading with quotes, AI-assisted and calibrated by me; one is counted automatically.

**What you leave unsaid matters.** In one campaign, a single line about an unnamed "something under the earth" grew into a whole cosmology, while races given explicit behaviour rules in the same prompt stayed background scenery.

**Perfect format, dead mechanics.** In another, a tracker was printed on 148 of 149 turns and sat at its maximum for 116 of them in a row, while the promised consequences did not arrive.

**A family habit.** In several DeepSeek campaigns, relationships drifted toward a close, family-like bond, even with characters who entered on purely transactional terms. In the V4 Pro Elara run, a chieftain whose tribesman the player had harmed made him the tribe's shaman within a day.

**One word moves behaviour.** In a short fixed scene, changing one epithet for the game master moved sensory-word density between about 7 and 28 per 10,000 characters with one cast, but only between 9 and 12 with another. These are single runs.

**Applied side.** In Lirael Multiplayer, humans and AI act under one rules engine in different roles. Code owns dice, state and mechanics; the game master model narrates and only proposes changes. Past events are retrieved by deterministic rules, not vector search, to leave deliberate gaps open, and a small typed decision model handles narrow choices. In principle human and AI roles could be swapped. That is not built yet.

**Approach.** The game master is defined mainly by identity and values. I have compared this design with the ideas behind Constitutional AI; I work at the prompt level and do not train models.

**Current limits:** one run per model, no blind scoring yet, and setups that differ (for example, the Grok runs had an extra settings layer).

**What a research term would support:** repeated runs, matched setups, blind scoring, and a public English repository with the protocol, scripts and selected logs. Some of my runs have already been on Venice.

**Where to see it:** https://github.com/kirmeretzkiy-web/AI-StoryTeller-Research, https://www.linkedin.com/in/kyrylo-meretskyi-15906921b/
