chapter-sha256: 100f67873148be575b9e2ade0c5a8dd47f7acba81246847a053a297dd14c7f29

# 0004 c0004v1: point of view and secrets check

Read: the checker reading list from `tools/context.py 0004 --arc 01 --role checker` (benchmark in full, secrets, threads, mc.md CURRENT STATE, foster mother, outline, chapters 1-3), then the chapter.

## 1. Only what he knows

No narrator foresight anywhere. Every inference is his and is reasoned on the page (flies on the eye, so dead; stripped ribs, so something ate first; wet skin, so today; marrow gone, so it comes back). The EXP line is handled from inside his head (games, "had not killed anything", dizziness, hallucination), and the sheet's return is tied to that guess ("even though he wasn't dizzy any more"). Good.

Two small knowledge stretches (minor, not must-fix):

- Line 15: "He already knew what that was going to taste like, and he was drooling anyway."
  He has never eaten raw heart; all he has to go on is the smell and his own blood from the cheek. Fix: "He could already smell what it was going to taste like, and he was drooling anyway."
- Line 47: "He knew what would be coming back for it."
  "What" reads as if he knows the creature. He only knows its tooth grooves and its foot. Fix: "He knew the thing with that foot would be coming back for it."

## 2. His feelings fit his life

Fits. The cough on the stairs ("bend him double over the banister at the top of every staircase") matches chapter 1's coughing fits and a home life between hospital stays. "In every game he had ever played" is the gamer reflex used once, raw. No dragon mother, no Lily line in this chapter, no grief he couldn't have. The healing guess ("Back in the egg, the ache had drained out of his arms") is something he lived in chapter 1. The fear beat is sized to what he saw.

## 3. Secrets stay hidden

- The footprint (the foster mother's): described only as a monster's foot, "four toes and a heel pad". Nothing likens it to his own foot or to the cave skeleton. Not pointed. Good.
- The heart as her gift: "the soft dark middle of the goat was still there, torn but mostly whole". Reads as luck; on a reread it was left. Not pointed. Good.
- EXP from eating: "he had not killed anything... The goat had been dead" plus "What was in that heart?!" draws attention to the mechanic (eating pays, hearts pay most), which is open canon in-world (power-system.md), not to secret #1. Acceptable.
- The sheet: `Race: ???` and the `--` fields shown, and he stops on Name only. No explanation offered, no "glitch" guess yet (that is 0005's beat). Nothing contradicts any secret's answer.

## 4. Threads

- **T01 planted (0004):** the first full sheet, `Race: ???`, `Name: --`, `Class: --`, `Level: --`, `Storage: --`; he reads only Name ("two dashes and nothing else").
- **T16 fed (0004):** the system's first appearance is caused by eating (`【EXP +150】` after the heart), with his own game logic saying EXP is for killing.
- Foster mother first appearance (her footprint, the bone grooves, the cracked marrow bone); the heart left for him (system-math taste call 11). Not a numbered thread; record under the foster mother's file / T19 context for bookkeeping.

## 5. Original story

Nothing borrowed from Shadow Slave's setting, premise or tropes. The system's plain-lines look follows `bible/system-format.md`.

## Outside my role (pass to continuity / numbers)

- Lines 67-68: the sheet's skill line is `Climbing: 1` with no heading. `bible/system-format.md` (author, 2026-12-17) requires the heading `Skills:` and the `Name Lv. N` shape, and says "The old `Climbing: 2` ... shapes fail". The outline's engine sheet has it right. Fix: replace the line `Climbing: 1` with two lines, `Skills:` then `Climbing Lv. 1` (re-print with `python3 tools/stats.py sheet --after 0004`).

VERDICT: PASS
