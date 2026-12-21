chapter-sha256: 8a34228bad4e58b6906256bca7290f8f1eab3590b962e29f1e3d3f84e17350b0

# Continuity delta check, c0009v1 (vs. previous pass c0009v3 in old/)

Checked: the diff, the changed paragraphs in the chapter, `tools/stats.py sheet --after 0008/0009`, log --chapter 0009, 0004 (first sheet), 0008 (marmot sheet), outline 0009.

## What the diff changes and the result
- **Sheet numbers (the one substantive change).** Now Strength 4.36 / Toughness 3.69 / Endurance 3.72. These match `stats.py sheet --after 0009` exactly and outline 0009. The old v3 values (3.40/3.43/3.01) were stale against the engine; this fixes that. Previous values (3.08/2.73/2.76) match the engine after 0008 and the 0008 page.
- **"Since the first time he'd seen it, under the fallen tree, his Strength had grown by half."** First sight was 2.90 (0004, confirmed); 2.90 to 4.36 is +50%. Correct. (My earlier report's 2.70 was wrong; 2.90 is right.)
- **"Strength had moved several times further than the whole marmot had pushed it"**: marmot +0.18 to 3.08 per the page/engine, goat +1.28; about 7x. Fine. "The other two nearly as far": +0.96 and +0.96 against +1.28; fine.
- **EXP +0.80 and the 0.80 vs first goat 1.50 puzzle:** the explicit numbers were removed from the page, leaving "Hang on. The goat on the grass gave me way more than that." Still consistent with 0004 (+1.50) and the log (#24, +0.80). The suspicion stays rough.
- **Closing paragraph:** "her food ... paid less than the goat on the grass, which still beat everything else he'd eaten put together." Holds: first goat 1.50 versus beetles, marmot (+0.11) and the rest. The old "paid him half" is gone; no new claim.
- **Hawk lead-in** unchanged in fact (0003 fair fight, 0006 scream).
- **Dawn departure:** merged into one paragraph, same events (she leaves at dawn of day 7, wings twice). No change in position or time.
- **Other edits** (marmot smear, steam lump, root grabs, "She took the root instead", "pulled, and he didn't come", wet lump, "pinched him at all") are line merges with no change of fact, position, body or object state. Lump still on the branch, still wet, positions unchanged; the root sequence is the same.

## Flags
None new. The v3 optional small flags (horns eaten but bones left; slab direction) are unchanged and non-blocking.

## New canon
None added by this revision.

VERDICT: PASS