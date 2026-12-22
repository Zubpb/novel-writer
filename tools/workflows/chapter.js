export const meta = {
  name: 'chapter',
  description: 'One chapter: lore planner, writer, four checkers, one fix by the writer, bookkeeper',
  phases: [{ title: 'Lore' }, { title: 'Write' }, { title: 'Check' }, { title: 'Fix' }, { title: 'Books' }],
}
// Every agent gets its job and what to read, and nothing else. No style rules (author, 2026-12-22).
// args: { num: '0001', note?: string }
const R = '/home/user/novel-writer'
const N = String(args.num).padStart(4, '0')
const ARC = args.arc || '01'
const CH = `${R}/chapters/arc-${ARC}/${N}.md`
const REV = `${R}/reviews/${N}`
const list = role => `Read the files that \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role ${role}\` lists. Ignore any older version of chapter ${N} or later: the book is being rewritten from the start.`
const note = args.note ? `\nFrom the author: ${args.note}` : ''

phase('Lore')
const lore = await agent(`You plan the lore for chapter ${N} of a long webnovel. ${list('planner')}
Decide what this chapter could plant, feed or pay off, and how it would sit naturally inside the scenes in the outline. If something doesn't fit here, leave it out; "nothing" is a fine answer. Also say what this chapter must not give away. Don't edit any files. Reply with your plan in under 300 words.`, {label: 'lore planner', phase: 'Lore'})

phase('Write')
await agent(`You are the writer of this webnovel. ${list('drafter')}
Write chapter ${N} from its outline, about 1,800 to 2,500 words, close third person on Luke, past tense, British spelling. How you tell it is up to you.${note}
The lore planner's notes, to use where they fit:
${lore}
If the outline shows system text or game numbers: put this chapter's events in ${R}/state/arc-${ARC}.json (replacing any it has for ${N}), and copy the system lines from \`python3 tools/stats.py log --chapter ${N}\` and \`python3 tools/stats.py sheet --after ${N}\`; \`python3 tools/check_numbers.py ${CH}\` has to pass.
Format: "# Chapter ${Number(N)}: Title", thoughts in *italics*, "---" between scenes. Save it to ${CH}. Then empty ${REV} (create it if needed) and copy the chapter to ${REV}/draft.md. Reply with the title.`, {label: 'writer', phase: 'Write'})

phase('Check')
const save = f => `Don't edit the chapter. Save your report to ${REV}/${f}.md and reply with it. Only raise what matters, quote the lines you mean, and say so if it's good as it is.`
const checks = await parallel([
  () => agent(`Read who Luke is in ${R}/bible/characters/mc.md, then chapter ${CH}. Would he think, say and do all this? Tell the writer where he stops being himself, and where more of him could come through. ${save('luke')}`, {label: 'luke check', phase: 'Check'}),
  () => agent(`Read only ${CH}, a chapter of a novel, and no other file. Describe the main character as a person: what he's like, what drives him, what's funny or annoying about him, and what you can't tell. Quote what gave you each impression. Save it to ${REV}/blind-luke.md and reply with it.`, {label: 'blind luke', phase: 'Check'}),
  () => agent(`You keep the lore of a long webnovel. ${list('checker')} Check chapter ${CH} for anything that contradicts the lore or earlier chapters, gives a secret away too early, or misses an easy chance for quiet foreshadowing. ${save('lore')}`, {label: 'lore check', phase: 'Check'}),
  () => agent(`You read webnovels for fun. Read what a reader has seen so far: the files \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role reader\` lists, and nothing else in the project. Then tell the writer what you thought of the latest chapter: where you were hooked, where you drifted, whether you'd read the next one, and every mistake you found (typos, things that don't make sense, someone in the wrong place, something said twice). ${save('reader')}`, {label: 'reader', phase: 'Check'}),
])

phase('Fix')
const names = ['Luke check', 'Blind reader describing Luke', 'Lore check', 'Reader']
const fix = await agent(`You wrote chapter ${N} of this webnovel (${CH}). ${list('drafter')}
Your readers' notes are below. Use what makes the chapter better and ignore what doesn't; correct every real mistake. The blind reader hadn't been told who Luke is, so compare that with ${R}/bible/characters/mc.md to see what's coming across. Edit the chapter in place, and read it through once more when you're done. Any system lines still have to pass \`python3 tools/check_numbers.py ${CH}\`.
Reply with what you changed, what you left alone and why.

${checks.map((c, i) => `## ${names[i]}\n${c || '(no report)'}`).join('\n\n')}`, {label: 'writer (fix)', phase: 'Fix'})

phase('Books')
const books = await agent(`You keep the books for this webnovel. Chapter ${N} (${CH}) is finished; don't change it. In ${R}, from its text:
- bible/characters/mc.md: rewrite CURRENT STATE.
- plot/threads-open.md: note what was planted, fed or paid off.
- outlines/${N}.md: under "## New in this chapter", list every new fact the writer invented.
- summaries: follow \`python3 tools/make_summaries.py prompt ${N}\` (replace old ones), then \`python3 tools/make_summaries.py check ${N}\`.
- STATE.md: update "Last chapter written".
- bible files for other people or places, if the chapter added facts.
Then run \`python3 tools/review_gate.py numbers ${N}\`, \`python3 tools/review_gate.py check ${N}\` and \`python3 tools/export_chapter.py ${N}\`. Don't commit. If one fails, report it as it is.
Reply with the title, word count, the new facts, and the output of those three commands.`, {label: 'bookkeeper', phase: 'Books', model: 'sonnet'})
return { lore, fix, books }
