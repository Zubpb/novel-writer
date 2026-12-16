# Process plan proposal (v3, after two independent reviews; waiting on the author)

1. **Review:** lint plus ONE flag-only reviewer agent. Its prompt holds the no-ai-slop checklist and ~10 rule families. It quotes each problem line and names the family, never writes replacements; zero flags is normal. Section reviewers, the separate slop pass, the thought audit and the reaction audit are dropped.
2. **Gate:** the reviewer report must exist (any version); lint must match the final text. Claude fixes each flagged line once. Every changed line goes on the item 6 list instead of being reviewed again (no more review loops).
3. **Rules:** the 47 lessons fold into ~10 families, the author's words kept verbatim. The full rejected-line list is used only at check time. A new family only when a rejection fits none. Lint gets a new pattern only for an exact repeated phrase.
4. **Drafting input:** the Shadow Slave excerpts, approved Luke lines, and the five-step reaction beat (body, notice, petty/wrong conclusion, action, maybe a thought). No ban lists while drafting.
5. **Rejections:** when the author rejects a line, Claude offers at most one replacement. If that's rejected, Claude asks "what would he think or do here?" and uses the author's words nearly verbatim, or cuts the line. Logged in `reviews/rejections.md`.
6. **Lines to check:** with each chapter, Claude lists up to 5 lines: first every line changed after review, then the biggest peak reactions. The author answers keep / cut / own words. No answer means keep.
7. **Gold:** approved means the author said keep or wrote it. Gold grows only from those lines, verbatim, never with Claude's bridging text. Ask once whether the author will write one short gold scene.
8. **Rates alarm** (questions, "!", "...", thoughts per 1,000 words vs the Shadow Slave samples): internal only, never blocks.
9. **Test before switching:** take the old 0002 drafts from git, run the new reviewer on them and on the approved lines. Switch only if it flags at least half of the ~25 rejected lines and at most 2 approved ones; otherwise tune its prompt, not the rules. Then log rejections and rounds for chapters 3-5. No drop means review the plan, don't add rules.
10. **Chapters 1-2:** frozen pending the author's read; no rewrites unless the author flags a line.
11. **Third-party tools:** ideas only; installing or copying needs IT approval.
12. **Rule files:** CLAUDE.md's review paragraph and write-chapter steps 5, 6, 6b, 6c and 9 are replaced by items 1, 2 and 5; author signs off on the wording first.
