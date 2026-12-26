"""Repository-standard sanity tests for template_formal (standalone, no platform SDK)."""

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

    def test_manuscript_sections_exist(self) -> None:
        config = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
        self.assertIn("files:", config)

    def test_project_metadata_is_readable(self) -> None:
        text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('version = "0.2.0"', text)


if __name__ == "__main__":
    unittest.main()
