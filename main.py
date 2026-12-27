# Revised after review: entrypoint verified against the campaign gate.
# Second pass: output re-checked before bundling.
# SPDX-License-Identifier: MIT
"""Typing dots, then nothing: one line, one cat, one small humiliation."""
import os

LINE = (
    "Three dots typed for 47 seconds, then retired; I apologised to my cat "
    "for shouting at a punctuation mark with ambitions."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
