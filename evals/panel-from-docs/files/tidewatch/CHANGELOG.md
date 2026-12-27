# Changelog

## [1.4.2] - 2026-11-20

### Fixed

- Crash when the harbour file is missing a `datum` field (the parser now falls back to the chart datum and logs it).
- Moon phase icon was one day ahead east of UTC+10.

## [1.4.1] - 2026-11-06

### Changed

- Harbour list loads from the local cache first, then refreshes. Cold start went from 2.9 s to 1.1 s on the test Pixel 6a.

### Fixed

- Tide curve drawn twice when rotating the phone.

## [1.4.0] - 2026-10-18

### Added

- Harbour favourites, stored locally.
- Spanish translation.

### Decided

- Stay on JavaScript; no TypeScript migration (discussed in the 1.4 planning, the team is one person and the typed modules were not where the bugs came from).

## [1.3.0] - 2026-09-02

### Added

- Tide curve for the next 48 hours.
