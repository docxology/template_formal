# Verification — template_formal

## Standalone checks

Use Python 3.14 or 3.15 from the standalone root. The demo writes data
and figures under `output/`.

```bash
uv sync --locked --extra dev
make test
uv run --no-sync python scripts/02_run_analysis.py
uv run --no-sync python .github/checks/render_manuscript.py --root . --validate-only
```

[CI](../.github/workflows/ci.yml) syncs the locked development environment on
Python 3.14 and runs [`make test`](../Makefile). That target runs
`python -m unittest tests/test_repository_standard.py -v` and
`python -m compileall -q src tests` through `uv run --no-sync`.
The [manuscript workflow](../.github/workflows/manuscript-validation.yml)
renders Markdown from `docs/manuscript/` and verifies the rendered hashes.

## SDK checks

The [formal tool launcher](../src/template_formal/_tool_launcher.py) imports
`infrastructure`. Full-tree mypy checks those imports. Pytest also loads
the SDK during collection. After the locked sync, set `TEMPLATE_SDK_WHEEL`
to the absolute path of the approved typed [SDK wheel](../STANDALONE.md#intentional-non-standalone-dependencies)
matching `tool.template.platform_version` (5.3.0).

```bash
uv pip install --python .venv/bin/python "$TEMPLATE_SDK_WHEEL"
MYPYPATH=src uv run --no-sync mypy --strict --explicit-package-bases --namespace-packages src
uv run --no-sync pytest tests/test_mypy_oracle.py -q
```

Require exit status 0. The package base keeps namespace resolution consistent
with the [oracle](../tests/test_mypy_oracle.py). Use `--no-sync` to retain
the explicitly installed wheel.

## Complete pytest suite

Prepare the [Lean and TLC tools](../formal/AGENTS.md) and authenticated
TLC provider in addition to the SDK.

```bash
uv run --no-sync pytest tests/ -q --cov=src --cov-fail-under=90
```

Check collection and coverage locally. Standalone CI does not run pytest,
strict mypy or the native formal checks.
