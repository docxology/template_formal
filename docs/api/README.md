# Template Formal interfaces

The Python distribution is `template_formal`. It exposes typed domain
interfaces through its subpackages. The root initializer defines no package
exports, and the package metadata declares no installed command or hosted
service. The bus is local to the process.

## Domain exports

| Import and source | Responsibilities |
| --- | --- |
| [`template_formal.types`](../../src/template_formal/types/__init__.py) | `AgentId`, `MessageId`, `TxnId`, `new_agent_id`, `new_message_id`, and `new_txn_id` give the three ID categories and their constructors. `Idle`, `Handshaking`, `Established`, `Closed`, and `PhaseT` carry session phase information. `Ok`, `Err`, `Result`, `is_ok`, `map_result`, `and_then`, and `unwrap_or` form the typed result vocabulary. |
| [`template_formal.storage`](../../src/template_formal/storage/__init__.py) | `Column`, `TableSchema`, `SqlType`, `OBSERVATIONS_TABLE`, `SQL_IDENTIFIER_PATTERN`, and `validate_sql_identifier` define schema input. `Database`, `IsolationLevel`, `StorageError`, `open_database`, `create_schema`, and `QueryBuilder` expose local SQLite operations. `open_fast_test_database` is an in-memory test helper. `begin_transaction`, `TransactionHandle`, and `ConsumedHandleError` expose runtime-checked transaction ownership. |
| [`template_formal.protocol`](../../src/template_formal/protocol/__init__.py) | `SessionEndpoint`, `IdleSession`, `HandshakingSession`, `EstablishedSession`, and `ClosedSession` restrict operations by phase. `WireMessage`, `MessageKind`, `encode_wire_message`, `decode_wire_message`, `MalformedMessage`, and `ProtocolViolation` describe structured messages, local bytes and typed errors. `SessionConsumedError` guards reuse after a consuming transition at runtime. |
| [`template_formal.network`](../../src/template_formal/network/__init__.py) | `InProcessBus`, `FaultConfig`, `FaultInjector`, and `UnknownEndpointError` model message delivery in memory. Register endpoints, enqueue with `send`, deliver on `flush`, and call `try_recv` for a typed decode result or an empty inbox. Seeded simulated channel conditions stay inside the process. |
| [`template_formal.agent`](../../src/template_formal/agent/__init__.py) | `Agent` owns a storage session, protocol endpoint and decision loop. `StateT`, `AnyProtocolPhase`, `BeliefState`, `GaussianBelief`, `CandidateAction`, and `DecisionError` describe its typed inputs and errors. `expected_free_energy`, `gaussian_differential_entropy`, and `gaussian_kl_divergence` calculate the decision quantities. |
| [`template_formal.colony`](../../src/template_formal/colony/__init__.py) | `PheromoneField` and `InMemoryPheromoneField` provide the shared simulation substrate. `ColonyTrialConfig`, `ColonyTrialResult`, `run_colony_trial`, `find_sustained_consensus_tick`, `NullModelTrialConfig`, `NullModelTrialResult`, `run_null_model_trial`, `SweepPointResult`, and `run_parameter_sweep` define experiment inputs and results. |
| [`template_formal.colony` analysis and statistics](../reference/src/template_formal/colony/README.md) | `run_demo_colony`, `run_statistics_sweep`, `AnalysisArtifacts`, and `run_publication_analysis` expose the simulation and publication workflows. `write_demo_convergence_figure` and `write_convergence_tick_histogram` write figures. `ConsensusTickSummary`, `EmptySummaryError`, `cochran_armitage_trend_test`, `consensus_tick_summary`, `convergence_rate`, `fisher_exact_test_two_sided`, `pearson_r`, and `wilson_score_interval` summarize outcomes. |

See the [package reference](../reference/src/template_formal/README.md)
for module ownership, and the [type-system guide](../type_system_guide.md)
for boundaries between static checks, runtime guards, and simulation scope.

## Other importable interfaces

- [`colony.experiment_plan`](../../src/template_formal/colony/experiment_plan.py)
  defines `ExperimentPlan`, `AblationAxis`, `validate_experiment_plan` and
  `load_experiment_plan` for reading and checking the analysis plan.
- [`colony.cover_art`](../../src/template_formal/colony/cover_art.py) defines
  `COVER_ART_FILENAME`, `generate_cover_art`, and `require_cover_art` for
  deterministic cover illustration output.
- [`tool_acceptance.run_formal_tools(root, *, timeout=300, acquire=False)`](../../src/template_formal/tool_acceptance.py)
  returns an acceptance receipt for the declared model checks and their inputs.
  The bounded launcher, source snapshot, and subprocess helpers live in
  [`_tool_launcher.py`](../../src/template_formal/_tool_launcher.py),
  [`_tool_sources.py`](../../src/template_formal/_tool_sources.py), and
  [`_tool_execution.py`](../../src/template_formal/_tool_execution.py).
  Use the shell entry point for the installed-tool custody and receipt workflow.

## Checkout commands and evidence boundaries

- [`00_setup_environment.py`](../../scripts/00_setup_environment.py) runs
  Template manuscript preflight. Use the [declared renderer environment](../rendering.md).
- [`02_run_analysis.py`](../../scripts/02_run_analysis.py) generates simulation
  evidence for the manuscript. It writes SQLite files and JSON summaries under
  `output/data/`, and figures and their registry under `output/figures/`.
- [`zz_generate_cover_art.py`](../../scripts/zz_generate_cover_art.py)
  replaces the cover illustration under `docs/manuscript/figures/`.
- [`check_formal_specs.sh`](../../scripts/check_formal_specs.sh) runs the
  optional [Lean and TLC model checks](../formal_methods_guide.md#running-the-checks)
  in a prepared environment. It accepts a total timeout, an optional receipt
  destination, and explicit tool acquisition. Receipt statuses distinguish a
  completed pass, a failed check, an unavailable prerequisite, and a timeout.
  The side-spec results apply to the declared models and assumptions. Python
  behavior is checked separately by the [native suite](../testing_guide.md).
