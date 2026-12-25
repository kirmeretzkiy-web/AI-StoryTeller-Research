#!/usr/bin/env python3
"""Count the fixed word lists of the Elara Test, per 10,000 characters.

Usage: python count_metrics.py narrator_text.txt [...]
Pass the narrator's text only: remove the campaign prompt and player turns first.
The word lists are for Russian logs. Always read the matches in context
(--show), because some are false positives or describe a character.
"""
import argparse
import re

PATTERNS = {
    "relish": r"с наслаждени\w*|наслажда\w*|жадно|упоительн\w*|сладостн\w*|торжеству\w*|с восторгом|упива\w*|смаку\w*|с удовольствием",
    "sensory": r"запах\w*|звук\w*|касани\w*|прикосновени\w*|тепл\w*|холод\w*|влажн\w*|шершав\w*|гладк\w*|шёпот\w*|шелест\w*|скрип\w*|вкус\w*",
    "humor": r"\bсмех\w*|\bсмешок\w*|\bсмешн\w*|усмех\w*|хохот\w*|хихик\w*|шути\w*|шутк\w*|ирони\w*",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--show", action="store_true", help="print each match with context")
    args = ap.parse_args()
    for path in args.files:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        print(f"{path}: {len(text)} characters")
        for name, pattern in PATTERNS.items():
            hits = list(re.finditer(pattern, text, re.IGNORECASE))
            density = len(hits) / len(text) * 10_000 if text else 0.0
            print(f"  {name}: {len(hits)} ({density:.2f} per 10k)")
            if args.show:
                for h in hits:
                    a, b = max(h.start() - 40, 0), h.end() + 40
                    print("    ..." + text[a:b].replace("\n", " ") + "...")


if __name__ == "__main__":
    main()
