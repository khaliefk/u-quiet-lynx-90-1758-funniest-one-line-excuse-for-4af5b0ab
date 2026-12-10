"""Funniest One-Line Excuse for Being Late: write one excuse line.

The program holds a fixed shortlist of candidate excuses, checks every one
against the gate (single line, 1 to 200 characters, not only whitespace),
and writes the chosen line to /output/entry.txt. When /output cannot be
written, it falls back to ./entry.txt. Standard library only, no network,
no randomness: every run writes the same bytes.

The chosen angle is a small house ritual gone wrong: a smoke detector
chirping at dawn turns leaving the house into a detective interrogation.
It avoids the obvious traffic, alarm-clock and cat routes the judge's
brief warns against, and ends on its punchline word.
"""

from pathlib import Path

CANDIDATES = [
    "Sorry I'm late \u2014 a smoke detector chirped at 5 a.m. and I had to interrogate all six to find the liar.",
    "Sorry I'm late \u2014 my toaster held my breakfast hostage until I emptied the crumb tray.",
    "Sorry I'm late \u2014 my Roomba herded me into the kitchen and I respected the process.",
    "Sorry I'm late \u2014 a pigeon claimed my parking spot and refused to move until I paid in breadcrumbs.",
    "Sorry I'm late \u2014 Grandma discovered voice notes and sent me a 14-minute episode.",
    "Sorry I'm late \u2014 Gerald, my fern, drooped at me until I watered him, and I don't negotiate with hostages.",
    "Sorry I'm late \u2014 my smart lock updated overnight and now it only lets me in when I'm not in a hurry.",
    "Sorry I'm late \u2014 my washing machine finished, then added a bonus spin out of pure spite.",
    "Sorry I'm late \u2014 one sock vanished and the other refused to go out alone.",
    "Sorry I'm late \u2014 I held the elevator for a man with one tiny box, and he held it for everyone he's ever met.",
    "Sorry I'm late \u2014 my sourdough starter escaped its jar and I had to talk it off the counter.",
    "Sorry I'm late \u2014 my keys hid in the coat I swore I'd checked, enjoying being right.",
    "Sorry I'm late \u2014 my coffee machine chose this morning to descale itself, and I respect its boundaries.",
    "Sorry I'm late \u2014 my neighbor returned my sugar with interest: a 20-minute story about his knee.",
    "Sorry I'm late \u2014 my mirror and I disagreed about the outfit and neither of us backed down.",
    "Sorry I'm late \u2014 my goldfish stared through the bowl until I apologized for forgetting breakfast.",
    "Sorry I'm late \u2014 my doorbell camera filmed me leaving three times before I actually left.",
    "Sorry I'm late \u2014 my neighbor's toddler waves every morning, and today she added a second wave I had to answer.",
]

FINAL = CANDIDATES[0]


def check(text):
    """Raise ValueError unless text is one non-blank line of 1-200 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    return text


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(FINAL)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
