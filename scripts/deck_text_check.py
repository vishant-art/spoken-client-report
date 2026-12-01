#!/usr/bin/env python3
"""Flag lines in a slide-text export that are hard to read aloud on a client call.

Usage:
  python3 deck_text_check.py slides.txt [more.txt ...]

Input: plain text or markdown, headings and body lines as they appear on slides.
Exit code 1 if anything is flagged, 0 if clean.
"""
import re
import sys

MONTHS = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)"

CHECKS = [
    ("VS", re.compile(r"\b(?:vs\.?|versus)\b", re.I),
     'Write "compared with" in a full sentence.'),
    ("SLASH", re.compile(r"\b[A-Za-z]{2,}\s?/\s?[A-Za-z]{2,}\b"),
     "Replace the slash with words (and, or, per)."),
    ("MONTH_RANGE", re.compile(MONTHS + r"\s?[-–—]\s?" + MONTHS, re.I),
     'Spell out: "October to February".'),
    ("JARGON", re.compile(r"\b(?:ROAS|CPA|CPM|CTR|CPC|AOV|CAC|CBO|ABO|MoM|YoY|WoW)\b"),
     "Say it in words, or explain once in brackets."),
    ("PROFIT_CLAIM", re.compile(r"\b(?:profitable|profitably|making money|in profit|pays for itself)\b", re.I),
     "Return figures are revenue. Say sales per Rs1 spent; profit needs margins."),
    ("BACK", re.compile(r"\d(?:\.\d+)?\s?x?\s+back\b", re.I),
     'Write "in sales for every Rs1 spent", not "back".'),
    ("DECIMAL_IN_SENTENCE", re.compile(r"(?<![\d.])\d+\.\d{2,}(?![\d.])"),
     "Round numbers in spoken lines; keep exact figures in charts."),
]

PCT = re.compile(r"(\d+(?:\.\d+)?)\s?%")


def is_table_row(line):
    return line.strip().startswith("|")


def check_breakdown(line):
    """If a line lists 3+ percentages with share words, they should sum to about 100."""
    vals = [float(v) for v in PCT.findall(line)]
    if len(vals) < 3:
        return None
    if not re.search(r"\b(?:split|share|of (?:the )?(?:spend|sales|orders|budget)|breakdown)\b", line, re.I):
        return None
    total = sum(vals)
    if abs(total - 100) > 1.5:
        return f"Percentages add to {total:g}%, not 100. Add a 'Not shown' or 'Other' share."
    return None


def main(paths):
    if not paths or paths[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    flagged = 0
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        for n, line in enumerate(lines, 1):
            if not line.strip() or is_table_row(line):
                continue
            for tag, rx, fix in CHECKS:
                m = rx.search(line)
                if m:
                    flagged += 1
                    print(f"{path}:{n}: {tag}: '{m.group(0)}' -> {fix}")
                    print(f"    {line.strip()[:110]}")
            msg = check_breakdown(line)
            if msg:
                flagged += 1
                print(f"{path}:{n}: BREAKDOWN: {msg}")
                print(f"    {line.strip()[:110]}")
    print(f"\n{flagged} flag(s). {'Fix and re-run.' if flagged else 'Clean. Now read every slide aloud.'}")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
