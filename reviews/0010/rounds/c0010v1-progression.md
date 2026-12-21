chapter-sha256: 924896ce44179d0c0e236622c3099b9f921c49093f93624146e76273bc8a8f88

# Progression delta re-check (CHECKER), chapter 0010, version c0010v1

Read: progression-check.md, my previous report (old/c0010v3-progression.md), c0010v1.diff, and ran `tools/stats.py log --from 0007 --after 0010` and `sheet --after 0010`.

The diff is mostly line-merging and trimming, plus three number changes: kill EXP +0.44 to +0.49, hawk meal EXP +0.57 to +0.59, sheet EXP 3.48 to 3.60. It also removes the "Strength said 3.40" callback.

Checked:
1. Growth: unchanged. Bite Lv. 2, Clinging Bite Lv. 1, the kill, the hawk meal and the first molt are in the same order.
2. Earned: unchanged. The risk and pain beats (cheek, belly, torn claw, shaking) are kept in the merged lines.
3. Felt and seen: the numbers now match the script exactly (log #29 +0.49 = 3.01, #30 +0.59 = 3.60, sheet EXP 3.60, skills Climbing 2, Bite 2, Clinging Bite 1). The itch/loose-teeth beat is unchanged. The sheet shows Strength "--" and the rewritten line no longer cites a number, so there is no mismatch.
4. Used: the egg callback and bite-through-feathers contrast with five days ago survive intact.
5. Rhythm and 6. Meaning: no change.
7. Numbers: all match tools/stats.py.

Flags: none.

VERDICT: PASS
