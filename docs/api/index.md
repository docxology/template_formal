# API index — template_formal

| Module | Path |
| --- | --- |
| `__init__.py` | `src/template_formal/__init__.py` |
| `_tool_execution.py` | `src/template_formal/_tool_execution.py` |
| `_tool_launcher.py` | `src/template_formal/_tool_launcher.py` |
| `_tool_sources.py` | `src/template_formal/_tool_sources.py` |
| `tool_acceptance.py` | `src/template_formal/tool_acceptance.py` |

## Package surface

`src/template_formal/` implements the strongly typed multiagent ant-robot colony exemplar, including tool launcher/execution/acceptance and source loading. Run `uv sync --locked --extra dev` and `uv run --no-sync pytest tests/ -q`; `mypy --strict src/template_formal` is the authoritative type oracle. See `STANDALONE.md` and `docs/verification.md` for standalone gaps (optional SDK-dependent tests).
