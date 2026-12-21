chapter-sha256: 210c9cb67b5b5cbb6b62754e75a0d6f93cddc3fa9733ddfdd92e732a56337fdf

# Progression delta re-check, chapter 0008, version c0008v1 (round 1)

Read: role file, previous report (c0008v2 in old/), c0008v1.diff, the changed paragraphs; ran `tools/stats.py log --after 0008` and `sheet --after 0008` / `--after 0007`.

Checked:
- Number change: EXP +0.08 to +0.11 and Strength 2.76 to 3.08. The script log (#20) gives the marmot as EXP +0.11 = 1.69, and the sheet after 0008 shows Strength 3.08, so both now match the script exactly. (Strength was 2.90 after 0007, so the gain is +0.18, which the script produced; the chapter says "moved. Barely", which is fair at this scale.)
- "Eleven beetles": beetle = +0.01 (0005 #11), marmot = +0.11, so exactly eleven. Still comes from his own counting habit and keeps the felt contrast (earned but small).
- Earned, felt and used are untouched: skin-biting beat (Bite Lv. 1 used against the earlier failures), stomach-full body beats, and the "goat was free, this one earned" paragraph are not in the diff.
- No new gain added, no gain bigger than the curve gives. Rhythm unchanged: small step here, bigger jump owed in 0009.

Flags: none.

VERDICT: PASS
