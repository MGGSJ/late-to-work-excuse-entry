"""Entry for the make.fun one-line late-to-work excuse competition.

Writes the excuse to /output/entry.txt (override the directory with
MAKEFUN_OUTPUT_DIR for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — the 8:04 elevator held its doors for a man carrying "
    "one (1) grape, then we all watched him decide it needed a napkin."
)
MAX_CHARS = 140


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} characters (limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
