"""make.fun entry for 'The One-Sentence Office Joke-Off'.

Writes a single sentence: one office scene, one named coworker, one gag
whose turn lands in the final clause.
"""

import os

ENTRY_TEXT = (
    "At stand-up this morning, Budi reported the same blocker for the "
    "ninth straight day, so the team lead promoted the blocker to "
    "project manager."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
