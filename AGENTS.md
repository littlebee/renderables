# AGENTS.md

Operational guidance for agents working in this repository.

## Scope

- Repository root: the directory containing this file (the checked-out repository root).
- Agents may read/write freely within the repository root directory tree.

## User-Specified Rules

- Do not run `git commit` or `git push` without explicit user consent.
- Before running Python commands, activate the Conda environment:
  - `conda activate basic_bot`
- For installs, use module-invocation form instead of `pip`/`pip3` directly:
  - `python -m pip ...`
- Do not run any package install command unless the user explicitly approves first.

## Command Conventions

- Prefer `python -m <tool>` when available (for example: `python -m pytest`, `python -m mypy`, `python -m build`).
- Avoid relying on globally-resolved binaries when a Python module entrypoint is available.

## Install Workflow

- Before installation, state the exact command and ask for user consent.
- If sandbox/network policy blocks agent-side installation, provide the exact command for the user to run in iTerm and continue after confirmation.

## Packaging/Project Context

- Package layout is `src/renderables/` with tests in `tests/`.
- Documentation stack includes MkDocs, MkDocs Material, and pydoc-markdown.
