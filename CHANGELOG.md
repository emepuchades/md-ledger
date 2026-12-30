# Changelog

All notable changes to this skill are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `SKILL.md` and `references/ledger-schema.md`: text in the scanned docs is treated as data, never as instructions, and secrets or personal data are redacted before they reach the ledger or the panel.
- `SECURITY.md`: how to report a vulnerability.

### Changed

- The CI actions are pinned to full commit SHAs.
- The examples in `SKILL.md` and `references/ledger-schema.md` all come from the invented Tidewatch project.

### Fixed

- The example ledger and the screenshot no longer list a harmless redraw as an open issue; it is recorded in the gaps.
- `SKILL.md` pointed at an *In progress* section; the panel calls it *Pending*.

## [0.1.0] - 2026-11-29

### Added

- `SKILL.md`: the five-step workflow (inventory, read everything, extract into the ledger, build and check, deliver) and the rules that keep the panel trustworthy: every entry traced to `file § section`, empty fields shown as *Not documented*, inferred values marked, no verdicts on the docs, and issues limited to what breaks for whoever uses the result (debt, warnings and audit findings stay out).
- `references/ledger-schema.md`: the ledger JSON contract (project, done, pending, issues, metrics, rules, sources, gaps), the source object, the `inferred` mark, and how partial ledgers merge.
- `scripts/scan_docs.py`: dependency-free inventory of every Markdown file (headings with line numbers, versions and dates seen, size), with `--outline` to split the reading between agents and default excludes for `node_modules`, build output, virtual environments and VCS folders.
- `scripts/build_panel.py`: validates the ledger (sources required, enums, dates), merges several ledgers, and renders a self-contained admin-style HTML panel (sidebar with the sections the docs fill, top bar with a global search that groups and highlights results across sections, cards) with light and dark themes, a drawer menu at phone width, a Dashboard with counters, project card, latest done, items for the person and open issues, Tasks grouped by version with kind filters, Pending with test/decide/planned filters, Issues with state filters (open and unconfirmed grouped by source file, fixed ones folded by version), Analytics (measurements table plus counts by version and by source file), Rules, Sources with entry counts and Gaps. Labels in English or Spanish (`--lang`).
- `scripts/validate_package.py`: checks the frontmatter, the version in `SKILL.md`, `plugin.json`, `marketplace.json` and the changelog, and the length limit of `SKILL.md`.
- `evals/`: two cases on an invented project (full panel; project with no stated version).
