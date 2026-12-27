# Harbour screen

Shows one harbour: today's table, the 48-hour curve and the favourites star.

## Structure

```
Harbour/
  Harbour.js          composition only
  Harbour.styles.js
  components/         TideTable, TideCurve, CachedBadge
  utils/              formatHeight, nextTides
```

## How it works

The screen reads the cached file first and renders; the refresh arrives through `useHarbourSync` and re-renders only the table. The curve is drawn once per layout; a second draw on rotation was the 1.4.1 bug, fixed by keying the canvas on the window width.

## Why

- `formatHeight` is the only place heights are rounded (README rule).
- The badge component exists because the "cached" state is being discussed (QA § 4); keeping it separate makes the decision a one-file change.

## Open

- The curve is still redrawn when the keyboard opens on the favourites rename field. Harmless, not fixed, no issue filed.
