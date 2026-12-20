# `src/` — src-layout root

This project uses setuptools **src-layout**: the importable package lives at
[`src/template_formal/`](../../../src/template_formal/), one level below this directory, not
at the project root. [`src/__init__.py`](../../../src/__init__.py) exists only to satisfy the
repo-wide exemplar forkability contract (every `src/` needs an `__init__.py`
present); it is never itself imported and carries no code.

Everything that matters — the type vocabulary, storage, protocol, network,
agent, and colony subpackages — is documented in
[`src/template_formal/README.md`](template_formal/README.md) and
[`AGENTS.md`](../../../src/template_formal/AGENTS.md).

## Why src-layout

The [project configuration](../../../pyproject.toml) uses
`setuptools.build_meta` to install `template_formal` from `src/`.
[Pytest setup](../../../tests/conftest.py) first verifies that the selected
environment provides the declared Template SDK version, excluding the
project's source paths during that SDK import. It restores the original
search path and adds the project root and the project's `src/` directory
if absent. The [mypy fixture runner](../../../tests/test_mypy_oracle.py)
sets its subprocess working directory to the project root and `MYPYPATH`
to the project's `src/` directory. See the [testing guide](../../testing_guide.md)
for the standalone SDK and test prerequisites.
