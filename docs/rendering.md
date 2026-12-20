# Generate evidence and render the manuscript

## Generate the analysis artifacts

From the standalone project root, install the locked Python 3.14 dependencies
into a disposable environment. The exported lock retains the monorepo path for
the optional formal-tools SDK. Exporting the `dev` requirements omits that
optional SDK and preserves the locked plotting packages and their hashes.

```sh
requirements="$(mktemp)"
uv export --frozen --no-emit-project --extra dev --format requirements.txt --output-file "$requirements"
uv venv --python 3.14 .venv
uv pip install --no-sources --python .venv/bin/python --require-hashes -r "$requirements"
uv pip install --no-sources --no-deps --python .venv/bin/python .
MPLBACKEND=Agg .venv/bin/python -I scripts/02_run_analysis.py
```

The analysis writes demo and sweep summaries, the demo agents' SQLite
files, and the sweep databases to `output/data/`. It writes two PNGs and
their figure registry to `output/figures/`. The
[claim ledger](../data/claim_ledger.yaml) connects claims to evidence.
The renderer uses the committed title-page illustration
`docs/manuscript/figures/cover_colony.png`. To regenerate it, run
`MPLBACKEND=Agg .venv/bin/python -I scripts/zz_generate_cover_art.py` before
Stage 03.

## Run the pinned renderer

Install Git, uv, [Pandoc 3.14](https://github.com/jgm/pandoc/releases/tag/3.14),
XeLaTeX, BibTeX, and the TeX packages listed in the
[template run guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/RUN_GUIDE.md).
Install [pandoc-crossref v0.3.26b](https://github.com/lierdakil/pandoc-crossref/releases/tag/v0.3.26b)
built with Pandoc 3.14.
The manuscript bundles two architecture diagrams as PNGs alongside their
[Mermaid sources](manuscript/figures/README.md). The analysis command
copies these assets to `output/figures/` for the PDF and HTML renderers.

From the standalone project root after generating the analysis:

```sh
formal_checkout="$PWD"
git clone https://github.com/docxology/template.git ../formal-renderer
cd ../formal-renderer
git checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
uv sync --locked --no-dev --python 3.14
mkdir -p projects/working
ln -s "$formal_checkout" "projects/working/$(basename "$formal_checkout")"
formal_project="working/$(basename "$formal_checkout")"
```

The manuscript also contains two inline Mermaid diagrams. From the pinned
Template checkout, use Node.js and npm to install the lockfile's Mermaid CLI
and Puppeteer. For an offline run, prepare npm's package cache and the
matching Puppeteer `chrome-headless-shell` under `~/.cache/puppeteer/` before
disconnecting. The browser can be provisioned with
`npx --no-install puppeteer browsers install chrome-headless-shell`
after a connected `npm ci`. With both caches prepared:

```sh
PUPPETEER_SKIP_DOWNLOAD=true npm ci --offline
export PATH="$PWD/node_modules/.bin:$PATH"
```

From the pinned Template checkout, run the
[manuscript preflight](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/rendering/preflight.py#L36-L56)
against the standalone project's actual source directory:

```sh
uv run --no-sync python - "$formal_checkout/docs/manuscript" <<'PYTHON'
from pathlib import Path
import sys

from infrastructure.rendering.preflight import run_manuscript_preflight

ok, message = run_manuscript_preflight(Path(sys.argv[1]))
if not ok:
    print(message, file=sys.stderr)
    raise SystemExit(1)
PYTHON
```

After the preflight succeeds, render and validate:

```sh
uv run --no-sync python scripts/pipeline/stage_03_render.py --project "$formal_project"
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project "$formal_project"
```

Stage 03 reads [`docs/manuscript/config.yaml`](manuscript/config.yaml),
[`docs/manuscript/preamble.md`](manuscript/preamble.md), the authored chapters,
the bibliography, and the cover. Register the manuscript paths in Git's
index before running Stage 04 so provenance can include them.

For a project already inside the Template checkout, use its path relative
to `projects/` in the two stage commands. For example, use
`--project templates/template_formal` for the exemplar under
`projects/templates/template_formal/`. The linked standalone example above
uses `working/<checkout-directory>`.

From the project root, the combined PDF is
`output/pdf/<selector-basename>_combined.pdf`, where the basename is the
last component of `--project`. For example, `working/template_formal` writes
`output/pdf/template_formal_combined.pdf`. The other editions are
`output/web/index.html` and the section decks in `output/slides/*_slides.pdf`.
Stage 04 checks the enabled editions, Markdown, figure registry, and
evidence registry.
After Stage 04 exits zero, check that
`output/reports/validation_report.json` has `summary.all_passed: true` and
that `output/reports/rendered_provenance.json` was generated for the render.

Check the combined editions for section order, bibliography, embedded
analysis figures, and architecture diagrams. Regeneration may update
the committed `output/` snapshot.
