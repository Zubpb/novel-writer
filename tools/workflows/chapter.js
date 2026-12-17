export const meta = {
  name: 'chapter-pipeline',
  description: 'One chapter end to end: planners, draft, per-paragraph Shadow Slave + pace pass, rewrite, 18 checkers, merge/re-check until all pass, bookkeeping',
  phases: [
    { title: 'Plan', detail: 'foreshadow, meaning, fun, pace planners' },
    { title: 'Draft' },
    { title: 'Shadow Slave + pace', detail: 'per-paragraph comparison and pace report' },
    { title: 'Rewrite' },
    { title: 'Check', detail: '18 checkers per round, merge between rounds' },
    { title: 'Bookkeeping' },
  ],
}
// args: { num: '0004', title_hint?: string, canon?: string, maxRounds?: number }
// Run with: Workflow({scriptPath: '/home/user/novel-writer/tools/workflows/chapter.js', args: {...}})
// Saved in the repo so the method survives the session (author, 2026-12-17). Reports land in reviews/NNNN/rounds/.
const R = '/home/user/novel-writer'
const N = args.num
const n = parseInt(N, 10)
const CH = `${R}/chapters/arc-01/${N}.md`
const RD = `${R}/reviews/${N}/rounds`
const P = `c${n}`
const prevs = [1, 2, 3].map(k => n - k).filter(k => k >= 1).reverse().map(k => `${R}/chapters/arc-01/${String(k).padStart(4, '0')}.md`)
const CANON = args.canon ? `Canon lines written by the author stay word for word: ${args.canon}.` : ''
const RULES = `Read first: ${R}/CLAUDE.md, ${R}/STATE.md, ${R}/bible/reference/shadow-slave-ch2.md (the voice benchmark, IN FULL; never copy its wording or content), ${R}/.claude/skills/author-voice/ss-rulebook.md (with its line checks and tics), the "Learned from the author" list in ${R}/.claude/skills/author-voice/SKILL.md (every rejected shape stays out), ${R}/bible/voice-examples.md, ${R}/bible/style-guide.md, ${R}/bible/core.md, ${R}/bible/secrets.md, ${R}/bible/power-system.md, ${R}/bible/system-math.md, ${R}/plot/threads-open.md, ${R}/plot/arcs/arc-01.md, ${R}/bible/places/the-mountain-region.md, ${R}/bible/characters/mc.md (CURRENT STATE), any other bible file the outline names, the outline ${R}/outlines/${N}.md, and the previous chapters in full: ${prevs.join(', ')}. ${CANON}`
const ROLES = [['slop','slop-pass.md'],['pace','pace-check.md (CHECKER mode)'],['fun','fun-check.md (CHECKER mode)'],['voice','voice-match.md'],['shape','hunter-shape.md (include the no-ai-slop checklist at .claude/skills/no-ai-slop)'],['sense','hunter-sense.md'],['thought','thought-audit.md'],['reaction','reaction-audit.md'],['stakes','stakes-check.md'],['continuity','continuity-check.md'],['pov','pov-canon-check.md'],['shape-ch','shape-check.md'],['foreshadow','foreshadow-check.md (CHECKER mode)'],['meaning','meaning-check.md (CHECKER mode)'],['series','series-check.md'],['fresh','reviewer-prompt.md (a fresh, professional reader of the whole chapter)'],['sections','reviewer-prompt.md (review section by section: split at the --- lines, a verdict on every sentence, PASS/NOT PASS per section and overall)'],['reader','reader-sim.md']]
function passed(t) { const s = String(t || '').split('\n')[0]; return s.indexOf('NOT PASS') === -1 && s.indexOf('PASS') !== -1 }

phase('Plan')
const plans = await parallel(['foreshadow-check.md','meaning-check.md','fun-check.md','pace-check.md'].map(f => () =>
  agent(`Project ${R}, a webnovel. ${RULES}\nRead ${R}/.claude/skills/author-voice/${f} and run it in PLANNER mode for chapter ${n} (outline above). Do not edit files. Under 350 words.`, {label: f, phase: 'Plan'}).then(t => `## ${f}\n${t}`)))

phase('Draft')
await agent(`Project ${R}, a webnovel. ${RULES}\nYou are the drafter of chapter ${n}. Follow ${R}/.claude/skills/write-chapter/SKILL.md steps 3-5 (beat plan internally, then draft). Close third person, past tense, British spelling, 1,500-2,000 words, title line "# Chapter ${n}: <title>" (a plain, light title${args.title_hint ? `; suggested: ${args.title_hint}` : ''}). Start where chapter ${n - 1} ends. Write like the benchmark: flowing sentences carrying his state and attitude, his reasoning on the page, his raw thoughts where they are earned (the benchmark has about 13 per chapter; aim for 8-12, never composed thoughts while he's in danger or pain, a raw swear at most). Every paragraph earns its place (story, lore, or a fun or scary beat). Open on something happening. Any number shown on the system sheet comes from ${R}/tools/stats.py, never from your head. No new canon beyond the outline unless needed; list everything new. Apply the planners' notes below. Run python3 ${R}/tools/lint_chapter.py on it and fix real hits. Write the chapter to ${CH}. Reply with the word count, the thought count and the list of new details.\n\nPLANNERS:\n${plans.filter(Boolean).join('\n\n')}`, {label: 'drafter', phase: 'Draft'})

phase('Shadow Slave + pace')
const lines = await agent(`Read ${CH} and return the line numbers (1-based) of every non-empty line that is not the title and not "---", as JSON.`, {label: 'list paragraphs', phase: 'Shadow Slave + pace', schema: {type: 'object', properties: {lines: {type: 'array', items: {type: 'number'}}}, required: ['lines']}})
const L = lines.lines
const groups = []; for (let i = 0; i < L.length; i += 3) groups.push(L.slice(i, i + 3))
const pace = agent(`Project ${R}. ${RULES}\nRead ${R}/.claude/skills/author-voice/pace-check.md and run it in CHECKER mode on ${CH} (skip the sha line). Do not edit files.`, {label: 'pace', phase: 'Shadow Slave + pace'})
const cmps = groups.map(g => agent(`Project ${R}. ${RULES}\nYour paragraphs are lines ${g.join(', ')} of ${CH}. For each: its job; the Shadow Slave passage doing the same or the closest job, quoted exactly (1-3 sentences); what Sunny's narration and voice do there that ours doesn't (attitude, reasoning, a raw thought aimed at the specific thing, how little it describes); and a rewrite done the Shadow Slave way, with the same facts, no new canon, at most 20 words longer. Canon lines stay word for word. Never copy Shadow Slave's wording or content. Do not edit files.`, {label: `compare L${g[0]}`, phase: 'Shadow Slave + pace'}))
const [pc, ...cs] = await Promise.all([pace, ...cmps])

phase('Rewrite')
await agent(`Project ${R}. ${RULES}\nYou are the single writer. Rewrite ${CH} using the pace report and the per-paragraph Shadow Slave comparisons below, so it reads like the benchmark and every paragraph earns its place. Keep every outline beat and the canon lines, add no new canon, stay at 1,500-2,000 words. Apply the ss-rulebook line checks to every paragraph. Run lint and fix new hits except long flowing sentences. Write the result to ${CH}. Make ${RD} and copy the chapter to ${RD}/${P}v1-chapter.md. Start ${R}/reviews/${N}/merge-log.md with "# ${N} merge log". Reply with the word count, the thought count, and what changed.\n\nPACE:\n${pc}\n\nCOMPARISONS:\n${cs.filter(Boolean).join('\n\n----\n\n')}`, {label: 'rewriter', phase: 'Rewrite'})

const history = []
let v = 1
const maxRounds = args.maxRounds || 5
for (let round = 1; round <= maxRounds; round++) {
  phase('Check')
  const BRIEF = `Project ${R}. Check of ${CH}, version ${P}v${v}. ${RULES}\n${v > 1 ? `The previous round's reports are ${RD}/${P}v${v - 1}-<role>.md and the merge log is ${R}/reviews/${N}/merge-log.md: confirm your earlier flags are fixed, then read the whole chapter again. ` : ''}Flag only; do NOT edit the chapter. For each flag, give the line and a concrete replacement. Compute the chapter's sha256 yourself (sha256sum ${CH}) and write your report to ${RD}/${P}v${v}-ROLE.md (ROLE = your role name). Its very first line must be exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS"; use NOT PASS only for real problems a reader or the author would notice. Reply starting with your verdict line, then the must-fix flags only.`
  const READER_BRIEF = `You are a simulated reader for the webnovel at ${R}. Follow ${R}/.claude/skills/author-voice/reader-sim.md exactly. Read ONLY ${R}/plot/synopsis.md (the part after ---) and the chapters ${R}/chapters/arc-01/0001.md through ${CH}, in order. Never open plot, bible, outline, ideas, STATE or review files. Compute the sha256 of ${CH} (sha256sum) and write your report to ${RD}/${P}v${v}-reader.md; its first line must be exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS". Reply starting with your verdict line, then the problems only.`
  const res = await parallel(ROLES.map(([r, f]) => () => agent(r === 'reader' ? READER_BRIEF : `${BRIEF}\nROLE = ${r}. Your role's instructions are in ${R}/.claude/skills/author-voice/${f}; read them fully.`, {label: `${r} v${v}`, phase: 'Check'}).then(t => ({role: r, ok: passed(t)}))))
  const failed = res.filter(Boolean).filter(x => !x.ok).map(x => x.role)
  history.push({version: `${P}v${v}`, failed})
  log(`${P}v${v}: ${ROLES.length - failed.length}/${ROLES.length} passed; failed: ${failed.join(', ') || 'none'}`)
  if (!failed.length) break
  if (round === maxRounds) break
  phase('Check')
  await agent(`Project ${R}, a webnovel. ${RULES}\nYou are the merger for ${CH}. The checker reports for version ${P}v${v} are ${RD}/${P}v${v}-*.md. Read every one: the NOT PASS ones carry must-fix flags (failed this round: ${failed.join(', ')}), and repeated should-fix items count too. Apply every must-fix in one pass. Replace a line with what he would really do or think; never make a bare cut that leaves the paragraph flat. When reports disagree on a line, or the merge log shows a line has already flipped, pick the version that satisfies both or cut that element, and say so. Never undo a fix recorded in the merge log. Keep 1,500-2,000 words, every outline beat, the canon lines, the voice and the fun beats. Run python3 ${R}/tools/lint_chapter.py and fix new hits except long flowing sentences. Edit ${CH} in place, copy it to ${RD}/${P}v${v + 1}-chapter.md, and append "## Round ${v} merge (${P}v${v} to ${P}v${v + 1})" to ${R}/reviews/${N}/merge-log.md, listing each flag as fixed or rejected, with the reason. Reply with a 3-line summary.`, {label: `merge v${v}`, phase: 'Check'})
  v++
}

phase('Bookkeeping')
const ok = history[history.length - 1].failed.length === 0
const book = await agent(`Project ${R}, a webnovel. Chapter ${n} (${CH}) has ${ok ? 'passed all checks' : 'NOT passed all checks: ' + JSON.stringify(history[history.length - 1])}. Do the bookkeeping from ${R}/.claude/skills/write-chapter/SKILL.md (bookkeeping steps), reading the final chapter text:
1. ${R}/outlines/${N}.md: add or complete "## New details invented in the draft (author to accept or reject)" with every new name, creature, place detail, body fact or rule in the final text. Mark Claude's calls.
2. ${R}/bible/characters/mc.md: replace the CURRENT STATE section with his state after chapter ${n} (where he is, injuries, hunger, what he knows and believes, what he can and can't do, any system numbers exactly as the chapter shows them).
3. ${R}/plot/threads-open.md: record any thread planted, fed or paid off, with the chapter and the quoted line.
4. ${R}/summaries/arc-01/${N}.short.md: a fact block (place, time, injuries, items, new facts) plus 2-3 plain sentences. Also ${R}/summaries/arc-01/${N}.md: about 400 words, with key lines quoted.
5. ${R}/STATE.md: update "Last chapter written" to chapter ${n} (title, word count, a one-line summary, the check result) and the "Autopilot run" section (last finished: ch ${n} pipeline).
6. Any bible place or character file that the chapter added real facts to.
7. Append "## Round ${v} (${P}v${v}): ${ok ? 'all passed' : 'not all passed'}" to ${R}/reviews/${N}/merge-log.md.
Don't touch the chapter text. Reply with: the title, the word count, a one-line summary for a phone notification (under 120 characters, plain), and the list of new details and Claude's calls.`, {label: 'bookkeeping', phase: 'Bookkeeping'})
return {history, ok, version: `${P}v${v}`, book}
