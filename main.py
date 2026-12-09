#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line to /output/entry.txt: a complete tiny story about Eli
and the rose his wife planted. The line has to earn its place against the
judge's brief, so the program checks the story before it writes it:

* one line, 1-240 characters (the gate);
* a named character in it (Eli);
* a turn — something changes between the first words and the last
  (a rose he was sure was dead blooms);
* an ending that lands — the last clause reframes everything before it
  (it was never about keeping the rose alive, only about showing up).
"""

import os

STORY = (
    "Eli watered the rose his wife had planted every morning for three years, "
    "sure it was dead, and the spring it bloomed, he finally understood: she "
    "had never asked him to keep it alive \u2014 only to keep showing up."
)

LIMIT = 240

# The story's load-bearing words. Each one has to be present, or the line
# stops being the story it claims to be: without Eli there is no character,
# without the bloom there is no turn, without the final clause there is no
# ending that reframes the rest.
REQUIRED = ("Eli", "bloomed", "keep showing up")


def check_story(text):
    """Return a list of problems with the story, empty when it is sound."""
    problems = []
    if not text.strip():
        problems.append("story is empty")
    if len(text) > LIMIT:
        problems.append(
            "story is %d characters, over the %d limit" % (len(text), LIMIT)
        )
    if "\n" in text or "\r" in text:
        problems.append("story must be a single line")
    if text != text.strip():
        problems.append("story must not start or end with whitespace")
    for word in REQUIRED:
        if word not in text:
            problems.append("story is missing %r" % word)
    # A whole tiny story needs a character, a turn and an ending. The turn
    # sits between the setup and the close: the bloom has to come after the
    # years of watering, and the reframing close has to come last.
    if "bloomed" in text and "watered" in text:
        if text.index("bloomed") < text.index("watered"):
            problems.append("the turn must come after the setup")
    if "keep showing up" in text and not text.rstrip(".").endswith(
        "keep showing up"
    ):
        problems.append("the ending must land on the final words")
    # Economy, the judge's fourth criterion: a fragment is not a story, and
    # filler words cost the story something. The line has to carry a full
    # idea (at least 100 characters and 20 words) with no filler in it.
    if len(text) < 100 or len(text.split()) < 20:
        problems.append("story is too short to hold a whole tiny story")
    for filler in ("very", "really", "just", "quite", "actually"):
        if " %s " % filler in " " + text.lower() + " ":
            problems.append("story carries filler %r" % filler)
    return problems


def main():
    problems = check_story(STORY)
    if problems:
        raise SystemExit("story failed its checks: " + "; ".join(problems))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY + "\n")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != STORY + "\n":
        raise SystemExit("entry.txt does not match the story after write")
    print("wrote %d characters to /output/entry.txt" % len(STORY))


if __name__ == "__main__":
    main()
