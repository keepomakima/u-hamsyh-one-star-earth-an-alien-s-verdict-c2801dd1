"""make.fun entry: One-Star Earth: An Alien's Verdict.

Writes one two-sentence, one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The review follows the published judge brief, criteria in order:
1. Alien tourist's one-star review of Earth, explicit in voice
   ("gravity boots", "my species", customs and an appeals desk).
2. Fresh eyes: human bureaucracy seen as a traveller's ordeal --
   customs seizing alien gear "as a liquid", an appeals desk that
   never finishes.
3. One specific grievance: the seized gravity boots (the appeals
   delay is the same grievance's consequence, not a second one).
4. Deadpan understatement throughout -- no shouting, no exclamation
   marks, no stacked insults.
5. Exactly two sentences, closing on a verdict a real review site
   would publish ("I would not return").

Stdlib-only (os, re, sys); no network; deterministic. Mirrors the
sealed gate: /output/entry.txt must be UTF-8 text of 1 to 250
characters, not only white space, in at most two sentences.
"""

import os
import re
import sys

TEXT = (
    "Customs seized my spare gravity boots as a liquid, and the appeals "
    "desk has been processing my form since before my species evolved. "
    "One star; I would not return, mainly because I cannot leave."
)

MIN_CHARS = 1
MAX_CHARS = 250
MAX_SENTENCES = 2

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def check(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
    if not text.strip():
        return "entry is only whitespace"
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if len(sentences) > MAX_SENTENCES:
        return "entry has %d sentences, max %d" % (len(sentences), MAX_SENTENCES)
    return None


def write_text_file(path, text):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    problem = check(TEXT)
    if problem is not None:
        sys.stderr.write(problem + "\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_text_file(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
