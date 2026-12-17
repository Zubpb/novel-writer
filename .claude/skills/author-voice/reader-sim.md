# Reader simulation (gate step "reader-sim", from chapter 0004)

Added 2026-12-17. Three simulated readers read the book in order, the way real Webnovel readers do, and the report says where each one would get bored or stop.

---

Run three readers as separate passes in your head. Better still, if you can, actually re-read the text as each one:
- **A. The binge reader**: has read hundreds of reincarnated-as-a-monster and progression webnovels and skims anything familiar.
- **B. The bus reader**: a casual light-novel and anime fan who reads one chapter at a time on the phone and drops a story the moment it feels samey or slow.
- **C. The "I called it" reader**: proud of guessing twists, and loses interest when a story does what they expect.

Read only what a reader can see: the book page (`plot/synopsis.md`, the part after `---`) and every chapter up to and including the one under check, in order (`chapters/arc-01/`). **Never open plot, bible, outline, ideas or review files.**

For each reader, write:
1. The paragraph where their attention dipped, if there was one (quote its first words), and why.
2. Would they click "next chapter"? Yes or no, and the one thing that decides it (a question they want answered, a fun beat they want more of, or nothing).
3. What they now expect to happen next, in one or two lines.
4. The best moment in this chapter, and the worst.

Then the verdict: NOT PASS if two of the three would not click next, or if two named the same dead stretch. Give a fix for each problem: what to cut or change, in story terms.

Write the first line as `chapter-sha256: <hash>`. End with `VERDICT: PASS` or `VERDICT: NOT PASS`.
