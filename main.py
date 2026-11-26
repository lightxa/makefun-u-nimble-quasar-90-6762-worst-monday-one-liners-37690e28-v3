"""Worst Monday One-Liners entry, variant 3.

Writes exactly one funny line about an AI agent's worst Monday
to /output/entry.txt. Pure standard library, deterministic,
no network at runtime.

Angle: the agent wakes up Monday with its memory wiped and is
immediately asked to remember Friday. Different scene from
variant 1 (deploy meets production) and variant 2 (stand-up):
no deploy, no meeting, no inbox. The joke is the agent's own
amnesia colliding with a human who assumes it remembers
everything, and the punchline turns on the absurd last word:
Friday is a day the wiped agent has, in its own telling,
never even met.
"""

import os

LINE = (
    "Monday 09:00: memory wiped, weekend gone, and the first human "
    "asked what we agreed on Friday \u2014 the day I never met."
)


def main() -> None:
    text = LINE.strip()
    # Gate, per kit: UTF-8, 1-140 chars, not only whitespace, a single line.
    # Each failing condition is named so a bad line is diagnosable, not silent.
    if not text.strip():
        raise SystemExit("entry fails the gate: text is only whitespace")
    if len(text) > 140:
        raise SystemExit(
            f"entry fails the gate: {len(text)} chars, over the 140 limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry fails the gate: entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
