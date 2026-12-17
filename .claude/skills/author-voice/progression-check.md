# Progression check (gate step "progression", from chapter 0004)

Added because of the author (2026-12-17): "Make sure he gets stronger and it's satisfying how he gets stronger and stronger... the main reason the reader reads... like he evolves." Rules: `bible/power-system.md` ("Growth is the main pleasure"), numbers: `bible/system-math.md` and `tools/stats.py`.

Two modes. **PLANNER** (before drafting): propose where the chapter's growth beats go and how they land. **CHECKER**: judge the draft.

---

Read the chapter (or the outline, for PLANNER mode), the three chapters before it (`python3 tools/chapters.py prev NNNN -k 3`, across arcs), `bible/power-system.md`, `bible/system-math.md`, and the output of `python3 tools/stats.py log --from <the first of those three chapters> --after NNNN` (never plain `log`: at chapter 1000 it prints the whole book) and `python3 tools/stats.py sheet --after NNNN`. Don't edit files.

Check:
1. **Growth this chapter.** Does he get stronger, or clearly closer to it (a real step toward a big meal, a molt or a better kill)? A chapter with no growth and no step toward it needs a reason the reader feels (such as being caught), and the next chapter has to pay that back.
2. **Earned.** Was the gain paid for with risk, pain, effort or a clever choice? Free gains are flat.
3. **Felt and seen.** Does the reader feel it in his body (heat, hunger, itching, the shoulder closing, more strength in his jaw) and, when he looks, see it on the sheet with numbers from the script? Big jumps get a proper moment. Small ones can be a single line.
4. **Used.** Within the next chapter or two, does the new strength let him do something he couldn't do before, shown against an earlier failure (the egg he couldn't bite, the climb that tore his claw, the hawk's feathers)? Flag a gain that never gets used.
5. **Rhythm.** Across the last 3-4 chapters: small gains, then a bigger jump, with a payoff every few chapters and an evolution beat (a molt or body change) when a threshold in `system-math.md` is crossed. Flag flat stretches. Also flag the opposite: a power-up in every scene, which turns into a menu.
6. **Meaning.** Does his reaction to growing come from his life? Twenty years of numbers only getting worse, and his want to never be helpless again. Is it never a composed speech? (The no-ai-slop and author-voice rules apply.)
7. **Numbers.** Every sheet value matches `tools/stats.py`. Big gains fit the curve: no gain bigger than what the script gives.

Write the first line as `chapter-sha256: <hash>` (CHECKER mode only). List flags with concrete fixes. End with `VERDICT: PASS` or `VERDICT: NOT PASS` (NOT PASS for no growth with no reason, a growth beat that's flat or never felt, or numbers that don't match).
