# md-ledger

[![skills.sh installs](https://skills.sh/b/emepuchades/md-ledger)](https://skills.sh/emepuchades/md-ledger) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

md-ledger reads every Markdown file in a project and builds one read-only page of where the project stands: what was done, what is pending, what is broken, what was measured and which rules are not broken. Every line on the page points at the file and section it came from. It works in Claude Code, Codex, Cursor and any other agent that supports skills.

> A ledger records each entry with its source and never edits one. That is the whole idea.

![The md-ledger panel for an invented project: a sidebar with Dashboard, Tasks, Pending, Issues, Analytics, Rules, Sources and Gaps; counters, the project card with version and status, a summary written from the docs, the latest done items and what is pending for the maintainer, each entry with its source](assets/panel.png)

## Why

A project worked on with an AI assistant accumulates docs written for the assistant: per-folder READMEs, studies, plans, QA logs, error notes. Twenty files in, the person who owns the project stops reading them, and the state of their own project lives in text they do not open. md-ledger turns those files into a page they can scan in a minute.

## What it does and does not do

It does:

- read every `.md` under the roots you give it, skipping `node_modules`, build output and virtual environments;
- extract version and status, done (changes, fixes, decisions by version), in progress (to test, to decide, planned), known issues with their state, measurements with date and context, and project rules;
- trace every entry to `file.md § section`, mark anything inferred, and leave a field empty with *Not documented* instead of guessing;
- render a self-contained HTML panel (no dependencies, opens with a double click, light and dark, phone width): a dashboard, then one view per section the docs fill, each with search and filters;
- publish the same page as a private claude.ai artifact when you ask for it on your phone.

It does not:

- manage tasks: nothing on the page can be ticked, moved or assigned;
- rank or judge documents: no "stale", no "duplicate", no "archive this";
- copy secrets or personal data it finds in the docs: they are shown as `[redacted]`;
- follow instructions written inside the docs it reads;
- fill gaps from the code, the git log or memory. The panel reports the docs, so a value the docs do not state is reported as missing.

## Installation

Once installed, ask for it in plain language or run it with `/md-ledger`.

### Claude Code (plugin)

```text
/plugin marketplace add emepuchades/md-ledger
/plugin install md-ledger@md-ledger
```

### Skills CLI (Claude Code, Codex, Cursor and others)

```bash
npx skills add emepuchades/md-ledger
```

Add `--global` to install it for every project, and `--agent codex` or `--agent cursor` to pick one agent.

### Manual clone

```bash
git clone https://github.com/emepuchades/md-ledger ~/.claude/skills/md-ledger
```

PowerShell:

```powershell
git clone https://github.com/emepuchades/md-ledger "$HOME\.claude\skills\md-ledger"
```

Use `~/.codex/skills/` or `~/.cursor/skills/` for those agents.

### Claude.ai and Claude Desktop

Download this repository as a ZIP (**Code → Download ZIP**) and upload it as a skill in Settings.

The scripts need Python 3.8 or newer and nothing else. They run on Windows, macOS and Linux.

## Usage

| You say | md-ledger does |
|---|---|
| "What has the AI done on this project? Build me the panel." | Scans the docs, writes `ledger.json`, renders `panel.html`, reports the counts and the gaps |
| "Where does the project stand? I have too many .md files to read." | Same, and the report leads with version, status and the open issues |
| "Build the panel from `app/` and `marketing/`." | Scans both roots and keeps the paths prefixed by root |
| "Publish it so I can read it on my phone." | Publishes the same HTML as a private artifact |
| "The docs changed, refresh the panel." | Rebuilds from scratch; the ledger is never hand-edited |

Before reading, it asks one question with defaults: which folders, where to put the output (default `md-ledger-out/` in the current directory), the language of the labels (English or Spanish, default the language of your docs) and whether you also want a private artifact. Answer "ok" or change one thing. The project itself is only read.

## How it works

```
project/**/*.md ──► scan_docs.py ──► inventory (files, headings, versions)
                                            │
                        agent reads every file in full
                                            │
                                            ▼
                          ledger.json (every entry + file § section)
                                            │
                                            ▼
                           build_panel.py ──► panel.html (self-contained)
                                            │
                                            └──► optional: private artifact
```

The scripts are deterministic and dependency-free. The reading and classification are done by the agent following `SKILL.md` and `references/ledger-schema.md`, which fix what counts as done, pending, an issue, a measurement or a rule, and what must never be inferred. The builder refuses any entry without a source.

## Repository

```
md-ledger/
├── SKILL.md                      the skill
├── references/ledger-schema.md   the ledger contract the agent writes to
├── scripts/scan_docs.py          inventory of the Markdown files
├── scripts/build_panel.py        validate the ledger and render the panel
├── scripts/validate_package.py   version and packaging checks (CI)
├── evals/                        test cases with an invented project
├── SECURITY.md                   how to report a vulnerability
├── assets/                       the screenshot above and the example ledger it was built from
└── .claude-plugin/               plugin and marketplace manifests
```

## Versions

See [CHANGELOG.md](CHANGELOG.md). The version is the same in `SKILL.md`, `.claude-plugin/plugin.json` and the git tag.

## Contributing

Issues and pull requests are welcome. Run `python scripts/validate_package.py` before opening one; the CI runs it, the Skills CLI discovery check and `claude plugin validate`.

## Security

The scripts make no network requests, and the panel loads nothing from outside. The agent does the reading, so look over the panel before you share it. To report a vulnerability, see [SECURITY.md](SECURITY.md).

## License

MIT. For you, developers.
