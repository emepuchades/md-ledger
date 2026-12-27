# Errors seen in the Play console

## 1. Open

### NullPointerException in HarbourParser (Android 12, 3 devices)

Seen since 2026-11-22 on 1.4.2. The stack points at the `datum` fallback added in 1.4.2 itself. Not reproduced yet; the three devices are all Android 12 with the Spanish locale.

## 2. Fixed

### Crash when the harbour file lacks `datum`

Fixed in 1.4.2 (parser fallback). Still visible in the console for 1.4.1 installs.

### Tide height off by 10 cm in Cádiz

A rounded height was stored by the 1.1 importer and survived until 1.3.0, when the importer was rewritten. Fixed in 1.3.0. This is why the README forbids rounding before display.

## 3. Watching

### ANR on first start, Galaxy A14 (1 report)

One report on 2026-11-24, 1.4.2. Could be the first-start harbour download on slow storage. Nothing changed yet; check the console again after 1.5 ships.

## 4. Not bugs, noted here so they are not lost

- The importer still logs a `deprecated API` warning from the compression library on every run. Harmless; goes away when the library is bumped.
- `HarbourParser` has no unit tests. Nothing is broken, but a regression there would be found by users first.
- The curve view redraws the whole canvas on every tick, about 40 ms on the A14. Nobody has complained; worth a look after 1.5.
