export const meta = {
  name: 'naming-panel-v2',
  description: 'Rename the bite+grip combo: proposers, blind clarity test, judges',
  phases: [{ title: 'Propose' }, { title: 'Clarity' }, { title: 'Judge' }],
}
const R = '/home/user/novel-writer'
const WHAT = `a combo skill for a weak, cat-sized dragon hatchling. It joins his Bite and Climbing skills: when his claws are dug in and he's braced, his bite holds on harder, so something he has bitten can't shake him off. It first appears in chapter 10, when he bites a hawk's neck and hangs on with teeth and claws while she thrashes. His other skills are named plainly: "Bite", "Climbing". The author rejected "Hold Fast" (bland) and "Lockjaw" ("over-hyped when he's weak as hell", and "I have no idea what lockjaw is").`
phase('Propose')
const props = await parallel([0,1,2].map(i => () => agent(`Follow the proposer step of ${R}/.claude/skills/author-voice/naming-panel.md (read it) for ${WHAT} Names must be plain, instantly clear, modest, in the same style as "Bite" and "Climbing". Reply with exactly 5 names, one per line, name only.`, {label: `proposer ${i + 1}`, phase: 'Propose'})))
const names = [...new Set(props.join('\n').split('\n').map(x => x.replace(/^[\d.\-*\s]+/, '').replace(/[*"]/g, '').trim()).filter(x => x && x.length < 30))]
phase('Clarity')
const guesses = await parallel([0,1,2].map(i => () => agent(`A weak, cat-sized dragon hatchling just got a skill from a game-like system. For each skill name below, write in under 10 words what you think the skill does. Don't explain. One line per name, "Name: guess".\n\n${names.join('\n')}`, {label: `clarity ${i + 1}`, phase: 'Clarity', model: 'sonnet'})))
phase('Judge')
const judges = ['a heavy progression and LitRPG reader', 'a casual phone reader of webnovels', 'a cynic who mocks over-hyped or unclear skill names']
const ranks = await parallel(judges.map((j, i) => () => agent(`You are ${j}. The true meaning: ${WHAT}\nCandidates: ${names.join(', ')}.\nThree people who saw only the names guessed what each does:\n${guesses.join('\n---\n')}\nFirst drop every name that 2 of the 3 guessers got wrong, and any name that sounds stronger than a weak hatchling or uses an obscure or medical word. Then rank the survivors best to worst as they'd read in 【NAME Lv. 1】 and under "Skills:" next to "Bite Lv. 2" and "Climbing Lv. 2". Numbered list, then 2 lines of reasons.`, {label: `judge ${i + 1}`, phase: 'Judge'})))
return { names, guesses, ranks }