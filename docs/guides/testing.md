# Testing

From the standalone root, reproduce the Python 3.14 CI job with the locked
development dependencies.

```bash
uv sync --locked --extra dev
make test
```

[`make test`](../../Makefile) runs the repository-standard unittest module
(`tests/test_repository_standard.py`) and `compileall` on `src` and `tests`.
Run the full pytest suite and strict type check separately using the
[verification guide](../verification.md). Both full-tree mypy and pytest
collection require the matching typed SDK. The complete suite also needs
the native Lean and TLC tools.

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
