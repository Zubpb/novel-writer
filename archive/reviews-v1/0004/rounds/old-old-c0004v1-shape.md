chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# Shape check, 0004 "Leftovers" (c0004v1)

**Story words (tools/wordcount.py): 1,727** (target 1,500-2,000; 17 system lines not counted). No cut or split needed.

1. **Length: PASS.** 1,727, in range.

2. **Ending: PASS.** Ends on a new thing arriving, concrete and in the present: "Next to Name, where Luke should have been, there were two dashes and nothing else." No callback, no deep line, no sleep. Matches outline beat 6. Nit, optional: the very last clause "and stared at the empty line" is close to the rejected staring-shot closer (rulebook rule 4). Smallest fix: "...but the dashes stayed, and he lay under the roots with his heart still going, waiting for his name to show up." (keeps it on what he wants, not a camera shot). Not a must-fix.

3. **Payoff: PASS.** Several: first real meal, `【EXP +150】`, the heat that turns the cuts to an itch, the cough that never comes in the run (the heart beat, done as one action: "he braced for the cough... It didn't come, so he kept going"), and his first sheet.

4. **Hook: PASS.** Two: the sheet with `Name: --` / `Race: ???`, and the footprint owner "coming back" for the goat while he hides a short run away.

5. **Opening: PASS.** 0003 ends with him starting down "as fast as his ribs would let him"; 0004 opens mid-descent the same day ("By midday the cloud had sunk to meet him, and Luke was climbing down through the thick of it"). Clean pickup, no re-description of 0003.

6. **Pacing: PASS.** Every stretch has him reacting. The cloud descent is one paragraph, the drink and the healing test one more, then straight to the smell. The fear (para 41) gets its full size before the run, as the outline asked. No repeated beats; the three "warmth" mentions each move (spreads, drains out at the footprint, comes back stronger).

**MUST FIX (the sheet's format, line 67):** the sheet ends with
```
Climbing: 1
```
That is the old `Climbing: 2` shape that `bible/system-format.md` says fails (author, 2026-12-17: skill lines are `Name Lv. N` under a `Skills:` heading). The engine (`python3 tools/stats.py sheet --after 0004`) prints:
```
Skills:
Climbing Lv. 1
```
Replace line 67 with those two lines, so the chapter's closing payoff shows the format the author approved. The author would notice this on the one screen the chapter ends on.

VERDICT: NOT PASS
