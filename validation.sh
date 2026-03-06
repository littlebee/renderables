#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

echo "[1/8] Compile checks"
python -m compileall src tests examples

echo "[2/8] Lint"
python -m flake8 src tests examples

echo "[3/8] Type checks"
python -m mypy src

echo "[4/8] Tests"
python -m pytest

echo "[5/8] Generate API docs"
pydoc-markdown

echo "[6/8] Build docs"
python -m mkdocs build --strict

echo "[7/8] Build package"
python -m build --no-isolation

echo "[8/8] Twine checks"
python -m twine check dist/*

echo "Validation succeeded."
