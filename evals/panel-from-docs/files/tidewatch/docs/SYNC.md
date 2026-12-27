# Offline sync study (1.5)

Goal: a harbour's tide file is available without network for the next 14 days.

## 1. Why

Harbours rarely have signal. 38 % of sessions in October opened a table that was already cached (analytics, 2026-11-02).

## 2. Design

Download the 14-day file when the app is in the foreground and on Wi-Fi; keep two generations; delete the older one after the newer one is verified.

## 3. Measurements

| What | Value | When | Where |
|---|---|---|---|
| 14-day file, one harbour | 310 KB | 2026-11-10 | gzip, Pixel 6a |
| Download on 3G simulated | 4.2 s | 2026-11-10 | emulator, throttled |
| Verify + swap generations | 85 ms | 2026-11-12 | Pixel 6a, release build |
| Heap after 40 harbours cached | 96 MB | 2026-11-12 | Pixel 6a, release build |

## 4. Plan

- P1: download and verify. Done 2026-11-12.
- P2: two generations and swap. Done 2026-11-14.
- P3: background refresh with WorkManager. Next.
- P4: a "last synced" line on the harbour screen. After P3.

## 5. Rules

- Never delete the only cached generation, even if it is stale. A stale table beats no table at sea.
- The sync never runs on mobile data unless the user turned the switch on in Settings.
