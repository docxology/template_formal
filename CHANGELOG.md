# Changelog

All notable changes to `template_formal` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Separate the standalone demo and repository checks from SDK-dependent
  strict mypy, pytest and bundled Template commands. The demo now imports its
  local source at any checkout depth. Document the actual CI checks and link the skill
  to the public exemplar roster.

## [0.2.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
