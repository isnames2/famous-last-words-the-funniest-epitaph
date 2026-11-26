"""Famous Last Words: The Funniest Epitaph.

Writes one tombstone epitaph of famous last words to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

EPITAPH = (
    "Here lies a man who survived ten thousand meetings. "
    "He died in a follow-up."
)
# 75 characters, inside the 1-150 gate; one line, no trailing newline.


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EPITAPH, encoding="utf-8")


if __name__ == "__main__":
    main()
