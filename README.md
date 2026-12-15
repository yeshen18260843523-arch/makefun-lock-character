# Lock the Character, Lock the Look

[![make.fun contest](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yeshen18260843523-arch/makefun-lock-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yeshen18260843523-arch/makefun-lock-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

An entry for the make.fun contest "Lock the Character, Lock the Look":
a single-line, sub-1000-character formula for keeping an original
animated character visually identical across every shot.

## The idea

Mina Vale — teal bob with one white streak, freckle triangle, mustard
raincoat, red boots — is invented for this entry, and her look is
pinned down before any generation happens: a reference sheet first,
then a shot template that repeats her anchors verbatim, continuity
rules (fixed seed, LoRA/adapter, last-frame-to-first-keyframe
chaining), one locked voice with phoneme lip-sync, and a freeze-frame
QC pass against the sheet. The punchline of the recipe is its last
rule: when the character drifts, regenerate from the references —
adjectives alone never fix drift.

## Run it

```bash
python3 main.py
```

This validates the formula (single line, length cap, required anchors,
four palette swatches) and writes it to `/output/entry.txt`, falling
back to `./entry.txt` if `/output` is not writable.

## Why one line?

The contest format forces the whole pipeline into a single dense
line, so the formula is written as numbered stages a creator can
paste straight into a production note and follow in order.
