chapter-sha256: bbe688be61d60abb17e7ac7671316afad24700dd6c582d9b840fb58c4392defc

# Progression check (CHECKER, delta), chapter 0004, version c0004v1

Read: progression-check.md, my previous report (old/c0004v2-progression.md), c0004v1.diff, the sheet block in context, and the output of `tools/stats.py sheet --after 0004` and `log`.

## What I checked
1. The diff changes only the status-sheet values (EXP 1.55 -> 1.57; Strength 2.90, Toughness 2.71, Speed 1.50, Endurance 2.57, Senses 3.50). All now match `tools/stats.py sheet --after 0004` exactly, and EXP 1.57 = 0.07 (egg) + 1.50 (goat), matching the notice 【EXP +1.50】 in the text. Both sheet blocks in the chapter (the first sighting and the re-read) carry the same values.
2. Growth, earned, felt, used, rhythm, meaning: the prose is untouched, so those earlier judgments stand (goat eaten after failed bites and a risky ribcage entry; heat felt in legs, shoulder and jaw; hide/torn-toe setups intact). The smaller numbers fit the author's request for small and decimal stats at the start. No gain exceeds the script's curve.
3. Note only: the earlier checks referenced the old large values (Strength 270 etc.). The "before" for the strength jump in the text (hide beating his teeth, root bending easily) is felt qualitatively, so no prose depends on the old numbers.

## Flags
None.

VERDICT: PASS
