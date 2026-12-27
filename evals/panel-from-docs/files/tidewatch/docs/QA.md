# QA before a release

## 1. Checklist

- [ ] Fresh install shows the nearest harbour within 3 s with location granted.
- [ ] Airplane mode: yesterday's cached table opens, with the "cached" badge.
- [ ] Rotate the phone on the curve screen: one curve, no flicker.
- [ ] Spanish locale: no English string on the three main screens.

## 2. Devices

Pixel 6a (Android 15), Galaxy A14 (Android 14), the Android 12 emulator.

## 3. Last runs

### 1.4.2 (2026-11-19)

All four checks pass on the Pixel and the A14. The emulator fails check 1 (location never resolves on the emulator, known since 1.2; not a product bug).

### 1.4.1 (2026-11-05)

Check 3 failed on the A14: the curve drew twice. Fixed before shipping (see CHANGELOG 1.4.1).

## 4. Pending for the maintainer

- Try the 1.5 offline sync build on the A14 with a real harbour file of more than 2 MB. The emulator cannot reproduce the slow storage.
- Decide whether the "cached" badge stays after a successful refresh or disappears (two readers found it confusing, one found it reassuring).
