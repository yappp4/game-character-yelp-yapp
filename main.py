# SPDX-License-Identifier: MIT
"""Write the one-line Yelp review entry."""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Left me facing a tavern wall for 6 hours, "
    "returned, died in 9 seconds, and typed \"lag\"; "
    "the wall has agreed to testify."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
