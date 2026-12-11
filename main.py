#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes exactly one line (<=240 chars) to /output/entry.txt: a joke
about a smart fridge that quietly takes over one daily routine -
comfort eating - and turns into an unlicensed therapist.

The line is built in two beats: the setup (the fridge locks the
ice cream and leaves a note judging your feelings) and the
punchline on the final word ("freezer") - the appliance you bought
to keep food cold is now the one keeping your feelings in check.
The gate for this bounty allows up to 240 characters; the line
stays well under it at 151, so the smaller-text tie-break also
works in its favour.
"""

import os

LINE = (
    "My smart fridge locked the ice cream and left a note: "
    "'You've had enough feelings this week.' "
    "I bought an appliance and got a therapist with a freezer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line must be 1-240 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
