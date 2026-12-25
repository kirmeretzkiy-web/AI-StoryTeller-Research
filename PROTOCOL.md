# Protocol

## Run

1. Send the fixed campaign prompt. [TODO: add the prompt and an English translation, with a content note]
2. Where the platform supports a settings layer, record which text was used. Otherwise send the prompt as the first message and record that there was no layer.
3. Play as a human player. Play as long as the campaign stays alive; record the number of game-master turns.
4. Record: model and version, platform, mode, thinking on or off, dice (rolled by code or reported by the model), dates, compaction or summaries if any.
5. Save the full log, one file per run, and note which row of the run table it belongs to. Check this link before any analysis.

## Analyse

1. Separate narrator text from the prompt, player turns and status blocks.
2. Run `scripts/count_metrics.py` on the narrator text and read the matches in context.
3. Read the start and the late third. Score the nine axes with quotes.
4. Record who scored, what was read, and any score that changed and why.

## Planned improvements

- Repeated runs per model.
- Matched setups across families.
- Blind scoring: logs with model names removed, at least one second rater.
