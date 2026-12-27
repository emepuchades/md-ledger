# Tidewatch

Offline tide tables for small harbours. React Native, JavaScript, no TypeScript. The code lives in `app/`; the docs you are reading are the project memory: the AI assistant writes them, the maintainer reads them.

## Status

1.4.2 is in production on Google Play. 1.5 (offline sync of harbour data) is in progress on `feat/offline-sync`.

## Docs

| File | What it holds |
|---|---|
| `CHANGELOG.md` | Every shipped version |
| `docs/QA.md` | Release checklist and the last QA runs |
| `docs/SYNC.md` | The offline sync study, with measurements |
| `docs/ERRORS.md` | Crashes seen in the console and what was done |
| `app/screens/Harbour/README.md` | How the harbour screen works |

## Rules

- Tide heights are never rounded before the user sees them; the rounding happens in the formatter only. A rounded value stored once propagated a 10 cm error through three releases (see `docs/ERRORS.md`).
- No analytics event fires before the user has seen the first tide table.
