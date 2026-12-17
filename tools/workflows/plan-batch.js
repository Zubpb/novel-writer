export const meta = {
  name: 'plan-batch',
  description: 'Plan a batch of chapters: outlines, provisional numbers if needed, blind-reader judge, plan check, process review, fixes',
  phases: [{ title: 'Design' }, { title: 'Outline' }, { title: 'Review' }, { title: 'Fix' }],
}
// args: { from: 4, to: 10, notes: string, stats: boolean, arc?: '02' (only when the batch starts a new arc) }
// Saved in the repo (author, 2026-12-17). Method: .claude/skills/autopilot/SKILL.md section 1 + METHODS.md.
const R = '/home/user/novel-writer'
const pad = k => String(k).padStart(4, '0')
const nums = []; for (let k = args.from; k <= args.to; k++) nums.push(pad(k))
const OUTS = nums.map(x => `${R}/outlines/${x}.md`).join(', ')
// The arc and the reading list come from the resolver and the context loader, so this works at chapter 1000 too.
const ARC = args.arc ? String(args.arc).padStart(2, '0') : (await agent(`In ${R}, run: python3 tools/chapters.py arc ${pad(args.from)}. Reply as JSON with the printed value as arc.`, {label: 'resolve arc', schema: {type: 'object', properties: {arc: {type: 'string'}}, required: ['arc']}})).arc
const ARCF = `${R}/plot/arcs/arc-${ARC}.md`
const READ = `Read: every file that \`cd ${R} && python3 tools/context.py ${pad(args.from)} --arc ${ARC} --role planner\` lists, in order (CLAUDE.md's budgeted reading list: CLAUDE.md, STATE.md, METHODS.md, the bible core, secrets, power system and system math, the master plan, the arc file ${ARCF} with every "Rejected" list (nothing on it or shaped like it), threads, the book page, the outline's characters and places, the last ~10 chapters in full, older chapters as summaries; it never lists the whole book). Also ${R}/.claude/skills/autopilot/SKILL.md, ${R}/bible/style-guide.md, any other bible file the batch needs, and the newest round of blind-reader and judge files in ${R}/reviews/plot/ (the highest chNNNN or batch number; older rounds only if the newest one points to them).`
let design = ''
if (args.stats) {
  phase('Design')
  design = await agent(`Project ${R}, a webnovel. ${READ}
Task: the system sheet first appears in this batch (chapters ${args.from}-${args.to}). The power-system file says his stats are real numbers on the human scale, the system reads him badly (name blank, race unreadable, no class, no level), he can't interact with it, and every number must come from a script. ${R}/bible/system-math.md is empty. Design the SMALLEST PROVISIONAL version that the next chapters need, and mark it provisional (taste call for the author):
- the stat names a human sheet shows (few: 4-6, plain words, not a game-menu feel, nothing like a rank ladder), what a normal untrained adult human reads, and what a freshly hatched true dragon reads (true dragons start weak, but grow far past humans);
- how stats change when he eats or kills (growth taken from what is eaten or killed, more from stronger prey, diminishing for repeats of weak food), and what the sheet shows for the fields it can't read;
- write ${R}/tools/stats.py: a small script with an event log at ${R}/state/arc-${ARC}.json (events: hatch, eat <thing>, kill <thing> with a prey table) that prints his sheet after any chapter (python3 tools/stats.py sheet --after NNNN), plus a test of the curve;
- write ${R}/bible/system-math.md (marked PROVISIONAL, taste call) with the formulas and the prey table.
Keep it simple; the author designs the real math later. Run the script and paste its output. Reply with a summary under 300 words, including the exact sheet text after hatching.`, {label: 'system designer', phase: 'Design'})
}
phase('Outline')
await agent(`Project ${R}, a webnovel. ${READ}
You are the batch planner for chapters ${args.from}-${args.to}. Notes from Claude (who is acting for the author, who said to run to chapter ${args.to}): ${args.notes}
${design ? `The provisional system design (numbers only via tools/stats.py):\n${design}\n` : ''}
1. Update ${ARCF} beats for the "Alone" and "Her" stretches with the decisions in the notes, marked "(Claude's call on the author's go-ahead, 2026-12-17; author can overrule)". Don't touch the author's decided items.
2. Write one outline per chapter: ${OUTS}. Use the format of ${R}/outlines/0003.md: where it starts (exactly where the previous chapter ends), 4-7 beats, what he wants and what goes wrong, the ending point (a natural pause or a pull to the next chapter, never a fake cliffhanger), threads planted or fed, "Claude's calls", and "Taste calls (provisional)" for anything on the autopilot taste-call list. Chapters are 1,500-2,000 words, so 4-7 beats each, and every chapter must have a reader engine (a question, danger, fun, or a relationship). No two neighbouring chapters may have the same shape. At least one turn in the batch must change direction. Keep his weakness realistic; he never flies in arc 1.
3. Tell which beats are meant to break the blind readers' confident guesses.
Reply with one line per chapter, plus the list of taste calls.`, {label: 'batch planner', phase: 'Outline'})
phase('Review')
const [judge, plan, proc] = await parallel([
  () => agent(`Project ${R}. Follow the judge part of ${R}/.claude/skills/author-voice/blind-readers.md. ${READ} The outlines under test are ${OUTS}. The blind readers' latest predictions are the newest ${R}/reviews/plot/blind-reader-*-chNNNN.md files (highest NNNN). Write ${R}/reviews/plot/judge-batch-${pad(args.from)}-${pad(args.to)}.md and reply with its content. Under 700 words. Don't edit outlines.`, {label: 'judge', phase: 'Review'}),
  () => agent(`Project ${R}. Run ${R}/.claude/skills/author-voice/plan-check.md on the batch outlines ${OUTS} and the updated ${ARCF}. ${READ} Also check: does each chapter start exactly where the previous one ends? Can the 1,500-2,000 words hold the beats? Is the foster mother's first contact true to her file (fully competent, no human tells, only the four allowed details, the pendant at most twice in the arc)? ${args.stats ? `Is the system's first appearance true to power-system.md, and are the numbers in the outlines taken from ${R}/tools/stats.py (run it)?` : ''} Don't edit files. Under 600 words.`, {label: 'plan check', phase: 'Review'}),
  () => agent(`Project ${R}. Review a process change using point 6 of ${R}/.claude/skills/author-voice/plan-check.md. Read ${R}/CLAUDE.md, ${R}/.claude/skills/autopilot/SKILL.md, ${R}/.claude/skills/autopilot/METHODS.md, ${R}/tools/workflows/chapter.js, ${R}/tools/review_gate.py (the new FROM_CHAPTER steps), ${R}/.claude/skills/author-voice/series-check.md, reader-sim.md and blind-readers.md, and ${R}/.claude/skills/write-chapter/SKILL.md. The author asked: use the best workflow and analysis we have, simulate readers, add a system for any test we don't do yet, and save every method so it's never forgotten. Find gaps (a test that's still missing, a method not wired in, a step that a later agent would skip, bugs in chapter.js such as wrong paths or a reader brief that leaks plot files, gate-recording problems). Give exact fixes. Don't edit files. Under 600 words.`, {label: 'process review', phase: 'Review'}),
])
phase('Fix')
const fixed = await agent(`Project ${R}. ${READ} Apply the judge's and the plan check's fixes below to the outlines ${OUTS} and to ${ARCF}. When a fix needs the author's taste, apply the recommended version and list it under "Taste calls (provisional)" in that outline. Never put anything from a rejected list in. Reply with: one line per chapter (final), the taste calls with 2-3 options each and the recommendation first, and the fixes you rejected and why.\n\nJUDGE:\n${judge}\n\nPLAN CHECK:\n${plan}`, {label: 'outline fixer', phase: 'Fix'})
return { design, fixed, proc }
