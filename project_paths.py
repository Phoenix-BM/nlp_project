"""Resolve CLI paths relative to the movable project directory."""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent


def project_path(value: str | Path) -> Path:
    """Normalize a path relative to PROJECT_ROOT, including absolute inputs."""
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return Path(os.path.relpath(path.resolve(), PROJECT_ROOT))


def use_project_root() -> None:
    os.chdir(PROJECT_ROOT)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        raise SystemExit("Usage: python project_paths.py PATH")
    print(project_path(sys.argv[1]))
