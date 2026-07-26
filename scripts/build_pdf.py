"""Build the optional single-file PDF through the MkDocs PDF plugin."""
from __future__ import annotations

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main() -> int:
    command = [sys.executable, "-m", "mkdocs", "build", "--strict", "-f", "mkdocs-pdf.yml"]
    print("Running:", " ".join(command))
    return subprocess.call(command, cwd=ROOT)


if __name__ == "__main__":
    raise SystemExit(main())

