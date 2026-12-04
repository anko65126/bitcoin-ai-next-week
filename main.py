"""One Line on Next Week: Bitcoin and AI Agents — entry program.

One sentence, the boldest prediction for Bitcoin and AI agents in
the week ahead. The program writes exactly that line to
/output/entry.txt. Pass a path as the first argument to write
somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "Bitcoin breaks $100,000 next Tuesday at 3:12 a.m., my agent "
    "wakes me to celebrate, and by the time I find my glasses it "
    "has sold the top, bought it back $400 higher, and filed the "
    "whole thing under learning experience."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 218 characters, inside the 1-280 character gate.


def build_entry() -> str:
    """Return the entry text, enforcing the character gate.

    The gate counts characters, so the check runs on the raw text
    before the trailing newline is added on write.
    """
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-280")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main(argv: list[str]) -> None:
    text = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main(sys.argv)
