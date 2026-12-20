# `manuscript/` — Agent Guide

**This directory did not have an `AGENTS.md` until now.** Every other
permanent exemplar's `manuscript/` carries one (`template_active_inference`,
`template_code_project`, `template_textbook`, …) — `template_formal`'s was a
real, tracked gap, not an intentional omission; this file closes it.

Repository-wide manuscript rules: [Template manuscript semantics](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/manuscript-semantics.md).
Project layer contract: [repository agent guide](../../AGENTS.md).

## What makes this manuscript different from most siblings

- **No `{{VARIABLE}}` token layer.** `template_code_project/manuscript/`
  substitutes `{{RESULT_...}}` tokens computed from analysis output; this
  manuscript's own content files (`0[0-9]_*.md`, `99_references.md`) have
  none — `grep -rn '{{' 0[0-9]_*.md 99_references.md` must stay empty (this
  file and `README.md` are excluded from that check since they *describe*
  the token convention in prose and legitimately contain the literal string).
  Every number is
  written by hand and must be re-derived from a real command before you
  change it (see `ISA.md` → `## Verification` for the exact quoted commands
  each headline number in `05_results_discussion.md` traces to — coverage
  percentages, theorem/state counts, `p`-values).
- **No manuscript-injection copy step.** `stage_03_render.py` renders these
  files directly; there is no `output/manuscript/` substituted tree to check
  for unresolved tokens.
- **The evidentiary weight lives almost entirely in one file**,
  `05_results_discussion.md` (32KB, 12 `##`/`###` subsections). Read its own
  heading list (`grep -n '^##' 05_results_discussion.md`) before editing —
  do not assume section names from memory.

## Editing rules

1. **Never hand-adjust a quoted number without re-running the thing it
   quotes.** A coverage percentage, a theorem count, a TLC state count, or a
   `p`-value in this manuscript is load-bearing prose, not decoration — the
   `iid bootstrap CI on clustered samples` and `goodness-of-fit
   green-by-construction` failure classes documented in this repo's shared
   memory both trace back to a prose number that outran its source
   computation. If you touch a number, re-run the source (`lake build`,
   `java -jar tla2tools.jar ...`, `pytest --cov`, or the specific stats
   function in `src/template_formal/colony/stats.py`) and quote the fresh
   output.
2. **`99_references.md` describes the bibliography wiring; it does not hold
   the entries.** Add/edit citations in `references.bib`, not in
   `99_references.md`'s prose.
3. **Figure additions.** The [analysis entry point](../../scripts/02_run_analysis.py)
   generates the two results figures (`demo-convergence` and
   `convergence-tick-distribution`) and stages architecture diagrams in
   `output/figures/`. The title-page
   [cover generator](../../scripts/zz_generate_cover_art.py) is separate. A new
   figure needs: a generator in `src/template_formal/colony/visualization.py`,
   a call site in `src/template_formal/colony/analysis.py`
   (`run_publication_analysis`, which is what the script invokes), a Pandoc image line with a
   `{#fig:label}` anchor in `05_results_discussion.md`, and a row added to
   `README.md`'s file inventory table here.
4. **`config.yaml` vs `config.yaml.example`.** `config.yaml` is the real,
   committed paper metadata for this exemplar, including
   render formats and the recorded publication identifiers. `.example` is the
   fill-in-the-blank copy for someone forking this template; keep both in
   sync structurally (same keys) when you add a new `config.yaml` field —
   diff them (`diff config.yaml config.yaml.example`) before committing either.
5. **`preamble.md` selects the installed JuliaMono font family** through
   font discovery and Latin Modern Math through TeX. Prepare both fonts before
   rendering; a missing font is a prerequisite failure. Preserve the Unicode
   code and math glyphs when repairing environment-specific font lookup.

## Render and validate

Use the [pinned rendering workflow](../rendering.md) to generate the analysis
inputs, run Stage 03 for the enabled formats, and run Stage 04 for validation
and provenance.

## See also

- [`README.md`](README.md) — file inventory and human quick-reference
- [Repository agent guide](../../AGENTS.md) — project layer contract (`src/` vs `scripts/` vs `formal/`)
- [Formal model inventory](../reference/formal/README.md) — the side-spec `05_results_discussion.md` §"The optional formal side-spec: shipped, not cut" and §"Formal side-spec expansion" report on
- [Template manuscript semantics](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/manuscript-semantics.md) — repository-wide manuscript semantics
