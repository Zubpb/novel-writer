export const meta = {
  name: 'naming-panel',
  description: 'Naming panel for the bite+climbing latch combo: 3 proposers, 3 judges',
  phases: [{ title: 'Propose' }, { title: 'Judge' }],
}
const R = '/home/user/novel-writer'
const WHAT = `the combo that joins his Bite and Climbing skills: when he is braced, it makes his hold stronger, so once his teeth are latched on and his claws are dug in, he can't be shaken off (see "hold_fast" in ${R}/tools/game/data/combos.json and ${R}/bible/system-math.md). It first appears in chapter 10 (${R}/outlines/0010.md), where a cat-sized dragon hatchling latches onto a hawk's neck and won't let go. The current placeholder is "Lockjaw".`
phase('Propose')
const props = await parallel([0,1,2].map(i => () => agent(`Follow the proposer step of ${R}/.claude/skills/author-voice/naming-panel.md for ${WHAT} Read the files it names. Reply with exactly 5 names, one per line, each with a 6-word reason.`, {label: `proposer ${i + 1}`, phase: 'Propose'})))
const pool = props.join('\n')
phase('Judge')
const judges = ['a heavy progression and LitRPG reader', 'a casual phone reader of webnovels', 'a cynic who mocks cringe skill names']
const ranks = await parallel(judges.map((j, i) => () => agent(`You are ${j}. A system novel's notice will read 【NAME Lv. 1】 for ${WHAT}\nRank ALL these candidates (and "Lockjaw") from best to worst, deduplicated, one per line, numbered. Then 2 lines on why your top pick wins and the worst loses.\n\n${pool}`, {label: `judge ${i + 1}`, phase: 'Judge'})))
return { pool, ranks }