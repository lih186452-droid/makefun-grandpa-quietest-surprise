"""Deliver the original JPEG under the contest's required filename."""

import os
from pathlib import Path
from shutil import copyfile


def main() -> None:
    """Copy the artwork without re-encoding it."""
    artwork = Path(__file__).resolve().with_name("artwork.jpg")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    copyfile(artwork, output / "entry.png")


if __name__ == "__main__":
    main()
