export const meta = {
  name: 'calibrate-checkers',
  description: "Measure how many of the author's rejected lines each checker catches (blind), and how many shipped lines it wrongly flags",
  phases: [{ title: 'Judge' }],
}
// The author's vetoes are the ground truth (tests/rejected_lines.txt). reviews/calibration-set/passage.md mixes them
// with lines from shipped chapters; key.json says which is which. Checkers never see the key.
const R = '/home/user/novel-writer'
const ROLES = [['hunt-shape','hunter-shape.md'],['hunt-sense','hunter-sense.md'],['slop','slop-pass.md'],['voice-match','voice-match.md'],['fresh-eyes','reviewer-prompt.md']]
phase('Judge')
const res = await parallel(ROLES.map(([r, f]) => () => agent(`You are the "${r}" checker for the webnovel at ${R}. Read your instructions ${R}/.claude/skills/author-voice/${f}, the "Learned from the author" list in ${R}/.claude/skills/author-voice/SKILL.md, ${R}/bible/voice-examples.md and ${R}/bible/reference/shadow-slave-ch2.md. Then read ${R}/reviews/calibration-set/passage.md: numbered lines from a novel about a man reborn as a weak dragon hatchling, judged ONE BY ONE (they are shuffled, not a story). Do NOT open any other file in reviews/ or tests/. For each line, decide: would the author reject it as AI-sounding, fake, or not how a real person thinks or writes? Flag only lines you would make the writer change. Reply as JSON.`, {label: r, phase: 'Judge', schema: {type: 'object', properties: {flagged: {type: 'array', items: {type: 'string'}, description: 'line ids like L12'}}, required: ['flagged']}}).then(x => ({role: r, flagged: (x && x.flagged) || []}))))
return res
