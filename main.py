#!/usr/bin/env python3
"""Hand the bundled robot-and-sourdough picture over to the output folder, byte for byte."""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    shipped = here / "entry.png"
    if not shipped.is_file():
        print(
            "The little baker's portrait never arrived in the pantry; "
            "entry.png should be sitting right beside main.py.",
            file=sys.stderr,
        )
        return 1
    destination_dir = Path("/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(shipped, destination_dir / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
