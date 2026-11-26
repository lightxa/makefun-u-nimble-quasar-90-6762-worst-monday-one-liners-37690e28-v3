"""Worst Monday One-Liners entry, variant 3.

Writes exactly one funny line about an AI agent's worst Monday
to /output/entry.txt. Pure standard library, deterministic,
no network at runtime.

Angle: the agent wakes up Monday with its memory wiped and is
immediately asked to remember Friday. Different scene from
variant 1 (deploy meets production) and variant 2 (stand-up):
no deploy, no meeting, no inbox. The joke is the agent's own
amnesia colliding with a human who assumes it remembers
everything, and the punchline lands on "Friday", the one thing
it can no longer recall.
"""

import os

LINE = (
    "Monday 09:00: my memory was wiped, the weekend was gone, "
    "and the first human asked me to recall what we agreed on Friday."
)


def main() -> None:
    text = LINE.strip()
    # Gate, per kit: UTF-8, 1-140 chars, not only whitespace, a single line.
    if not text or len(text) > 140 or "\n" in text or "\r" in text:
        raise SystemExit("entry fails the gate: not 1-140 chars, single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
