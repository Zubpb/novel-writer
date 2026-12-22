export const meta = {
  name: 'chapter',
  description: 'One chapter: a writer, four fresh pairs of eyes, one fix by the writer, bookkeeping',
  phases: [{ title: 'Write' }, { title: 'Fresh eyes' }, { title: 'Fix' }, { title: 'Books' }],
}
// The point is only to split the work so people who haven't seen the chapter look at it (author, 2026-12-22). No rules.
// args: { num: '0001', note?: string, draft?: path (check this draft instead of writing one) }
const R = '/home/user/novel-writer'
const N = String(args.num).padStart(4, '0')
const ARC = args.arc || '01'
const CH = `${R}/chapters/arc-${ARC}/${N}.md`
const REV = `${R}/reviews/${N}`
const list = role => `Read the files that \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role ${role}\` lists.`

phase('Write')
if (args.draft) {
  await agent(`Run: mkdir -p ${REV} && rm -f ${REV}/* && cp "${args.draft}" ${CH} && cp ${CH} ${REV}/draft.md. Reply "done".`, {label: 'load draft', phase: 'Write', model: 'haiku'})
} else {
  await agent(`Write chapter ${Number(N)} of this webnovel, about 2,000 words; when you get there, find a good place to stop, and the rest goes in the next chapter. ${list('drafter')} Tell it however you like, and trust the reader to get things without explaining them; the outline is the story, and you can change how it gets there. The author wants the climb from weak to strong to feel like a great game: he gets something in every chapter, it's earned, it means something to him, and he gets to use it.${args.note ? ` From the author: ${args.note}` : ''}
If it shows the game system: bible/system-format.md has the look, and the numbers come from the engine (put the chapter's events in state/arc-${ARC}.json, then \`python3 tools/stats.py log --chapter ${N}\` and \`sheet --after ${N}\`; \`python3 tools/check_numbers.py ${CH}\` must pass).
Save it to ${CH} with the title as "# Chapter ${Number(N)}: Title", thoughts in *italics*, "---" between scenes. Then run: mkdir -p ${REV} && rm -f ${REV}/* && cp ${CH} ${REV}/draft.md. Reply with the title.`, {label: 'writer', phase: 'Write'})
}

phase('Fresh eyes')
const end = f => `If it's fine, say so. Don't edit the chapter. Save what you'd tell the writer to ${REV}/${f}.md and reply with it.`
const notes = await parallel([
  () => agent(`Read about Luke in ${R}/bible/characters/mc.md, then read ${CH}. Does he act like himself? ${end('luke')}`, {label: 'is it Luke?', phase: 'Fresh eyes'}),
  () => agent(`Read ${CH}${Number(N) > 1 ? ` and the chapter before it` : ''}. Go through it line by line: would he really do, say, think or know that, and why? Be blunt about every line where the answer is no, and about any mistakes. ${end('sense')}`, {label: 'does it make sense?', phase: 'Fresh eyes'}),
  () => agent(`${list('checker')} Does chapter ${CH} fit the lore, and is there a good spot for some foreshadowing? ${end('lore')}`, {label: 'lore', phase: 'Fresh eyes'}),
  () => agent(`You read webnovels for fun. Read ${CH} and nothing else${Number(N) > 1 ? ' except the chapter before it' : ''}. Is it good? What's bad about it? Does anything feel forced? ${end('reader')}`, {label: 'is it good?', phase: 'Fresh eyes'}),
])

phase('Fix')
const fix = await agent(`This is chapter ${Number(N)} of a webnovel: ${CH}. ${list('drafter')} Four people read it and their notes are below. Fix what's really wrong and leave the rest as it is; they won't all be right. If something doesn't make sense, change it instead of explaining it. Keep it at about 2,000 words. Edit the file, then reply with what you changed.

${notes.map((c, i) => `## ${['Luke', 'Sense', 'Lore', 'Reader'][i]}\n${c || '(no notes)'}`).join('\n\n')}`, {label: 'fix', phase: 'Fix'})

phase('Books')
const books = await agent(`Chapter ${N} (${CH}) of this webnovel is finished; don't change it. Update the project's notes in ${R} from its text:
- bible/characters/mc.md: rewrite only CURRENT STATE.
- plot/threads-open.md: what was planted, fed or paid off.
- outlines/${N}.md: under "## New in this chapter", the new facts (replace an old list).
- summaries: follow \`python3 tools/make_summaries.py prompt ${N}\`, then \`python3 tools/make_summaries.py check ${N}\`.
- STATE.md: "Last chapter written".
- bible files where the chapter now says something different; the chapter wins, except over bible/secrets.md, where you report the clash.
Then run \`python3 tools/review_gate.py numbers ${N}\`, \`python3 tools/review_gate.py check ${N}\` and \`python3 tools/export_chapter.py ${N}\`. Don't commit.
Reply with the title, word count, new facts, any clash with the secrets, and the output of those commands.`, {label: 'bookkeeping', phase: 'Books', model: 'sonnet'})
return { notes, fix, books }
