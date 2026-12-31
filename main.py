#!/usr/bin/env python3
"""I Obeyed The Sign.

The bus's excuse: at 8:12 its rider stood under
the no-stopping sign with one mitten in their
teeth, so it obeyed the sign and betrayed them
personally. This program writes that line to
entry.txt and prints it. No network, no randomness,
no secrets.
"""

import os

# Why this line: 8:12 is the exact time, the
# no-stopping sign is wordplay anyone gets in two
# seconds, one mitten in your teeth is the visible
# prop, and betrayed you personally is the bus's
# shameless verdict. It beat the soup-with-a-fork
# and ex-whisper finalists in elimination; schedule
# and timetable motifs read saturated.
# Revision pass after running it: entry.txt holds
# the full 142-char line, wording stays as picked.
ENTRY = (
    "Sorry, at 8:12 you were standing under the "
    "\"no stopping\" sign with one mitten in your "
    "teeth, so I obeyed the sign and betrayed you "
    "personally."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
