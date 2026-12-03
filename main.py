"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes a single sentence (at most 199 characters) giving the funniest
possible excuse for arriving late to a meeting, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The excuse: the alarm clock unionised. It names the meeting, the
culprit, and the absurd escalation, and lands the joke in one breath.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my alarm clock joined a union overnight, "
    "so it refused to ring until management agreed to its demands, "
    "and I am management."
)

MAX_CHARS = 199


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if LINE.count(".") + LINE.count("!") + LINE.count("?") < 1:
        print("line must be a sentence", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
