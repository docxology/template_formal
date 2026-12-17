# API documentation guidance

Follow the [documentation rules](../AGENTS.md). Verify each import path
against the subpackage initializer and each behavior against the named
module and real tests. Keep static checks, runtime handle guards, simulation
evidence, and formal model results scoped to what each check establishes.
For checkout commands, identify the required environment, output locations,
and external tool acquisition conditions.
