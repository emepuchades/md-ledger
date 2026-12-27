# The ledger file

`build_panel.py` renders one or more ledger JSON files. This is the contract. Every entry carries a `source`; the builder refuses an entry without one, because an untraceable line on the panel is worth less than an empty one.

## Top level

```json
{
  "schema": "md-ledger/1",
  "project": {
    "name": "Tidewatch",
    "root": "C:/work/tidewatch",
    "generated": "2026-11-29",
    "version": { "value": "1.4.2", "source": { "file": "CHANGELOG.md", "section": "[1.4.2] - 2026-11-20" } },
    "status": { "text": "1.4.2 in production; 1.5 (offline sync) in progress", "source": { "file": "README.md", "section": "Status" } },
    "summary": "Three sentences the agent wrote from the docs. Shown with a 'written from the docs' label."
  },
  "done": [],
  "pending": [],
  "issues": [],
  "metrics": [],
  "rules": [],
  "sources": [],
  "gaps": []
}
```

`version`, `status` and `summary` may be `null`. The panel then prints *Not documented*. Never fill them from the code, the git log or memory: the panel reports what the docs say, so a value the docs do not state is a gap, not a guess.

## Source

```json
{ "file": "docs/QA.md", "section": "§ 4 Results", "line": 212 }
```

- `file`: path relative to the project root, forward slashes.
- `section`: the heading text the entry sits under, with the `§` numbering if the doc uses it. For a file without headings, use `(top)`.
- `line`: optional, the first line of the passage.

## Entries

All entry kinds share `title`, optional `detail`, optional `date` (`YYYY-MM-DD` when the doc gives a full date, `YYYY-MM` when it gives only month and year), optional `version`, `source`, and optional `inferred`.

`inferred: "why"` marks anything not literally in the text: a date taken from a nearby heading, a version matched from context, a status read between the lines. The panel shows those with an *inferred* mark. Use it rather than dropping the entry, and use it rather than presenting the deduction as fact.

### done

Changes shipped, bugs fixed, decisions taken. `kind` is `change`, `fix` or `decision`.

```json
{ "kind": "fix", "title": "Service no longer dies at midnight on Android 12+", "detail": "Alarm rescheduled from the worker instead of the service.", "version": "1.4.1", "date": "2026-11-12", "source": { "file": "STEPS.md", "section": "§ 7 Plan P2" } }
```

A decision is a choice the docs record as made ("we keep the interstitial", "no TypeScript"). A plan is not a decision until the doc says it was done.

### pending

Open work. `kind` is `test` (the person has to try something), `decide` (the person has to choose), or `planned` (the docs say it comes next). Keep the doc's own wording; do not promote a planned item to "in progress" because it sounds started.

```json
{ "kind": "test", "title": "Verify the restart fix on the OnePlus", "source": { "file": "STEPS.md", "section": "§ 9 Pending" } }
```

### issues

Things that break for whoever uses the result: crashes, wrong values, broken screens, untranslated text, a service that stops. Not technical debt, performance notes, harmless warnings, risks, audit findings or tooling gaps; those stay out (noted once in `gaps`) or go to `pending` as `planned` when the doc says they will be fixed. `status` is `open`, `fixed` or `unconfirmed`; `fixed_in` holds the version when the doc names it.

```json
{ "title": "Crash on HTTP 629 from the geocoder", "status": "fixed", "fixed_in": "1.4.2", "detail": "fetch threw outside every try block", "source": { "file": "ERRORS.md", "section": "§ 3 Reproduced" } }
```

An issue described as fixed but with a "pending verification" or "watch the console" note is `unconfirmed`, not `fixed`.

### metrics

Numbers the docs recorded: memory, timings, sizes, counts, rates. Keep the unit in `value` and the measuring context in `context`.

```json
{ "name": "Heap after 30 min in background", "value": "112 MB", "date": "2026-11-07", "context": "Pixel 6a, release build", "source": { "file": "MEMORY.md", "section": "§ 5 Measurements" } }
```

A number without its context ("112 MB") is still worth an entry, with `context` omitted. A number you computed from two others is not a metric; leave it out.

### rules

Project rules the docs state as not to be broken, with the reason when the doc gives one.

```json
{ "text": "Never remove the interstitial when creating a route", "why": "Retention study: it does not hurt day-1 retention and it is 40% of ad income", "source": { "file": "RETENTION.md", "section": "Rules" } }
```

Do not write rules from CLAUDE.md-style instructions about code style unless the doc frames them as inviolable project rules; the panel is for the person, not the agent.

### sources

One per Markdown file read, whether or not it produced entries. The builder counts entries per file; you only list what you read, so the panel can show what the ledger covers and the person can see which docs yielded nothing.

```json
{ "file": "docs/QA.md", "title": "QA before release", "lines": 714 }
```

### gaps

What the panel could not fill and why. One per missing top-level field or per section that stayed empty, plus any doc you could not read.

```json
{ "field": "version", "reason": "No doc states the current version; CHANGELOG.md stops at 1.3.0 and the README has no version line." }
```

## Several ledgers, one panel

Large projects are read by several agents, each writing its own ledger for a group of files. `build_panel.py a.json b.json c.json` merges them: arrays are concatenated, `project` is taken from the first file that has it (later files fill fields that are null), `gaps` are kept from all. Give every partial ledger the same `project.name`.

## Ordering

The builder sorts `done` by version (numeric parts, descending) and then by date, newest first; undated and unversioned entries go last in the order they were written. `issues` show open and unconfirmed first, grouped by source file (largest group first), then fixed ones folded away and grouped by `fixed_in` version, newest first. Everything else keeps ledger order, so write pending items in the order the docs give them.
