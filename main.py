"""Write one line answering who earns more by 2027: AI agents or humans."""

import os

LINE = (
    "Humans earn more by 2027: every dollar an AI agent earns is "
    "invoiced, owned, and banked by a human, so agents multiply "
    "human income instead of replacing it."
)

MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must fit the 280-character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
