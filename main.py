#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent — entry for make.fun
competition u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.

Writes ONE original poem, in English, about the last message the writer
never sent — typed at 2 a.m., kept in drafts, never sent — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, no network. The program writes only
the poem: no extra files, and it never writes into the repository
directory (the sandbox mounts the repo read-only; writing there would
fail the run). If the output directory cannot be written, the program
reports the failure and exits non-zero instead of crashing with a
traceback.
"""

import os
import sys

POEM = (
    "At 2 a.m. I typed it.\n"
    "Three words. Then I watched the cursor blink \u2014\n"
    "blink, blink \u2014 and let them go dark.\n"
    "\n"
    "My thumb knew the way to Send\n"
    "the way a mouth knows a name\n"
    "it has sworn never to say.\n"
    "\n"
    "All day the draft rides in my pocket,\n"
    "a small warm animal, breathing.\n"
    "It asks for nothing. It only waits\n"
    "for the one tap that would set it free\n"
    "and end it.\n"
    "\n"
    "Some nights I open it just to look.\n"
    "The words are still there, patient as winter,\n"
    "still mine, still unsent.\n"
    "\n"
    "I tell myself silence is kinder.\n"
    "I tell myself you never needed to know.\n"
    "But my phone lights up at nothing now \u2014\n"
    "a moth at the window, knocking,\n"
    "knocking for a message that will never come."
)

MAX_CHARS = 1000


def main() -> int:
    text = POEM
    count = len(text)  # Unicode code points
    if count < 1 or count > MAX_CHARS:
        print(f"entry.txt would be {count} characters, outside 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt would be only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"cannot read back {path}: {exc}", file=sys.stderr)
        return 1
    if written != text:
        print("entry.txt read-back does not match the poem", file=sys.stderr)
        return 1
    print(f"wrote {path} ({count} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
