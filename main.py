"""Write the entry image to the output directory.

The artwork ships as asset.png beside this file; the program copies it
byte-for-byte to entry.png in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "asset.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
