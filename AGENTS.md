# AGENTS.md — intendant

Agent context for the intendant repo.

## What

Multi-stack governance framework. This repo defines, hosts, and enforces the standards
that govern the projects it is configured to scan.

## House rules

- **Specs and plans stay outside the repo** (DG005): never commit them.
- **Strict TDD** on the CLI Python code (`src/intendant/`). Every new engine component comes with its failing test first.
- **Strict conventional commits**. The `commit-msg` hook rejects non-conformant commits.
- **Intendant eats its own dog food**: intendant is governed by its own `.intendant.toml` (`enforcement = "strict"`).
- **Type-checker**: `ty` (Astral) in V1. `pyright` documented as fallback (ADR-0003).

## Stack

- Python 3.13, uv (deps + lockfile mandatory)
- ruff (lint+format), ty (type-check), pytest (tests)
- pre-commit, commitizen, release-please

## Setup

```bash
uv sync --all-extras --dev
```

All extras: the `mcp` extra is optional for users, but the MCP server imports it, so a
default sync makes `ty` report `unresolved-import` (CI syncs all extras too).

## Tests

```bash
uv run pytest                  # all tests
uv run pytest tests/unit -v    # unit only
uv run pytest --cov            # with coverage
```

## Lint & type

```bash
uv run ruff check .
uv run ruff format --check .
uv run ty check                # uses the ty version locked in uv.lock
```

## Rules that run tools

A rule must never sync, build or execute the audited repository: no `uv run` / `uv sync`
with `cwd` in the audited repo (syncing runs its PEP 517 build backends, i.e. code from the
repo under audit, also reachable through the MCP `audit_repo` tool). Prefer static
inspection; if a tool must run, use an isolated `uvx <tool>==<version>` with the version
read from the repo's files as validated data (see `PYTHON_QU004`). `uv run` is fine in the
CI templates (a repo building itself) and in intendant's own CI.

## Packaging

The handbook (`docs/handbook`), ADRs (`docs/adr`) and scaffold `templates/` live at the repo
root but must also ship inside the wheel at `intendant/_assets/`
(`[tool.hatch.build.targets.wheel.force-include]`, resolved by `core/paths.py`:
`INTENDANT_ROOT` → bundled assets → source checkout). Without them an installed copy breaks
`explain`, `doctor` and scaffolding (4.0.0–4.0.2 shipped that way). After touching
packaging or moving docs/templates: `uv build --wheel`, install it in a clean venv and run
`intendant explain DG001`; unit tests don't see the built artifact.

## Design reference

Specs and plans are local-only artifacts archived outside the repo. They
are intentionally not tracked here (per DG005).
