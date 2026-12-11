"""Deterministically emit the 2027 Bitcoin and AI agents prediction entry.

Reads ``line.txt`` from this script's directory and writes it unchanged to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with
world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def main() -> None:
    """Copy line.txt beside this script into the configured output directory."""
    # Resolve relative to main.py so execution works from any working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Resolve target directory (env override or default) and ensure it exists.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes verbatim to preserve exact UTF-8 encoding and trailing newline.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())

    # Grant 0644 (world-readable) permissions regardless of the ambient umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
