"""Real-Life Patch Notes: The Comedy Changelog — entry generator.

Writes one line, a software patch note for a bug in real life, to
/output/entry.txt with no trailing newline.

The joke: everyone has walked into a room and instantly forgotten why.
Framed as a shipped fix — the task wiped, the user left standing there
buffering — in the terse register of a real release note.
"""

import os

ENTRY = (
    "v3.0.1: fixed a bug where walking into a room wiped the user's "
    "current task and left them standing there buffering."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
