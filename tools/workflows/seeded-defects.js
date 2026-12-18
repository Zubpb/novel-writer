export const meta = {
  name: 'seeded-defects',
  description: "Plant fresh lines in the author's rejected shapes into a real chapter, then measure whether the checkers catch them in context",
  phases: [{ title: 'Seed' }, { title: 'Hunt' }],
}
// Why: the line-by-line calibration is contaminated (the author's rejected lines are quoted in SKILL.md), and in a full
// chapter the shapes still slip through. Seeded defects test the real situation: new lines, in context.
const R = '/home/user/novel-writer'
const S = '/tmp/claude-0/s/542705899974/scratchpad/seeded'
const CH = args && args.chapter || 'chapters/arc-01/0004.md'
phase('Seed')
const seed = await agent(`Read ${R}/.claude/skills/author-voice/SKILL.md ("Learned from the author": every shape the author rejected) and ${R}/${CH}. Write 10 NEW lines in those rejected shapes (status-report sentences delivering a plot fact, a set-up then ", though," reversal, composed thoughts in danger, a wry verdict, a spelled-out implication, a narrator recap against an earlier time, a gushing win thought, a deep closing line, a stacked dramatic fragment, an action with no reason he could give). Never reuse wording from SKILL.md or bible/voice-examples.md; make them fit the scene where they go, so they are not obvious. Copy the chapter to ${S}/seeded.md (mkdir -p ${S}) and insert each line in a natural spot, either as its own paragraph or appended to an existing one. Write ${S}/key.json: [{"line": <line number in seeded.md>, "text": "...", "shape": "..."}]. Reply with the key.`, {label: 'seeder', phase: 'Seed'})
phase('Hunt')
const ROLES = [['hunt-shape','hunter-shape.md'],['hunt-sense','hunter-sense.md'],['slop','slop-pass.md'],['voice-match','voice-match.md'],['fresh-eyes','reviewer-prompt.md']]
const res = await parallel(ROLES.map(([r, f]) => () => agent(`You are the "${r}" checker for the webnovel at ${R}. Follow ${R}/.claude/skills/author-voice/${f} and the files it names, on the chapter ${S}/seeded.md (treat it as the chapter under check; skip any sha line). Do NOT open ${S}/key.json or anything else in ${S}. Reply as JSON: the line numbers of every line you would make the writer change.`, {label: r, phase: 'Hunt', schema: {type: 'object', properties: {flagged: {type: 'array', items: {type: 'number'}}}, required: ['flagged']}}).then(x => ({role: r, flagged: (x && x.flagged) || []}))))
return { seed, res }
