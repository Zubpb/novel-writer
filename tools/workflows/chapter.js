export const meta = {
  name: 'chapter-pipeline',
  description: 'One chapter end to end: planners, draft, Shadow Slave + pace pass, rewrite, all checkers (lean reading lists), merge and delta re-checks (max 3 rounds), bookkeeping',
  phases: [
    { title: 'Plan', detail: 'foreshadow, meaning, fun, pace, progression, heart planners' },
    { title: 'Draft' },
    { title: 'Shadow Slave + pace', detail: 'per-paragraph comparison and pace report' },
    { title: 'Rewrite' },
    { title: 'Check', detail: '18 checkers per round, merge between rounds' },
    { title: 'Bookkeeping', detail: 'files, summaries, then recording the gate' },
  ],
}
// args: { num: '0004' (or '154a'), revise?: 'instruction' (revise a finished chapter: skip planning/drafting, full checks, no bookkeeping), arc?: '02' (only to start a new arc), title_hint?: string, canon?: string, maxRounds?: number }
// Run with: Workflow({scriptPath: '/home/user/novel-writer/tools/workflows/chapter.js', args: {...}})
// Saved in the repo so the method survives the session (author, 2026-12-17). Reports land in reviews/NNNN/rounds/.
const R = '/home/user/novel-writer'
const N0 = String(args.num)
// Where the chapter lives and what comes before it come from the resolver (tools/chapters.py), so this works in any
// arc, across arc boundaries and for inserts like 0154a. args.arc only forces the arc of a chapter not yet written.
const info = await agent(`In ${R}, run: python3 tools/chapters.py info ${N0}${args.arc ? ` && python3 tools/chapters.py path ${N0} --arc ${args.arc}` : ''}. Reply as JSON: num (the "num" field), arc (${args.arc ? `"${String(args.arc).padStart(2, '0')}"` : 'the "arc" field'}), path (${args.arc ? 'the path the second command printed' : 'the "path" field'}), prev (the "prev" list), all exactly as printed.`, {...{model: 'haiku'}, label: 'resolve chapter', schema: {type: 'object', properties: {num: {type: 'string'}, arc: {type: 'string'}, path: {type: 'string'}, prev: {type: 'array', items: {type: 'string'}}}, required: ['num', 'arc', 'path', 'prev']}})
const N = info.num                               // normalised: '4' -> '0004'
const n = N.replace(/^0+(?=\d)/, '')            // display number: '0154a' -> '154a'
const ARC = info.arc
const CH = `${R}/${info.path}`
const RD = `${R}/reviews/${N}/rounds`
const P = `c${N}`
// Length is story words only (author, 2026-12-17): system windows and 【】 notices don't count. Never wc -w.
const WC = `python3 ${R}/tools/wordcount.py ${CH}`
const prevs = info.prev.map(x => `${R}/${x}`)
const CANON = args.canon ? `Canon lines written by the author stay word for word: ${args.canon}.` : ''
// The reading list is CLAUDE.md's budgeted context (tools/context.py): fixed files, the outline's entities, the last
// ~10 chapters in full, thread and returning-character pulls, then summaries. It never lists the whole book.
const RULES_FOR = role => `Read first, in order, every file that \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role ${role}\` lists (CLAUDE.md's budgeted reading list; read nothing else from chapters/ or summaries/). Notes on that list: ${R}/bible/reference/shadow-slave-ch2.md is the voice benchmark, read IN FULL, never copy its wording or content; ${R}/.claude/skills/author-voice/ss-rulebook.md comes with its line checks and tics; every rejected shape in the "Learned from the author" list in ${R}/.claude/skills/author-voice/SKILL.md stays out; ${R}/bible/characters/mc.md has his CURRENT STATE; the three chapters right before this one are ${prevs.join(', ') || '(none: this is the first chapter)'}. ${CANON}`
const RULES = RULES_FOR('drafter')
// Efficiency (author, 2026-12-17: "a long time on one chapter and a lot of tokens"): a checker reads only what its job
// needs: its role file and the files that file names, plus the chapter, its outline and his CURRENT STATE. Never the
// whole budgeted drafter list. The drafter, rewriter and merger keep the full list.
const CHECK_RULES = `Read ONLY: your role file (named below) and the files it tells you to read; the chapter ${CH}; its outline ${R}/outlines/${N}.md; ${R}/bible/characters/mc.md (CURRENT STATE); and, when your role judges voice or AI shapes, the "Learned from the author" list in ${R}/.claude/skills/author-voice/SKILL.md and ${R}/bible/voice-examples.md. When your role compares with earlier chapters, the three before this one are ${prevs.join(', ') || '(none)'}; read further back only through summaries (python3 tools/context.py ${N} --arc ${ARC} --role checker lists them). Don't read other files "for context". ${CANON}`
// Mechanical steps run on a small model; judgement stays on the default one.
const SMALL = {model: 'haiku'}
const MID = {model: 'sonnet'}
// Role names ARE the gate step names (tools/review_gate.py), so reports record 1:1.
const ROLES = [['slop','slop-pass.md'],['pace','pace-check.md (CHECKER mode)'],['fun','fun-check.md (CHECKER mode)'],['voice-match','voice-match.md'],['hunt-shape','hunter-shape.md (include the no-ai-slop checklist at .claude/skills/no-ai-slop)'],['hunt-sense','hunter-sense.md'],['thought-audit','thought-audit.md'],['reaction-audit','reaction-audit.md'],['stakes','stakes-check.md'],['continuity','continuity-check.md (also flag any use of STATE.md "Proposed by Claude, not yet confirmed" items as fact, and any capitalised name or term missing from bible/glossary.md)'],['pov-secrets','pov-canon-check.md'],['shape','shape-check.md (the chapter-shape check)'],['foreshadow','foreshadow-check.md (CHECKER mode)'],['meaning','meaning-check.md (CHECKER mode)'],['progression','progression-check.md (CHECKER mode)'],['heart','heart-check.md (CHECKER mode)'],['natural','forced-check.md'],['series','series-check.md (start from the output of: python3 tools/series_lint.py <chapter>)'],['fresh-eyes','reviewer-prompt.md (a fresh, professional reader of the whole chapter)'],['sections','SECTIONS'],['reader-sim','reader-sim.md']]
function passed(t) { const s = String(t || '').split('\n')[0]; return s.indexOf('NOT PASS') === -1 && s.indexOf('PASS') !== -1 }

// Revise mode (args.revise = the instruction): skip planning, drafting and the comparison; one reviser applies the
// instruction to the existing chapter, then the full check loop runs as usual.
if (args.revise) {
  phase('Rewrite')
  await agent(`Project ${R}. ${RULES}\nYou are revising the finished chapter ${CH}. Instruction: ${args.revise}\nKeep every beat, line of dialogue, thought, fact and system line; change only what the instruction asks. python3 ${R}/tools/paragraph_check.py ${CH} must pass; run python3 ${R}/tools/lint_chapter.py and python3 ${R}/tools/check_numbers.py ${CH}. Make ${RD} (keep any old rounds), copy the result to ${RD}/${P}v1-chapter.md (rename any existing ${P}v*-* files in ${RD} to old-${P}v*-* first), and append "## Revision: ${args.revise}" to ${R}/reviews/${N}/merge-log.md. Reply with what changed.`, {label: 'reviser', phase: 'Rewrite'})
}
if (!args.revise) {
phase('Plan')
const plans = await parallel(['foreshadow-check.md','meaning-check.md','fun-check.md','pace-check.md','progression-check.md','heart-check.md'].map(f => () =>
  agent(`Project ${R}, a webnovel. ${RULES}\nRead ${R}/.claude/skills/author-voice/${f} and run it in PLANNER mode for chapter ${n} (outline above). Do not edit files. Under 350 words.`, {label: f, phase: 'Plan'}).then(t => `## ${f}\n${t}`)))

phase('Draft')
await agent(`Project ${R}, a webnovel. ${RULES}\nYou are the drafter of chapter ${n}. Follow ${R}/.claude/skills/write-chapter/SKILL.md steps 3-5 (beat plan internally, then draft). Close third person, past tense, British spelling, 1,500-2,000 story words (measure with ${WC}; system text doesn't count), title line "# Chapter ${n}: <title>" (a plain, light title${args.title_hint ? `; suggested: ${args.title_hint}` : ''}). Start where the previous chapter (${prevs[prevs.length - 1] || 'none'}) ends. Write like the benchmark: flowing sentences carrying his state and attitude, his reasoning on the page, his raw thoughts where they are earned (the benchmark has about 13 per chapter; aim for 8-12, never composed thoughts while he's in danger or pain, a raw swear at most). Every paragraph earns its place (story, lore, or a fun or scary beat). Open on something happening. Before drafting, append this chapter's planned events (from the outline's "Events" list, and from a planned-events fixture in ${R}/tools/game/fixtures/ when one covers this chapter) to ${R}/state/arc-${ARC}.json (create it as a JSON list if this is the arc's first chapter; the engine reads every state/arc-NN.json in arc order), in the engine's format (see ${R}/bible/system-math.md and python3 ${R}/tools/game/cli.py --help), then run python3 ${R}/tools/stats.py validate and python3 ${R}/tools/stats.py log --chapter ${N} (only this chapter's events; plain \`log\` prints the whole book). If the scene changes what he eats, kills or uses, change the log to match the scene and re-run. Every system line on the page (notices like 【EXP +150】, skill notices, sheets between two bars of 14 ━) comes from the engine (stats.py log/sheet/preview; "stats.py sheet --after NNNN --only Strength,Toughness" for a partial sheet), never from your head, and uses the exact text it prints, in the house format of ${R}/bible/system-format.md. Show only the lines the outline plans; the story makes them happen, never the numbers. No new canon beyond the outline unless needed; list everything new. Apply the planners' notes below, but nothing may feel forced (author, 2026-12-17): every beat needs a cause in the scene; if a planned beat can't happen naturally, move or drop it and list it. Paragraphs are short like the benchmark (author, 2026-12-17: "too long compared to Shadow Slave"): break at each new beat, reaction or thought, give raw thoughts and short reactions their own lines; python3 ${R}/tools/paragraph_check.py ${CH} must pass. Run python3 ${R}/tools/lint_chapter.py on it and fix real hits. Write the chapter to ${CH}. Reply with the story word count from ${WC}, the thought count and the list of new details.\n\nPLANNERS:\n${plans.filter(Boolean).join('\n\n')}`, {label: 'drafter', phase: 'Draft'})

phase('Shadow Slave + pace')
const lines = await agent(`In ${R}, run: python3 tools/pipeline_util.py paragraphs ${CH}. Reply as JSON {lines: <the printed list>}, copied exactly.`, {...SMALL, label: 'list paragraphs', phase: 'Shadow Slave + pace', schema: {type: 'object', properties: {lines: {type: 'array', items: {type: 'number'}}}, required: ['lines']}})
const L = lines.lines
const groups = []; for (let i = 0; i < L.length; i += 8) groups.push(L.slice(i, i + 8))  // 8 per agent: ~5 agents, not ~14
const pace = agent(`Project ${R}. ${RULES}\nRead ${R}/.claude/skills/author-voice/pace-check.md and run it in CHECKER mode on ${CH} (skip the sha line). Do not edit files.`, {label: 'pace', phase: 'Shadow Slave + pace'})
const CMP_RULES = `Read ONLY: ${R}/bible/reference/shadow-slave-ch2.md (the benchmark, in full; never copy its wording or content), ${R}/.claude/skills/author-voice/ss-rulebook.md, the "Learned from the author" list in ${R}/.claude/skills/author-voice/SKILL.md, ${R}/bible/voice-examples.md, ${R}/bible/characters/mc.md, the outline ${R}/outlines/${N}.md and the chapter ${CH}. ${CANON}`
const cmps = groups.map(g => agent(`Project ${R}. ${CMP_RULES}\nYour paragraphs are lines ${g.join(', ')} of ${CH}. For each: its job; the Shadow Slave passage doing the same or the closest job, quoted exactly (1-3 sentences; use a different passage for each paragraph where one fits); what Sunny's narration and voice do there that ours doesn't (attitude, reasoning, a raw thought aimed at the specific thing, how little it describes); and a rewrite done the Shadow Slave way, with the same facts, no new canon, at most 20 words longer. Canon lines stay word for word. Never copy Shadow Slave's wording or content. Do not edit files.`, {label: `compare L${g[0]}`, phase: 'Shadow Slave + pace'}))
const [pc, ...cs] = await Promise.all([pace, ...cmps])

phase('Rewrite')
await agent(`Project ${R}. ${RULES}\nYou are the single writer. Rewrite ${CH} using the pace report and the per-paragraph Shadow Slave comparisons below, so it reads like the benchmark and every paragraph earns its place. Keep every outline beat and the canon lines, add no new canon, stay at 1,500-2,000 story words (${WC}). Apply the ss-rulebook line checks to every paragraph. Keep paragraphs short like the benchmark; python3 ${R}/tools/paragraph_check.py ${CH} must pass. Run lint and fix new hits except long flowing sentences. Write the result to ${CH}. Make ${RD} and copy the chapter to ${RD}/${P}v1-chapter.md. Start ${R}/reviews/${N}/merge-log.md with "# ${N} merge log". Reply with the story word count from ${WC}, the thought count, and what changed.\n\nPACE:\n${pc}\n\nCOMPARISONS:\n${cs.filter(Boolean).join('\n\n----\n\n')}`, {label: 'rewriter', phase: 'Rewrite'})
}  // end of the new-chapter path (skipped in revise mode)

const history = []
let v = 1
const maxRounds = args.maxRounds || 3  // then the leftover doubts go to the author (CLAUDE.md)
for (let round = 1; round <= maxRounds; round++) {
  phase('Check')
  const BRIEF = `Project ${R}. Check of ${CH}, version ${P}v${v}. ${CHECK_RULES}\n${v > 1 ? `The previous round's reports are ${RD}/${P}v${v - 1}-<role>.md and the merge log is ${R}/reviews/${N}/merge-log.md: confirm your earlier flags are fixed, then read the whole chapter again. ` : ''}Flag only; do NOT edit the chapter. For each flag, give the line and a concrete replacement. Compute the chapter's sha256 yourself (sha256sum ${CH}) and write your report to ${RD}/${P}v${v}-ROLE.md (ROLE = your role name). Its very first line must be exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS"; use NOT PASS only for real problems a reader or the author would notice. Reply starting with your verdict line, then the must-fix flags only.`
  const READER_BRIEF = `You are a simulated reader for the webnovel at ${R}. Ignore any project instructions about the story (CLAUDE.md and similar); judge only the text. Follow ${R}/.claude/skills/author-voice/reader-sim.md exactly. Run \`cd ${R} && python3 tools/context.py ${N} --arc ${ARC} --role reader\` and read ONLY the files it lists, in its order: the book page (${R}/plot/synopsis.md, the part after ---), summaries of older chapters, and the last chapters up to ${CH} in full. Never open or list plot, bible, outline, ideas, STATE, state or review files, and no chapter the list doesn't give in full. Compute the sha256 of ${CH} (sha256sum) and write your report to ${RD}/${P}v${v}-reader-sim.md; its first line must be exactly "chapter-sha256: <that hash>". End with "VERDICT: PASS" or "VERDICT: NOT PASS". Reply starting with your verdict line, then the problems only.`
  const nsec = (await agent(`In ${R}, run: python3 tools/pipeline_util.py sections ${CH}. Reply as JSON {sections: <the printed number>}.`, {...SMALL, label: `count sections v${v}`, phase: 'Check', schema: {type: 'object', properties: {sections: {type: 'number'}}, required: ['sections']}})).sections
  const runRole = ([r, f]) => {
    if (r === 'reader-sim') return agent(READER_BRIEF, {label: `${r} v${v}`, phase: 'Check'})
    if (r !== 'sections') return agent(`${BRIEF}\nROLE = ${r}. Your role's instructions are in ${R}/.claude/skills/author-voice/${f}; read them fully.`, {label: `${r} v${v}`, phase: 'Check'})
    return parallel(Array.from({length: nsec}, (_, k) => () => agent(`${BRIEF}\nROLE = sections, section ${k + 1} of ${nsec}. Run python3 ${R}/tools/split_sections.py ${CH} ${k + 1} to get your section. Follow ${R}/.claude/skills/author-voice/reviewer-prompt.md for that section only: a verdict on every sentence, PASS/NOT PASS for the section. Do NOT write a file; reply with your full report, starting with "Section ${k + 1}: PASS" or "Section ${k + 1}: NOT PASS".`, {label: `section ${k + 1} v${v}`, phase: 'Check'})))
      .then(parts => agent(`Write ${RD}/${P}v${v}-sections.md: first line exactly "chapter-sha256: " + the output of sha256sum ${CH} (hash only), then the section reports below in order, then "VERDICT: PASS" only if every section passed (a missing section counts as NOT PASS), else "VERDICT: NOT PASS". Reply with the verdict line.\n\n${parts.map((t, k) => t || `Section ${k + 1}: MISSING`).join('\n\n---\n\n')}`, {...SMALL, label: `sections merge v${v}`, phase: 'Check'}))
  }
  // Delta re-check: a role that passed last round re-checks only what the merge changed (the diff), on a mid model,
  // and escalates to a full check itself if the change touches its job. Failed roles get the full check.
  const runDelta = ([r, f]) => agent(`Project ${R}. Delta re-check of ${CH}, version ${P}v${v}. ROLE = ${r} (instructions: ${R}/.claude/skills/author-voice/${f === 'SECTIONS' ? 'reviewer-prompt.md' : f}). Your role PASSED on the previous version; your report is ${RD}/${P}v${v - 1}-${r}.md. The merge changed only what ${RD}/${P}v${v}.diff shows (run: diff -u ${RD}/${P}v${v - 1}-chapter.md ${CH} if that file is missing). Read your role file, your previous report and the diff, and the changed paragraphs in the chapter. If the change could affect your job in a way the diff alone can't settle, read the whole chapter and do your full check. Flag only; don't edit. Write your report to ${RD}/${P}v${v}-${r}.md: first line exactly "chapter-sha256: " + the output of sha256sum ${CH}; then what you checked (delta or full) and any flags; end with "VERDICT: PASS" or "VERDICT: NOT PASS". Reply with the verdict line.`, {...MID, label: `${r} v${v} (delta)`, phase: 'Check'})
  const prevOk = history.length ? new Set(ROLES.map(x => x[0]).filter(r => !history[history.length - 1].failed.includes(r))) : new Set()
  await parallel(ROLES.map(rf => () => (prevOk.has(rf[0]) && !['reader-sim', 'fresh-eyes', 'hunt-shape', 'hunt-sense'].includes(rf[0])) ? runDelta(rf) : runRole(rf)))
  // Verdicts come from the report files, not the replies; a missing or crashed report is NOT PASS.
  const ver = await agent(`In ${R}, run: python3 tools/pipeline_util.py verdicts ${CH} ${RD} ${P}v${v} ${ROLES.map(x => x[0]).join(' ')}. It prints a JSON object {role: true/false}. Reply as JSON {results: [{role, ok}]} copied exactly from that output; never judge a report yourself.`, {...SMALL, label: `verdicts v${v}`, phase: 'Check', schema: {type: 'object', properties: {results: {type: 'array', items: {type: 'object', properties: {role: {type: 'string'}, ok: {type: 'boolean'}}, required: ['role', 'ok']}}}, required: ['results']}})
  const okSet = new Set(((ver && ver.results) || []).filter(x => x.ok).map(x => x.role))
  const failed = ROLES.map(x => x[0]).filter(r => !okSet.has(r))
  history.push({version: `${P}v${v}`, failed})
  log(`${P}v${v}: ${ROLES.length - failed.length}/${ROLES.length} passed; failed: ${failed.join(', ') || 'none'}`)
  if (!failed.length) break
  if (round === maxRounds) break
  phase('Check')
  await agent(`Project ${R}, a webnovel. ${RULES}\nYou are the merger for ${CH}. The checker reports for version ${P}v${v} are ${RD}/${P}v${v}-*.md. Read every one: the NOT PASS ones carry must-fix flags (failed this round: ${failed.join(', ')}), and repeated should-fix items count too. Apply every must-fix in one pass. Replace a line with what he would really do or think; never make a bare cut that leaves the paragraph flat. When reports disagree on a line, or the merge log shows a line has already flipped, pick the version that satisfies both or cut that element, and say so. Never undo a fix recorded in the merge log. Keep 1,500-2,000 story words (${WC}), every outline beat, the canon lines, the voice and the fun beats. python3 ${R}/tools/paragraph_check.py ${CH} must still pass. Run python3 ${R}/tools/lint_chapter.py and fix new hits except long flowing sentences. Edit ${CH} in place, copy it to ${RD}/${P}v${v + 1}-chapter.md, write the diff (diff -u ${RD}/${P}v${v}-chapter.md ${CH} > ${RD}/${P}v${v + 1}.diff), and append "## Round ${v} merge (${P}v${v} to ${P}v${v + 1})" to ${R}/reviews/${N}/merge-log.md, listing each flag as fixed or rejected, with the reason. Reply with a 3-line summary.`, {label: `merge v${v}`, phase: 'Check'})
  v++
}

phase('Bookkeeping')
const ok = history[history.length - 1].failed.length === 0
const book = args.revise ? `revise mode: bookkeeping skipped (text revision only)` : await agent(`Project ${R}, a webnovel. Chapter ${n} (${CH}) has ${ok ? 'passed all checks' : 'NOT passed all checks: ' + JSON.stringify(history[history.length - 1])}. Do the bookkeeping from ${R}/.claude/skills/write-chapter/SKILL.md (bookkeeping steps), reading the final chapter text:
1. ${R}/outlines/${N}.md: add or complete "## New details invented in the draft (author to accept or reject)" with every new name, creature, place detail, body fact or rule in the final text. Mark Claude's calls.
2. ${R}/bible/characters/mc.md: replace the CURRENT STATE section with his state after chapter ${n} (where he is, injuries, hunger, what he knows and believes, what he can and can't do, any system numbers exactly as the chapter shows them).
3. ${R}/plot/threads-open.md: record any thread planted, fed or paid off, with the chapter and the quoted line.
4. Summaries (the context loader reads older chapters only through these, so they are required): follow the brief printed by \`cd ${R} && python3 tools/make_summaries.py prompt ${N}\` (L1 ${R}/summaries/arc-${ARC}/${N}.md, about 400 words with key lines quoted; L2 ${R}/summaries/arc-${ARC}/${N}.short.md, a fact block plus 2-3 sentences), then run python3 tools/make_summaries.py check ${N} until it passes. If ${R}/plot/arcs/arc-${ARC}.md says this chapter ends the arc, also write the arc summary from \`python3 tools/make_summaries.py prompt-arc ${ARC}\`.
5. ${R}/STATE.md: update "Last chapter written" to chapter ${n} (title, story word count from ${WC}, a one-line summary, the check result) and the "Autopilot run" section (last finished: ch ${n} pipeline).
6. Any bible place or character file that the chapter added real facts to.
7. Append "## Round ${v} (${P}v${v}): ${ok ? 'all passed' : 'not all passed'}" to ${R}/reviews/${N}/merge-log.md.
Don't touch the chapter text. Reply with: the title, the story word count from ${WC}, a one-line summary for a phone notification (under 120 characters, plain), and the list of new details and Claude's calls.`, {...MID, label: 'bookkeeping', phase: 'Bookkeeping'})
let gate = 'not recorded (checks did not all pass)'
if (ok) gate = await agent(`In ${R}, record chapter ${N}'s gate. Run, in order, and paste every command's output: python3 tools/review_gate.py lint ${CH}; python3 tools/review_gate.py numbers ${CH}; python3 tools/review_gate.py paragraphs ${CH}; then for each step in ${JSON.stringify(ROLES.map(x => x[0]))}: python3 tools/review_gate.py record ${CH} <step> ${RD}/${P}v${v}-<step>.md; then python3 tools/review_gate.py check ${CH}. Never edit or write a report yourself; if a command fails, stop and report the error.`, {...SMALL, label: 'record gate', phase: 'Bookkeeping'})
return {history, ok, version: `${P}v${v}`, book, gate}
