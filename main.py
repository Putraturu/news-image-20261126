#!/usr/bin/env python3
"""Copy the shipped entry.png into OUT_DIR (default /output)."""

import os
import shutil
from pathlib import Path

source = Path(__file__).resolve().parent / "entry.png"
destination_dir = Path(os.environ.get("OUT_DIR", "/output"))
destination_dir.mkdir(parents=True, exist_ok=True)
destination = destination_dir / "entry.png"
shutil.copyfile(source, destination)
print(destination)
