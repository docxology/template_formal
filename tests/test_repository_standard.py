"""Repository-standard sanity tests for template_formal (standalone, no platform SDK)."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryStandardTests(unittest.TestCase):
    def test_required_docs_exist(self) -> None:
        for rel in (
            "docs/README.md", "docs/repository-standard.md", "docs/documentation-index.md",
            "docs/verification.md", "docs/manuscript/config.yaml", "docs/manuscript/references.bib",
            "docs/api/README.md",
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_standalone_instructions_match_the_checkout(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        standalone, heading, bundled = readme.partition("## From a docxology/template checkout")
        self.assertTrue(heading)
        for directory in ("scripts/pipeline/", "scripts/runner/", "scripts/audit/"):
            self.assertNotIn(directory, standalone)
            self.assertIn(directory, bundled)
        self.assertIn("make test", standalone)
        for name in ("docs/verification.md", "docs/guides/testing.md"):
            guide = (ROOT / name).read_text(encoding="utf-8")
            for check in ("make test", "tests/test_repository_standard.py", "compileall"):
                self.assertIn(check, guide, name)

    def test_full_tree_checks_follow_sdk_installation(self) -> None:
        install = 'uv pip install --python .venv/bin/python "$TEMPLATE_SDK_WHEEL"'
        mypy = "MYPYPATH=src uv run --no-sync mypy --strict --explicit-package-bases --namespace-packages src"
        for name in ("README.md", "docs/verification.md"):
            guide = (ROOT / name).read_text(encoding="utf-8")
            dev, separator, prepared = guide.partition(install)
            self.assertTrue(separator, name)
            self.assertIn("uv sync --locked --extra dev", dev, name)
            self.assertIn("make test", dev, name)
            self.assertIn("uv run --no-sync python scripts/02_run_analysis.py", dev, name)
            self.assertIn(".github/checks/render_manuscript.py --root . --validate-only", dev, name)
            self.assertNotIn("uv run --no-sync pytest", dev, name)
            self.assertNotIn("mypy --strict --explicit-package-bases", dev, name)
            self.assertIn(mypy, prepared, name)
            self.assertIn("uv run --no-sync pytest tests/test_mypy_oracle.py", prepared, name)

    def test_demo_ignores_unrelated_ancestor_package(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            ancestor = Path(directory)
            project = ancestor / "projects/templates/formal"
            script = project / "scripts/02_run_analysis.py"
            script.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / "scripts/02_run_analysis.py", script)
            shutil.copytree(
                ROOT / "src/template_formal", project / "src/template_formal",
                ignore=shutil.ignore_patterns("__pycache__"),
            )
            (ancestor / "template_formal.py").write_text(
                'raise RuntimeError("an ancestor shadowed the local package")\n', encoding="utf-8"
            )
            result = subprocess.run(
                [sys.executable, "-I", str(script), "--help"], cwd=project,
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("02_run_analysis.py", result.stdout)
            self.assertFalse((project / "output").exists())

    def test_skill_links_to_the_public_exemplar_roster(self) -> None:
        skill = (ROOT / ".agents/skills/template-formal/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("(https://github.com/docxology/template/blob/main/projects/AGENTS.md)", skill)

    def test_manuscript_sections_exist(self) -> None:
        config = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
        self.assertIn("files:", config)

    def test_project_metadata_is_readable(self) -> None:
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('version = "0.2.0"', text)


if __name__ == "__main__":
    unittest.main()
