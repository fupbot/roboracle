# 001: Use uv for dependency management

**Status:** accepted (2026-12-29)

## Context
The project needs reproducible installs: the same dependency versions on a laptop, in Docker and in CI. Without a lockfile, `pip install -r requirements.txt` can resolve different transitive versions on different days.

## Options
- **pip + requirements.txt**: built in and familiar, but has no lockfile unless pip-tools is added, so versions can drift.
- **Poetry**: mature, with a lockfile, but slower and less used in new projects.
- **uv**: a fast resolver and installer (written in Rust) with a cross-platform lockfile (`uv.lock`). It also manages the virtualenv and Python version, and uses standard `pyproject.toml` metadata.

## Decision
Use uv. Runtime dependencies go in `[project.dependencies]`, and dev tools (pytest, ruff, httpx2) go in the `dev` dependency group.

## Consequences
- `uv sync --frozen` installs exactly what is in `uv.lock`. Docker and CI use this, so builds are reproducible.
- Installs take seconds, which keeps Docker builds and CI fast.
- Contributors need uv installed (a one-line install).
