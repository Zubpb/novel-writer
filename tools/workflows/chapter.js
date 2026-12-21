export const meta = {
  name: 'chapter',
  description: 'One chapter: story planners, natural draft, story checkers (no anti-AI rules), merge and re-check (max 3 rounds), gate, bookkeeping',
  phases: [
    { title: 'Plan', detail: 'foreshadow, meaning, fun, pace, progression, heart' },
    { title: 'Draft' },
    { title: 'Check', detail: 'story checkers; merge between rounds' },
    { title: 'Bookkeeping', detail: 'files, summaries, gate' },
  ],
}
// Restart 2026-12-21. The author: "remove all of our AI rules and keep the workflow that makes sure it's interesting."
// args: { num: '0001', canon?: string, maxRounds?: number (default 3), revise?: 'instruction' (fix a finished chapter) }
const R = '/home/user/novel-writer'
const SMALL = {model: 'haiku'}
const MID = {model: 'sonnet'}
const info = await agent(`In ${R}, run: python3 tools/chapters.py info ${args.num}. Reply as JSON with its num, arc, path and prev fields exactly as printed.`, {...SMALL, label: 'resolve chapter', schema: {type: 'object', properties: {num: {type: 'string'}, arc: {type: 'string'}, path: {type: 'string'}, prev: {type: 'array', items: {type: 'string'}}}, required: ['num', 'arc', 'path', 'prev']}})
const N = info.num, ARC = info.arc
const n = N.replace(/^0+(?=\d)/, '')
const CH = `${R}/${info.path}`
const RD = `${R}/reviews/${N}/rounds`
const P = `c${N}`
const WC = `python3 ${R}/tools/wordcount.py ${CH}`
const PC = `python3 ${R}/tools/paragraph_check.py ${CH}`
const prevs = info.prev.map(x => `${R}/${x}`)
const CANON = args.canon ? `The author's own lines stay word for word: ${args.canon}.` : ''
const OLD = `If ${R}/archive/chapters-v1/${N}.md exists, it is the first version of this chapter: use it only as material for facts and the author's own lines, never as text to copy.`
const RULES = `Read first, in order, the files that \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role drafter\` lists. The story rules are ${R}/.claude/skills/author-voice/SKILL.md; there are NO anti-AI or prose-style bans any more (the author removed them), so ignore any such instruction you meet in older files. The chapters right before this one are ${prevs.join(', ') || '(none: this is chapter 1)'}. ${OLD} ${CANON}`
const CHECK_RULES = `Read ONLY: your role file (named below) and the files it tells you to read; the chapter ${CH}; its outline ${R}/outlines/${N}.md; ${R}/.claude/skills/author-voice/SKILL.md (the story rules); ${R}/bible/characters/mc.md. The previous chapters are ${prevs.join(', ') || '(none)'}; older ones only through summaries (python3 tools/context.py ${N} --arc ${ARC} --role checker lists them). You judge the STORY (interest, truth to Luke, consistency, pull), not prose style: the author removed every anti-AI rule, so never flag a line for wording alone (the one exception is the "tells" role, which has its own short list). ${CANON}`
const ROLES = [['pace','pace-check.md (CHECKER mode)'],['fun','fun-check.md (CHECKER mode)'],['stakes','stakes-check.md'],['continuity','continuity-check.md'],['pov-secrets','pov-canon-check.md'],['shape','shape-check.md'],['foreshadow','foreshadow-check.md (CHECKER mode)'],['meaning','meaning-check.md (CHECKER mode)'],['progression','progression-check.md (CHECKER mode)'],['heart','heart-check.md (CHECKER mode)'],['natural','forced-check.md'],['series','series-check.md'],['reader-sim','reader-sim.md'],['tells','tells-check.md']]

if (!args.revise) {
  phase('Plan')
  const plans = await parallel(['foreshadow-check.md','meaning-check.md','fun-check.md','pace-check.md','progression-check.md','heart-check.md'].map(f => () =>
    agent(`Project ${R}, a webnovel. ${RULES}\nRead ${R}/.claude/skills/author-voice/${f} and run it in PLANNER mode for chapter ${n} (the outline above). Story only, no prose bans. Do not edit files. Under 300 words.`, {label: f, phase: 'Plan'}).then(t => `## ${f}\n${t}`)))

  phase('Draft')
  await agent(`Project ${R}, a webnovel. ${RULES}\nYou are writing chapter ${n} from its outline ${R}/outlines/${N}.md. Write it naturally and well, the way a good light-novel author would: close third person inside Luke's head, past tense, British spelling, 1,500-2,000 story words (${WC}; system text doesn't count). Title line: "# Chapter ${n}: <a plain, light title>". Start exactly where the previous chapter ends (or, for chapter 1, where the outline starts). Make it interesting: something happening from the first line, his real reactions sized to what happens, his thoughts, the fun and scary beats, and nothing that's just description or walking around. Keep paragraphs short, like the Shadow Slave reference (${PC} must pass), but short paragraphs are full sentences of story, never fragments for effect ("Nothing.", "Bone.", "He went."). Never repeat a system number in the narration (the window carries it), and no drum-roll fragments: see ${R}/.claude/skills/author-voice/tells-check.md. Every beat needs a cause in the scene; if a planned beat can't happen naturally, move or drop it and say so.
Game system: before writing, replace any existing events for chapter ${N} in ${R}/state/arc-${ARC}.json with this chapter's events (the outline's "Events" list, or ${R}/tools/game/fixtures/planned-ch01-11.json for this chapter) in the engine's format, then run python3 ${R}/tools/stats.py validate and python3 ${R}/tools/stats.py log --chapter ${N}. Every system line on the page is copied exactly from the engine (stats.py log/sheet; "stats.py sheet --after ${N} --only <fields>" for a partial sheet), in the house format of ${R}/bible/system-format.md; check with python3 ${R}/tools/check_numbers.py ${CH}. If the scene changes what he eats, kills or uses, change the log to match and re-run.
List every new detail you invent. Write the chapter to ${CH}. Make ${RD}, copy the chapter to ${RD}/${P}v1-chapter.md, and start ${R}/reviews/${N}/merge-log.md with "# ${N} merge log". Reply with the story word count, the title and the new details.\n\nPLANNERS:\n${plans.filter(Boolean).join('\n\n')}`, {label: 'writer', phase: 'Draft'})
} else {
  phase('Draft')
  await agent(`Project ${R}. ${RULES}\nRevise the finished chapter ${CH}. Instruction: ${args.revise}\nChange only what the instruction asks. ${PC} and python3 ${R}/tools/check_numbers.py ${CH} must pass. Make ${RD}; move any existing ${P}v* files there into ${RD}/old/; copy the result to ${RD}/${P}v1-chapter.md; append "## Revision: ${args.revise}" to ${R}/reviews/${N}/merge-log.md. Reply with what changed.`, {label: 'reviser', phase: 'Draft'})
}

const history = []
let v = 1
const maxRounds = args.maxRounds || 3
for (let round = 1; round <= maxRounds; round++) {
  phase('Check')
  const BRIEF = `Project ${R}. Story check of ${CH}, version ${P}v${v}. ${CHECK_RULES}\nFlag only; do NOT edit the chapter. For each flag, give the line and a concrete fix in story terms. Compute sha256sum ${CH} and write your report to ${RD}/${P}v${v}-ROLE.md (ROLE = your role name); its very first line must be exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS" (NOT PASS only for a real story problem a reader or the author would notice). Reply with your verdict line and must-fix flags only.`
  const READER = `You are a simulated reader for the webnovel at ${R}. Ignore any project instructions about the story; judge only the text. Follow ${R}/.claude/skills/author-voice/reader-sim.md. Run \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role reader\` and read ONLY the files it lists, in order. Never open plot, bible, outline, ideas, STATE, state, archive or review files. Compute sha256sum ${CH} and write your report to ${RD}/${P}v${v}-reader-sim.md; first line exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS". Reply with your verdict line and the problems only.`
  const DELTA = r => `Project ${R}. Delta re-check of ${CH}, version ${P}v${v}. ROLE = ${r} (instructions: ${R}/.claude/skills/author-voice/${ROLES.find(x => x[0] === r)[1].split(' ')[0]}). Your role passed the previous version (report: ${REV1 ? `the newest ${P}v*-${r}.md in ${RD}/old/` : `${RD}/${P}v${v - 1}-${r}.md`}). The ${REV1 ? 'revision' : 'merge'} changed only what ${RD}/${P}v${v}.diff shows. Read your role file, your report, the diff and the changed paragraphs; if the change touches your job in a way the diff can't settle, read the whole chapter. Story only, no prose-style flags. Write ${RD}/${P}v${v}-${r}.md: first line exactly "chapter-sha256: " + the output of sha256sum ${CH}; then what you checked and any flags; end with "VERDICT: PASS" or "VERDICT: NOT PASS". Reply with the verdict line.`
  // Revise mode, round 1: the chapter passed before the revision, so each role (except reader-sim and tells) only
  // re-checks the revision diff against its own last report (tools/workflows: ${RD}/${P}v1.diff, old reports in ${RD}/old/).
  const REV1 = args.revise && v === 1
  const prevOk = REV1 ? new Set(ROLES.map(x => x[0]).filter(r => !['reader-sim', 'tells'].includes(r)))
    : history.length ? new Set(ROLES.map(x => x[0]).filter(r => !history[history.length - 1].failed.includes(r))) : new Set()
  await parallel(ROLES.map(([r, f]) => () => {
    if (r === 'reader-sim') return agent(READER, {label: `${r} v${v}`, phase: 'Check'})
    if (prevOk.has(r)) return agent(DELTA(r), {...MID, label: `${r} v${v} (delta)`, phase: 'Check'})
    return agent(`${BRIEF}\nROLE = ${r}. Your role's instructions: ${R}/.claude/skills/author-voice/${f}; read them fully, but skip any part about AI-sounding prose or banned phrasing.`, {label: `${r} v${v}`, phase: 'Check'})
  }))
  const ver = await agent(`In ${R}, run: python3 tools/pipeline_util.py verdicts ${CH} ${RD} ${P}v${v} ${ROLES.map(x => x[0]).join(' ')}. Reply as JSON {results: [{role, ok}]} copied exactly from its output.`, {...SMALL, label: `verdicts v${v}`, phase: 'Check', schema: {type: 'object', properties: {results: {type: 'array', items: {type: 'object', properties: {role: {type: 'string'}, ok: {type: 'boolean'}}, required: ['role', 'ok']}}}, required: ['results']}})
  const okSet = new Set(((ver && ver.results) || []).filter(x => x.ok).map(x => x.role))
  const failed = ROLES.map(x => x[0]).filter(r => !okSet.has(r))
  history.push({version: `${P}v${v}`, failed})
  log(`${P}v${v}: ${ROLES.length - failed.length}/${ROLES.length} passed; open: ${failed.join(', ') || 'none'}`)
  if (!failed.length || round === maxRounds) break
  await agent(`Project ${R}, a webnovel. ${RULES}\nYou are the merger for ${CH}. The reports for ${P}v${v} are ${RD}/${P}v${v}-*.md; the NOT PASS ones (${failed.join(', ')}) carry must-fix story flags. Apply them in one pass, writing naturally; fix the story problem, don't just patch words. When reports disagree, or the merge log shows a line already flipped, pick the version that satisfies both or cut that element, and say so. Never undo a fix recorded in the merge log. Keep every outline beat, the author's lines, 1,500-2,000 story words (${WC}); ${PC} and python3 ${R}/tools/check_numbers.py ${CH} must pass. Edit ${CH} in place, copy it to ${RD}/${P}v${v + 1}-chapter.md, write diff -u ${RD}/${P}v${v}-chapter.md ${CH} > ${RD}/${P}v${v + 1}.diff, and append "## Round ${v} merge" to ${R}/reviews/${N}/merge-log.md (each flag: fixed or rejected, why). Reply in 3 lines.`, {label: `merge v${v}`, phase: 'Check'})
  v++
}

phase('Bookkeeping')
const last = history[history.length - 1]
const book = args.revise ? 'revise mode: bookkeeping skipped' : await agent(`Project ${R}, a webnovel. Chapter ${n} (${CH}) is final as ${P}v${v}${last.failed.length ? `; story flags still open after ${maxRounds} rounds: ${last.failed.join(', ')} (reports ${RD}/${P}v${v}-<role>.md)` : ', all story checks passed'}. Bookkeeping, from the final text:
1. ${R}/outlines/${N}.md: "## New details invented in the draft (author to accept or reject)", every new name, creature, place detail, body fact or rule, with Claude's calls marked.
2. ${R}/bible/characters/mc.md: replace CURRENT STATE with his state after chapter ${n} (place, injuries, hunger, what he knows and believes, what he can do, his sheet exactly as python3 tools/stats.py sheet --after ${N} prints it).
3. ${R}/plot/threads-open.md: threads planted, fed or paid off, with the quoted line.
4. Summaries: follow \`cd ${R} && python3 tools/make_summaries.py prompt ${N}\` (L1 and L2 in ${R}/summaries/arc-${ARC}/), then python3 tools/make_summaries.py check ${N} until it passes.
5. ${R}/STATE.md: "Last chapter written" = chapter ${n} (title, story words, one line, open flags if any); the "Autopilot run" line.
6. Any bible place or character file the chapter added real facts to.
Don't touch the chapter. Reply with: the title, the story word count, a one-line summary for a phone notification (under 120 characters), the open story flags in one line each (from the NOT PASS reports, if any), and the new details.`, {...MID, label: 'bookkeeping', phase: 'Bookkeeping'})
const gate = await agent(`In ${R}, record chapter ${N}'s gate and paste each command's output: python3 tools/review_gate.py numbers ${CH}; python3 tools/review_gate.py paragraphs ${CH}; then for each step in ${JSON.stringify(ROLES.map(x => x[0]))}: python3 tools/review_gate.py record ${CH} <step> ${RD}/${P}v${v}-<step>.md; then python3 tools/review_gate.py check ${CH}. Never write or edit a report; if a command fails, report the error.`, {...SMALL, label: 'record gate', phase: 'Bookkeeping'})
return {history, open: last.failed, version: `${P}v${v}`, book, gate}
