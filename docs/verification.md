# Verification — template_formal

```bash
uv sync --locked --extra dev
uv run --no-sync pytest tests/ -q
mypy --strict src/template_formal
```

Requires Python 3.14+. The standalone lock intentionally excludes the optional platform SDK (`research-project-template` provides `infrastructure`); SDK-dependent tests/scripts require an explicitly installed SDK checkout as documented in `STANDALONE.md`. The 34-test suite covers the ADT/session-type/affine-handle model, storage/functor and active-inference modules, and tool acceptance. `.github/workflows/ci.yml` runs the locked test suite on Python 3.14. Manuscript metadata is in `docs/manuscript/config.yaml` with `references.bib`.
