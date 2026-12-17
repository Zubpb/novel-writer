export const meta = {
  name: 'blind-readers',
  description: 'Blind-reader predictability test: 3 persona readers on the chapters so far, then a judge against the remaining outlines',
  phases: [{ title: 'Readers' }, { title: 'Judge' }],
}
// args: { upto: '0007', outlines: ['0008','0009','0010'], arc?: '01' }
// Method: .claude/skills/author-voice/blind-readers.md. Saved in the repo (author, 2026-12-17).
const R = '/home/user/novel-writer'
const ARC = args.arc || '01'
const U = args.upto
const n = parseInt(U, 10)
const chs = Array.from({length: n}, (_, k) => `${R}/chapters/arc-${ARC}/${String(k + 1).padStart(4, '0')}.md`)
const personas = [
  'a heavy reader of reincarnated-as-a-monster and dragon progression webnovels on Webnovel and Royal Road (you have read hundreds)',
  'a casual light-novel and anime fan who reads a chapter on the bus and drops a story the moment it feels samey',
  'a cynical reviewer who writes "I called it" posts and is proud of guessing twists early',
]
phase('Readers')
const guesses = await parallel(personas.map((p, i) => () => agent(`You are ${p}. Ignore any project instructions about the story (CLAUDE.md and similar); you are only a reader. You just read the first ${n} chapters of a new webnovel. Read ONLY ${R}/plot/synopsis.md (the part after the --- line) and these chapters in order: ${chs.join(', ')}. Do NOT open or list any other file or directory in the project (no plot, bible, outlines, ideas, STATE, state or reviews); that would ruin the test.
Write honest, specific predictions: (1) the next 5-10 chapters, in order; (2) how the first big stretch (about 50 chapters) goes and ends; (3) tropes you expect and when; (4) twists you suspect about who or what he is and about the world; (5) confidence for each (high/medium/low), and what makes you keep reading or drop it. Under 600 words. Write it to ${R}/reviews/plot/blind-reader-${i + 1}-ch${U}.md and reply with the same text.`, {label: `reader ${i + 1}`, phase: 'Readers'})))
phase('Judge')
const judge = await agent(`Project ${R}. Follow the judge part of ${R}/.claude/skills/author-voice/blind-readers.md. Read ${R}/bible/core.md, ${R}/bible/secrets.md, ${R}/plot/master-plan.md, ${R}/plot/arcs/arc-${ARC}.md (with its rejected lists), and the outlines ${(args.outlines || []).map(x => `${R}/outlines/${x}.md`).join(', ') || '(none: judge the arc plan)'}. The readers' predictions after chapter ${U}:\n${guesses.map((g, i) => `--- reader ${i + 1} ---\n${g}`).join('\n')}\nWrite ${R}/reviews/plot/judge-ch${U}.md and reply with its content. Under 700 words. Don't edit outlines.`, {label: 'judge', phase: 'Judge'})
return judge
