#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

echo "[1/9] Compile checks"
python -m compileall src tests examples

echo "[2/9] Lint"
python -m flake8 src tests examples

echo "[3/9] Type checks"
python -m mypy src

echo "[4/9] Build package"
python -m build --no-isolation

WHEEL_FILE="$(ls -1 dist/*.whl | head -n 1)"

echo "[5/9] Tests (against built wheel)"
PYTHONPATH="$WHEEL_FILE" python -m pytest

echo "[6/9] Generate API docs"
python -m pydoc_markdown.main

echo "[7/9] Build docs"
python -m mkdocs build --strict

echo "[8/9] Twine checks"
python -m twine check dist/*

echo "[9/9] Import sanity check (built wheel)"
PYTHONPATH="$WHEEL_FILE" python - <<'PY'
import renderables
print(renderables.__file__)
PY

echo "Validation succeeded."
