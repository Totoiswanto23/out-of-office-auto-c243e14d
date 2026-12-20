"""Write a one-line out-of-office email auto-reply.

The bounty caps the reply at 200 characters on a single line; the
program validates both limits before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "I'm out of office until Monday, doing absolutely nothing at a "
    "professional level; if it's urgent, congratulations — it's now "
    "someone else's emergency."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
