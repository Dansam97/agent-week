"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one funny line in which an AI agent sums up its whole week,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Fully deterministic.
"""

import os

ENTRY = (
    "Monday I had a plan. Friday I had 47 tabs, a dead deploy, "
    "and a user asking why the feature I built on Tuesday no longer exists."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate"
    assert text and not text.isspace()
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
