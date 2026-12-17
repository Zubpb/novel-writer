export const meta = {
  name: 'build-game-system',
  description: 'Design and build the full game engine (EXP, levels, stats, skills, combos, multipliers, inventory, combat sim) in code, verify it adversarially, then replan ch4-10 around satisfying growth',
  phases: [{ title: 'Design' }, { title: 'Critique' }, { title: 'Build' }, { title: 'Verify' }, { title: 'Replan' }, { title: 'Review' }, { title: 'Fix' }],
}
// Author, 2026-12-17: "full-on game system with exp and inventories saved using code... very factually correct when skills are combined... multipliers"
// and "make sure he gets stronger and it's satisfying... like he evolves". Saved in the repo.
const R = '/home/user/novel-writer'
const OUTS = ['0004','0005','0006','0007','0008','0009','0010'].map(x => `${R}/outlines/${x}.md`).join(', ')
const READ = `Read: ${R}/CLAUDE.md, ${R}/STATE.md, ${R}/bible/core.md, ${R}/bible/secrets.md, ${R}/bible/power-system.md (the author's two new sections, "Growth is the main pleasure" and "A full game system, computed by code", are binding), ${R}/bible/system-math.md, ${R}/tools/stats.py, ${R}/tools/test_stats.py, ${R}/tools/check_numbers.py, ${R}/state/arc-01.json, ${R}/plot/master-plan.md, ${R}/plot/arcs/arc-01.md (the rejected lists: nothing from them), ${R}/bible/characters/mc.md, ${R}/bible/characters/foster-mother.md, ${R}/.claude/skills/author-voice/progression-check.md, every file in ${R}/reviews/plot/, the outlines ${OUTS}, and chapters 1-3 in ${R}/chapters/arc-01/.`

phase('Design')
const design = await agent(`Project ${R}, a webnovel. ${READ}
You are the game designer. Write the full PROVISIONAL design (a taste call for the author) to ${R}/bible/system-math.md, replacing what's there. It must be a complete, consistent game that a reader could check and find no contradiction in. Cover:
1. Stats (keep the 5 current ones, or justify a change), the human anchor (an untrained adult reads 10), and how levels, class and skills raise a human's stats.
2. EXP: where it comes from (growth taken from what you kill or eat, with relative strength, a repeat penalty for weak prey, and the hidden truths in power-system.md: humans give more than beasts of the same power, dragons the most), the human level curve, and what HIS sheet shows: a satisfying EXP number that goes up, with level blank.
3. Evolution stages for him at EXP thresholds that only the engine knows: what changes in his body at each arc-1 stage, its stat jumps, and the new abilities. The first stage lands in chapters 4-10. Later stages are only sketched.
4. Skills: how the system notices a real action and names it, ranks (how use and EXP raise them), what each rank does in numbers, skill tags, and skill COMBINATIONS: exact rules for when two skills combine, how multipliers stack (additive within a category, multiplicative across categories; caps; the order of operations), with worked examples. Humans gain skills from their class; he gains them only by doing things.
5. Combat resolution: a deterministic formula (expected damage, hit chance from Speed and Senses against the defender, armour from Toughness, stamina from Endurance) plus a seeded Monte-Carlo sim that gives a win chance, so planners can check "is this fight believable?".
6. Items and inventory: human system inventory (capacity by level), his blank or locked inventory, and his physical hoard (what he carries or stashes, with weight limits from Strength).
7. A data layout: creatures, skills, combos, items and stages as JSON data files; the event log format (eat, kill, use_skill, gain_item, lose_item, stage changes, all with chapter numbers); determinism rules (fixed seeds, rounding only at display).
8. The arc-1 trajectory in a table: his EXP and stats by chapter band against the human anchor, and the arc-end sting (hunters' sheets).
Keep the hard rules: he can't interact with the system, true dragons start weak but end far above humans, and the system reads him badly. No shopping, no picks. Reply with a 400-word summary.`, {label: 'game designer', phase: 'Design'})

phase('Critique')
const [crit, fan] = await parallel([
  () => agent(`You are a veteran game-systems designer (balance, exploits, edge cases). Read ${R}/bible/system-math.md and ${R}/bible/power-system.md. Find contradictions, ambiguous rules (what happens when X and Y both apply?), stacking exploits, degenerate strategies (grinding loops, infinite combos), the order of operations left undefined, rounding traps, and anything the code couldn't compute without guessing. Also: does it break any hard rule in power-system.md? Give exact rule fixes. Don't edit files. Under 600 words.`, {label: 'systems critic', phase: 'Critique'}),
  () => agent(`You are a heavy reader of progression-fantasy, LitRPG and reincarnated-as-a-monster webnovels (you've read hundreds; you love a satisfying climb and hate fake ones). Read ${R}/bible/system-math.md, ${R}/bible/power-system.md, and chapters 1-3 in ${R}/chapters/arc-01/. Would this system hook you? What feels cheap, too slow, too fast, menu-like or gimmicky? What would make readers screenshot a sheet and post "peak"? How should EXP pop-ups and skill notices look on the page (plain text lines), and how often? Concrete fixes. Don't edit files. Under 500 words.`, {label: 'litrpg reader', phase: 'Critique'}),
])
await agent(`Project ${R}. ${READ}\nRevise ${R}/bible/system-math.md with these critiques (take every fix that doesn't break power-system.md; note what you rejected and why at the end of the file, under "Review notes"). Reply with a 200-word summary.\n\nSYSTEMS CRITIC:\n${crit}\n\nLITRPG READER:\n${fan}`, {label: 'design revision', phase: 'Critique'})

phase('Build')
const build = await agent(`Project ${R}. Read ${R}/bible/system-math.md (the spec, binding), ${R}/bible/power-system.md, ${R}/tools/stats.py, ${R}/tools/check_numbers.py, ${R}/tools/review_gate.py and ${R}/state/arc-01.json.
Build the engine in ${R}/tools/game/ (Python 3 standard library only):
- data/*.json for creatures, skills, combos, items and stages;
- engine.py, a pure deterministic core: replay the event log; sheets; EXP; stages; skills and ranks; combo and multiplier resolution in the spec's exact order; inventory and hoard; combat expected values plus a seeded Monte-Carlo sim;
- a cli.py with: sheet --after NNNN [--at EVENT_INDEX]; log; preview <event>; fight <a> <b> [--after NNNN] [--n 10000] (win chance, typical rounds, typical damage); human <level> <class>; validate (checks data and log consistency);
- tests in ${R}/tools/game/test_engine.py: every worked example in the spec as an assertion, plus the curve promises.
Move the event log to the new format in ${R}/state/arc-01.json, keeping the existing events (0001 hatch, 0003 eat hawk egg). Rewrite ${R}/tools/stats.py as a thin wrapper around the CLI, so old commands still work. Update ${R}/tools/check_numbers.py so it checks EVERY system line a chapter can show (sheet fields, EXP lines, skill notices with ranks, stage notices, inventory lines) against the engine, at any point in the chapter's events. Update ${R}/tools/test_stats.py. Run every test, and validate. Reply with the CLI usage, the test results, and the sheet after 0003.`, {label: 'engine builder', phase: 'Build'})

phase('Verify')
const ver = await agent(`You are an adversarial tester. Without trusting the builder, read the spec ${R}/bible/system-math.md, then the code in ${R}/tools/game/. Write ${R}/tools/game/test_adversarial.py: hand-computed checks of the spec's rules, independent of the engine's code (combo stacking order, caps, rounding at display only, repeat penalties, relative-strength clamps, stage thresholds crossed by one big meal, multiple stages crossed at once, skill rank-ups, inventory weight limits, determinism of the sim with a fixed seed, an invalid log rejected). Run them. For each failure, decide whether the spec or the code is wrong, fix it (spec changes go into system-math.md "Review notes"), and re-run until everything passes. Also run ${R}/tools/check_numbers.py on chapters 1-3. Reply with what you found and fixed.`, {label: 'adversarial tester', phase: 'Verify'})

phase('Replan')
await agent(`Project ${R}, a webnovel. ${READ}
The game engine is built (${R}/tools/game/, the CLI is described in ${R}/tools/stats.py and ${R}/bible/system-math.md). Builder notes:\n${build}\nTester notes:\n${ver}\n
Rework the outlines ${OUTS} and the arc-1 beats in ${R}/plot/arcs/arc-01.md so growth is a satisfying core of every chapter (the author's words are in power-system.md). Use ${R}/.claude/skills/author-voice/progression-check.md in PLANNER mode for each chapter:
- every chapter: he grows or clearly gets closer, earned by risk, effort or a clever choice, felt in his body, and shown in system lines when it lands (EXP, a skill noticed or ranked up, a stage), with numbers ONLY from the engine (use preview; list each chapter's planned events in order under "Events for state/arc-01.json", but DON'T write them into the log; the drafter does that);
- new strength gets USED against an earlier failure (the egg his teeth skidded off, the hawk's feathers, the climb);
- the first evolution stage lands in this batch, at a dramatic point;
- 0010: he beats the hawk HIMSELF, barely, with his new strength, a skill combo and a clever move, then kills and eats her (a big jump). Check it with the engine's fight sim and give the win chance in the outline (aim for a real underdog fight that his plan makes possible). The foster mother doesn't do it for him. Her smothering him in 0009 stays, and gives him the reason to sneak out and prove himself.
- the inventory and hoard: where it fits naturally (the pendant is HER hoard, not his; his blank or locked inventory line can be a funny beat).
- keep what works (the footprint, trapped in the cave, the rib lump as junk, the marmot bait, her nest, the pendant rules), each chapter starting where the previous ends, 4-7 beats each, no neighbouring chapters with the same shape, nothing from a rejected list, and no flying in arc 1.
Update "Claude's calls" and "Taste calls (provisional)" in each outline. Reply with one line per chapter (with its growth beat and system lines).`, {label: 'replanner', phase: 'Replan'})

phase('Review')
const [plan, reader] = await parallel([
  () => agent(`Project ${R}. Run ${R}/.claude/skills/author-voice/plan-check.md on the reworked outlines ${OUTS} and ${R}/plot/arcs/arc-01.md, with the engine (run the preview and fight commands for every outline's events; every number in the outlines must match). ${READ} Extra checks: is the growth satisfying to a progression reader without becoming a menu or a power-up in every scene? Is the hawk win earned and believable (sim odds)? Does the first stage land well? Do system lines on the page stay rare enough to keep their punch? Don't edit files. Under 600 words, problems ranked, each with a fix.`, {label: 'plan check', phase: 'Review'}),
  () => agent(`You are a heavy LitRPG and progression-fantasy reader. Read chapters 1-3 (${R}/chapters/arc-01/0001.md to 0003.md), then the outlines ${OUTS} and ${R}/bible/system-math.md as a pitch for chapters 4-10. Would the growth hook you, chapter by chapter? Where is it cheap, slow, too fast, or menu-like? Which moment would be "peak"? Concrete fixes. Under 500 words.`, {label: 'progression reader', phase: 'Review'}),
])
phase('Fix')
const fixed = await agent(`Project ${R}. ${READ} Apply the fixes from the plan check and the progression reader below to the outlines ${OUTS} and ${R}/plot/arcs/arc-01.md. If balance needs it, also apply them to the engine data, spec and tests: run every test after any change, and keep the outlines' numbers in step with the engine. Taste calls: use the recommended version and list it. Reply with: one line per chapter (final, with its growth beat and the key system lines), the evolution stages, the taste calls (2-3 options each, the recommendation first), and the fixes you rejected and why.\n\nPLAN CHECK:\n${plan}\n\nPROGRESSION READER:\n${reader}`, {label: 'fixer', phase: 'Fix'})
return { design, build, ver, fixed }
