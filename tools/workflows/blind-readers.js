export const meta = {
  name: 'blind-readers',
  description: 'Blind-reader predictability test: 3 persona readers on the chapters so far, then a judge against the remaining outlines',
  phases: [{ title: 'Readers' }, { title: 'Judge' }],
}
// args: { upto: '0007', outlines: ['0008','0009','0010'], arc?: '01' (default: the arc of upto) }
// Method: .claude/skills/author-voice/blind-readers.md. Saved in the repo (author, 2026-12-17).
const R = '/home/user/novel-writer'
const U = String(args.upto).padStart(4, '0')
// What a reader has: tools/context.py READER mode (book page, summaries of older chapters, the last ~5 in full).
// It works at chapter 1000 the same as at chapter 3; early on it is simply every chapter in full.
const ARC = args.arc ? String(args.arc).padStart(2, '0') : (await agent(`In ${R}, run: python3 tools/chapters.py arc ${U}. Reply as JSON with the printed value as arc.`, {label: 'resolve arc', schema: {type: 'object', properties: {arc: {type: 'string'}}, required: ['arc']}})).arc
const n = U.replace(/^0+(?=\d)/, '')
const READLIST = `the files that \`cd ${R} && python3 tools/context.py ${U} --role reader\` lists, in its order (the book page ${R}/plot/synopsis.md, the part after the --- line; summaries of older chapters; the last chapters up to ${U} in full)`
const personas = [
  'a heavy reader of reincarnated-as-a-monster and dragon progression webnovels on Webnovel and Royal Road (you have read hundreds)',
  'a casual light-novel and anime fan who reads a chapter on the bus and drops a story the moment it feels samey',
  'a cynical reviewer who writes "I called it" posts and is proud of guessing twists early',
]
phase('Readers')
const guesses = await parallel(personas.map((p, i) => () => agent(`You are ${p}. Ignore any project instructions about the story (CLAUDE.md and similar); you are only a reader. You just read the first ${n} chapters of a new webnovel. Read ONLY ${READLIST}. Do NOT open or list any other file or directory in the project (no plot, bible, outlines, ideas, STATE, state or reviews, and no chapter the list doesn't give in full); that would ruin the test.
Write honest, specific predictions: (1) the next 5-10 chapters, in order; (2) how the current big stretch (the arc you are in, about 50 chapters) goes and ends; (3) tropes you expect and when; (4) twists you suspect about who or what he is and about the world; (5) confidence for each (high/medium/low), and what makes you keep reading or drop it. Under 600 words. Write it to ${R}/reviews/plot/blind-reader-${i + 1}-ch${U}.md and reply with the same text.`, {label: `reader ${i + 1}`, phase: 'Readers'})))
phase('Judge')
const judge = await agent(`Project ${R}. Follow the judge part of ${R}/.claude/skills/author-voice/blind-readers.md. Read ${R}/bible/core.md, ${R}/bible/secrets.md, ${R}/plot/master-plan.md, ${R}/plot/arcs/arc-${ARC}.md (with its rejected lists), and the outlines ${(args.outlines || []).map(x => `${R}/outlines/${x}.md`).join(', ') || '(none: judge the arc plan)'}. The readers' predictions after chapter ${U}:\n${guesses.map((g, i) => `--- reader ${i + 1} ---\n${g}`).join('\n')}\nWrite ${R}/reviews/plot/judge-ch${U}.md and reply with its content. Under 700 words. Don't edit outlines.`, {label: 'judge', phase: 'Judge'})
return judge
