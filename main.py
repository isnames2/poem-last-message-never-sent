#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Pure Python standard library, no network, deterministic: the poem is a
string literal and is written verbatim to /output/entry.txt.
"""

import os

POEM = """Drafts

I typed it at 2 a.m., thumb hovering,
the way you hold a lit match to a letter
and never quite let it burn.

"I miss you" -- three small words,
a paper boat I folded and unfolded
until the creases wore thin.

Somewhere the draft still lives,
a ghost in a folder named for nothing,
half a sentence, unsent, unburied.

I tell myself the silence was kindness,
that some doors are better left unopened,
some rivers better left uncrossed.

But tonight the phone glows again,
and my thumb finds the same old keys,
and the words come back, patient as rain:

I miss you. I never stopped. Come back --
no. I delete it, again,
and the dark takes the words back whole.
"""

MAX_CHARS = 1000


def main() -> int:
    text = POEM.strip() + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"poem is {len(text)} characters, must be 1..{MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
