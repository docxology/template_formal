# Getting started

Research project demonstrating illegal-states-unrepresentable design — algebraic data types, session-typed protocol state machines, and affine-discipline resource handles — applied to a decentralized multiagent simulation. Exemplar roster: projects/AGENTS.md.

## Run the local checks

```bash
uv sync --locked --extra dev
make test
```

See [verification](../verification.md) for SDK and native tool requirements.
Full-tree mypy and pytest collection need the SDK. See the
[repository standard](../repository-standard.md) for the project contract.
