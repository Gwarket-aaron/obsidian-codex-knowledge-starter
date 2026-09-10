#!/usr/bin/env python3
"""Create a private Python runtime for local document extraction."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import venv
from pathlib import Path


MODULES = ("pypdf", "docx", "pptx", "openpyxl")


def runtime_python(runtime: Path) -> Path:
    if os.name == "nt":
        return runtime / "Scripts" / "python.exe"
    return runtime / "bin" / "python"


def has_dependencies(python: Path) -> bool:
    check = subprocess.run(
        [str(python), "-c", "import sys; assert sys.version_info >= (3, 11); import pypdf, docx, pptx, openpyxl"],
        capture_output=True,
        text=True,
    )
    return check.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    vault_root = Path(args.vault_root).expanduser().resolve()
    if sys.version_info < (3, 11):
        print(json.dumps({"status": "error", "error": "Python 3.11 or newer is required."}), file=sys.stderr)
        return 1
    runtime = vault_root / ".vault-runtime"
    python = runtime_python(runtime)

    if python.is_file() and has_dependencies(python):
        print(json.dumps({"status": "ready", "python": str(python)}))
        return 0
    if args.check:
        print(json.dumps({"status": "missing", "runtime": str(runtime)}))
        return 1

    requirements = Path(__file__).with_name("requirements-vault-normalizer.txt")
    try:
        if not python.is_file():
            venv.EnvBuilder(with_pip=True).create(runtime)
        subprocess.run(
            [str(python), "-m", "pip", "install", "--disable-pip-version-check", "-r", str(requirements)],
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as error:
        print(
            json.dumps(
                {
                    "status": "error",
                    "error": "Could not create the local parser runtime or install its pinned dependencies.",
                    "detail": str(error),
                }
            ),
            file=sys.stderr,
        )
        return 1

    if not has_dependencies(python):
        print(json.dumps({"status": "error", "error": "Parser dependencies are still unavailable."}), file=sys.stderr)
        return 1

    print(json.dumps({"status": "created", "python": str(python)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
