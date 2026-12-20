# Template Formal reference

Use these inventories to trace a claim to the Python source, a test, a formal
model, or manuscript evidence. Start with the [documentation guide](../README.md)
for setup and the [type-system guide](../type_system_guide.md) for terminology.

| Reference | What it covers |
| --- | --- |
| [API reference](../api/README.md) | Domain exports, local helpers, and commands |
| [Python package](src/template_formal/README.md) | Types, storage, session states, and the colony model |
| [Tests and fixtures](tests/README.md) | Runtime checks and the `mypy --strict` fixture suite |
| [Formal models](formal/README.md) | The optional Lean model and TLA+ specifications |
| [Claim ledger guide](data.md) | Source and artifact paths for quantitative manuscript claims |
| [Scripts](scripts.md) | Entrypoints for analysis, figures, render preflight, and formal checks |

The type-checker fixtures cover claims such as distinct identifier types and
exhaustive `Result` matching. Tests of consumed handles cover runtime guards.
Lean and TLC check properties of their respective models under the assumptions
described in the [formal methods guide](../formal_methods_guide.md). See the
[contributor guide](AGENTS.md) when updating a reference.
