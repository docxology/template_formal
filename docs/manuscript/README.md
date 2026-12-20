# `manuscript/` — Illegal States, Unrepresentable

The markdown source for this exemplar's paper: a strongly-typed, decentralized
ant-robot colony simulation used to argue, honestly and with a citable
evidence trail, what `mypy --strict` proves versus what remains a runtime
discipline. The [pinned renderer](../rendering.md#run-the-pinned-renderer)
builds the combined PDF, combined HTML, and section slide decks.

Unlike several sibling exemplars (e.g. `template_code_project/manuscript/`),
this manuscript's content carries **no `{{VARIABLE}}` token-substitution
layer** — from the repository root, `grep -n '{{' docs/manuscript/0[0-9]_*.md docs/manuscript/99_references.md`
returns nothing (this file and `AGENTS.md` are excluded from that check since
they describe the token convention in prose and legitimately contain the
literal string). Every number in the prose
(coverage percentages, `p`-values, state counts) is hand-written and pinned
against a specific test assertion or a specific run's captured output; see
[ISA verification](../ISA.md#verification) section for the exact commands each number
traces back to. There is no `z_generate_manuscript_variables.py` here and no
`output/manuscript/` substituted-copy step — `stage_03_render.py` renders
these files directly.

## File inventory

| File | Section | Role |
| --- | --- | --- |
| `00_abstract.md` | Abstract (`{#sec:abstract}`) | One-paragraph summary of the typed surface, the decentralization claim, and the honest mypy-vs-runtime scoping. |
| `01_introduction.md` | Introduction (`{#sec:introduction}`) | Why ant robots; frames the decentralized-multiagent research gap this exemplar fills. |
| `02_type_architecture.md` | Type Architecture (`{#sec:type-architecture}`) | Module layout of the typed surface — `Result`, `NewType` IDs, session types, affine handles. |
| `03_storage_as_functor.md` | Storage as a Functor (`{#sec:storage-functor}`) | Frames `storage/schema.py`'s agent-local SQLite schema as a functor `Schema -> Set`. |
| `04_active_inference.md` | The Active Inference Framing of the Decision Loop (`{#sec:active-inference}`) | Reads `agent/agent.py`'s `Agent.decide` as an expected-free-energy minimization (Friston 2005). |
| `05_results_discussion.md` | Results and Discussion (`{#sec:results-discussion}`) | The evidentiary core — mypy-as-oracle proof-of-detection, fault-injected negative controls, colony convergence statistics, eleven pre-registered analyses across three experiment families, the formal side-spec status, and threats to the claims. By far the largest file; read its own headings before editing (`grep -n '^##' 05_results_discussion.md`). |
| `99_references.md` | References (`{#sec:references}`) | Describes bibliography handling for the PDF, HTML, and slides. Entries live in [`references.bib`](references.bib). |
| `config.yaml` | — | Paper metadata and enabled render formats. |
| `config.yaml.example` | — | Fill-in-the-blank template for a new project copying this exemplar; diff it against `config.yaml` to see exactly which fields are project-specific. |
| `preamble.md` | — | LaTeX packages injected before Pandoc compilation — `algorithm2e` for session-type pseudocode, `fontspec`/`unicode-math` with a JuliaMono/Latin-Modern-Math fallback path for the Greek/math glyphs the code listings and equations use. |
| `references.bib` | — | 12 BibTeX entries (Wadler, Pierce, Fong, Spivak, Milner, Honda, Jung/RustBelt, Gao, Google's "eliminating classes of bugs," Ehresmann & Vanbremeersch, Friston, Ongaro/Raft) used by the manuscript. |
| [`figures/`](figures/README.md) | — | Title-page cover and architecture diagrams staged for rendering. |
| [`layer_contract.yaml`](layer_contract.yaml) | — | Project layer specification for the manuscript tools. |

The [analysis entry point](../../scripts/02_run_analysis.py) generates the two
results figures (`demo-convergence` and `convergence-tick-distribution`) and
stages both architecture diagrams. The separate
[cover generator](../../scripts/zz_generate_cover_art.py) regenerates the
committed image used on the title page.

## Render pipeline

Follow the [rendering guide](../rendering.md) from the standalone repository
root to generate analysis artifacts, run Stage 03, and validate the resulting
PDF, HTML, and slides with Stage 04.

## See also

- [Pinned standalone renderer](../rendering.md#run-the-pinned-renderer) at [Template revision `87704fe`](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2).

- [`AGENTS.md`](AGENTS.md) — editing rules for this directory
- [Template manuscript semantics](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/manuscript-semantics.md) — repository-wide manuscript semantics
- [Project agent guide](../../AGENTS.md) — project layer contract
- [Formal model inventory](../reference/formal/README.md) — the optional formal side-spec `05_results_discussion.md` §"The optional formal side-spec: shipped, not cut" reports on
