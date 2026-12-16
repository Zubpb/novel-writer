# Existing Claude skills, plugins and agents for fiction / webnovel writing and anti-AI prose (GitHub, 2024-2026)

Method note: GitHub repo search (`gh api search/repositories`) worked; the per-repo API was blocked for this session, so file contents were read from raw.githubusercontent.com (README.md and the SKILL.md / reference files whose paths the READMEs name). Stars and dates are from the search API on 2026-12-16. Nothing was installed or run. Quotes are copied from the files read.

## Which repos publish Claude skills/plugins for fiction, and which are best? (ranked)

### Takeaway
The single most relevant find is **unkarelian/fiction-prose-style** (6 stars, but the most rigorous): a fiction-only standard built from one reader's blind tests and hand edits, with a scanner, a fresh-eyes reviewer subagent, a blind "gold chapter" judge, and calibration against pre-2022 human writing. It explicitly rejects the "banned word list" approach and keeps stock body language and stated feelings. Next tier: **Nanako0129/sepia** (structure-level de-AI for fiction, based on the StoryScope paper), **haowjy/creative-writing-skills** (multi-agent fiction plugin with style files from the author's own prose and a reader-sim), and **zenstory-ai/oh-story-claudecode** (the big Chinese webnovel package). The famous humanizers (blader/humanizer, stop-slop) are generic, non-fiction tools.

### Cited Findings

**1. unkarelian/fiction-prose-style** — 6 stars, pushed 2026-10-30. Fiction-specific; targets voice and reactions directly.
- Built "from one reader's reactions, not from general advice: a ten-round blind side-by-side test of excerpts, a line-by-line markup of roleplay replies, the reader's own hand edits of model chapters, and measurements of model drafts against real, pre-2022 human fanfiction and against chapters the reader named as a book's gold standard." — [README](https://github.com/unkarelian/fiction-prose-style)
- Explicitly anti-list: "Generic 'anti-slop' guides tell you to strip stock body language, stated feelings and reflective endings; this one keeps those and goes after the *shapes* instead: 'It wasn't X. It was Y.', the soft doubled echo, 'he said it in a tone', the witty tail clause, narrated absence, every scene ending in calm, and the storybook narrator who watches the character instead of thinking with them." — [README](https://github.com/unkarelian/fiction-prose-style)
- Core rules (SKILL.md): "A sincere narrator in the character's voice (free indirect style)... It never stands above them to wink at the reader"; "Legible feeling. Feelings are stated plainly in the character's own terms and shown in the body. The best moments are when words and body pull in opposite directions. The narrator never interprets the scene for the reader."; "Refuse the invited capper"; "Once a line has made its point, leave it there. No cleverer second layer that sells the character"; "Leave it loose (v1.5). The author's own hand edit loosened a model's clean prose almost everywhere... Economy itself reads as AI." — [SKILL.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/SKILL.md)
- Biggest finding on reactions/inner voice: "The narrator thinks, not watches. This is the biggest difference. Human narration in close third is the character's mind running: it asks itself..." Measured per 1,000 words, human fanfic vs model draft: questions in narration 0.7–2.7 vs 0.02; ellipses 2.1–4.8 vs 0.05; "!" 2.0–9.1 vs 0.8; "very" 0.6–1.3 vs 4.5; "the way…" comparisons 0.3–0.6 vs 3.2; sentences starting "And" 1.2–2.5 vs 4.1. "a 92,000-word novel passed every earlier check and was still plainly unlike the fanfiction it was meant to sit beside." — [PROSE_PREFERENCES.md §13](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/references/PROSE_PREFERENCES.md)
- "Do not overcorrect" section: keep "Stock physical and emotional wording", "Stated feelings, from inside the character", "Short exasperated thought in the character's voice ('Of course he did.')"; "Stripped, flat prose ('The girl was young. She asked to play.') is actively disliked."; "Counts find problems; they don't set targets... Cutting a habit to a quota swaps it for a new one."; "Fixes breed new tics... Review your own fixes as hard as the original."; "What I've approved outranks a general rule." — [PROSE_PREFERENCES.md §10](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/references/PROSE_PREFERENCES.md)
- Workflow: load a "book sheet" of the author's approvals; "Tune the ear. Read in full the gold chapter nearest in time"; "Never lift lines from it"; plan each scene (POV, what each person wants, "the moment where words and body pull in opposite directions"); scanner vs a baseline built from liked chapters; blind gold judge (a different model family, 5 shuffled rounds); then a reviewer subagent. — [SKILL.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/SKILL.md)
- Reviewer subagent gets only REVIEWER.md, the standard and the draft, not the writer's reasoning: "Your only job is to find lines that match a shape the reference names. You are not an editor. Don't suggest improvements, don't rewrite"; it is told zero flags is normal because "Reviewers overcorrect". Flags include "Narration that only watches" and "a character's want narrated as swallowed when they would plausibly ask." — [REVIEWER.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/references/REVIEWER.md)
- Honest about limits: the judge's scores for the same gold excerpt were "9, 8, 5.5, 7 and 4.5" across five runs; "Treat 'at gold level' from the judge as a floor... The author's reading is the only proof." Evidence of results is one reader's quote ("the best literature written by AI I've ever read"). — [SKILL.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/SKILL.md)

**2. Nanako0129/sepia** — 4,101 stars, pushed 2026-12-07. Fiction plus professional prose; works at story-structure level.
- "StoryScope (Russell et al., 2026: 61,608 stories, human + 5 frontier LLMs) showed that a classifier using narrative-structure features alone detects AI fiction at 93..." Three passes: "1 Narrative architecture (fiction)... stop explaining the theme, loosen the causal chain, back-load revelations, mix emotion modes"; "2 Discourse flow"; "3 Surface style". — [README](https://github.com/Nanako0129/sepia)
- "Governing principle: Calibrate to the human distribution, don't invert the AI one... a story with every rule applied is a new fingerprint. The skill selects 3–5 moves per story and leaves slack." — [README](https://github.com/Nanako0129/sepia)
- Narrative pass data: narrator explicitly states theme 52% human vs 77% AI; "Dialogue used for philosophical debate" 34% vs 59%; "Resolution via internal understanding/acceptance" 27% vs 47%. Rule: "characters argue about the rent, not about the nature of..."; "Echo test: ... if this premise were regenerated twenty times, would this same turn appear again?" Emotion target: "behavior-led mix; embodied only at peaks". — [narrative-pass.md](https://raw.githubusercontent.com/Nanako0129/sepia/main/skills/sepia/references/narrative-pass.md)
- Supports an author persona profile with "pieces in their own voice as exemplars... the exemplars carry more than the description does." — [README](https://github.com/Nanako0129/sepia)

**3. haowjy/creative-writing-skills** — 656 stars, created 2025-10-25, pushed 2026-12-16. Full multi-agent fiction plugin (novels, serial fiction).
- Agents: muse (orchestrator), writer, critic ("Diagnoses a draft in one lane"), reader-sim ("Experiential reader response to a draft, moment by moment"), character-sim ("In-character conversation for voice discovery"), continuity-checker, style-creator ("Analyzes prose samples to produce style reference files for the project's voice"), kb-lead. — [README](https://github.com/haowjy/creative-writing-skills)
- writing-principles skill: "In conversation, explaining, resolving, clarifying and completing is what helps... In fiction the same moves do work the reader wanted to do themselves"; "Consistent POV means writing from inside the character's knowledge state... The full story is in your context window; the character only has what they've lived through. Separate those." Also: "Readers increasingly associate em dashes with AI-generated prose." — [writing-principles/SKILL.md](https://raw.githubusercontent.com/haowjy/creative-writing-skills/main/plugin/claude/skills/writing-principles/SKILL.md)

**4. zenstory-ai/oh-story-claudecode** — 9,469 stars, pushed 2026-12-15. Chinese webnovel (Qidian, Fanqie, Jinjiang etc.), 14 skills.
- Pipeline: scan rankings → dissect hit novels → outline → write → de-AI (`/story-deslop`) → cover. Files as memory; tracks "作者真相 / 读者已知" (author truth vs what the reader knows) as separate timelines "防止角色未卜先知或提前漏出伏笔" (so characters don't know things early). 62 genre packs. — [README](https://github.com/zenstory-ai/oh-story-claudecode)
- De-AI is a local regex scanner then contextual rewrite; demo hits like "not-is-comparison (不是巧合，而是…)", "negation-parade", "trailer-ending (没人知道)", "cliche-density-tic (仿佛 一丝 深吸一口气 缓缓 微微)". Evidence is a constructed bad sample vs real chapter 21 (0 hits). — [README](https://github.com/zenstory-ai/oh-story-claudecode)

**5. tance-mang/chinese-webnovel-skills** — 195 stars, pushed 2026-11-08. 23-skill Chinese webnovel plugin.
- Has separate surface `/webnovel:deslop` and deep `/webnovel:human` ("人味/失控感"). The human skill: "'AI 味'的本质是缺少人类失控感——AI 写得像说明书（都解释、都合理、都闭环、都中立）". Diagnoses "情绪太平均" (emotions too even), "冲突太干净" (misunderstanding→explanation→resolved), "人物太正常". Fixes: irrational behaviour, incomplete emotional expression, leaving minor logic unclosed; "点睛不发疯：关键处放 1–2 个失控点". — [skills/human/SKILL.md](https://raw.githubusercontent.com/tance-mang/chinese-webnovel-skills/main/skills/human/SKILL.md)

**6. rohittiru/prose-craft-2** — 2 stars, 2026-06-29. Fiction, built on StoryScope.
- "Posture Board": before writing, force a position on nine axes where Claude has defaults, e.g. "Emotion | embodied only | sometimes just name it", "Dialogue | philosophical debate | gossip, logistics, comedy, evasion", "Escalation | flat, quiet fade | genuine rise". "At least three axes get pushed off center." — [README](https://github.com/rohittiru/prose-craft-2)

**7. xianzl/novel-style-skills** — 12 stars, 2026-05. Style distillation.
- "Do not tell an agent to 'write like author X' in one vague prompt. Instead: Distill a style profile from local samples. Store the profile as structured JSON... Evaluate the draft and revise the parts that drift." Fusion by layer (voice, syntax, dialogue, emotion handling). Story-engine gate: "desire, resistance, choice, cost, irreversible change". — [README](https://github.com/xianzl/novel-style-skills)

**8. Calliope-Editor/writing-skills** — 21 stars. 13 critique-only skills ("never write a word of it"): developmental/line/continuity editors, "beta-reader-panel — A panel of distinct reader personas reacting chapter by chapter", psychic-distance drill. — [README](https://github.com/Calliope-Editor/writing-skills)

**9. ThomasHoussin/Claude-Book** — 139 stars, pushed 2026-01-22. Multi-agent novel framework: planner, writer, "perplexity-improver to reduce cliches and AI patterns", style-linter, character-reviewer, continuity-reviewer, "Loop if issues found (max 3 iterations)". — [README](https://github.com/ThomasHoussin/Claude-Book)

**10. danjdewhurst/story-skills** — 534 stars. Planning/drafting plus a continuity CLI that checks YAML facts (e.g. a dead character appearing; "a payoff that comes before its setup"). Not a prose-voice tool. — [README](https://github.com/danjdewhurst/story-skills)

**Generic anti-AI tools (not fiction voice):**
- **blader/humanizer** — 81,251 stars, created 2026-01-18. "26 writing patterns drawn from Wikipedia's Signs of AI writing"; sections include "Not X but Y", "One-line closers and dramatic fragments", "Sayings that sound deep". Examples are wedding texts and release notes. — [README](https://github.com/blader/humanizer), [SKILL.md](https://raw.githubusercontent.com/blader/humanizer/main/SKILL.md)
- **hardikpandya/stop-slop** — 19,670 stars: SKILL.md + phrases.md + structures.md lists. — [README](https://github.com/hardikpandya/stop-slop)
- **theclaymethod/unslop** — 1,360 stars. Has `/unslop teach` ("builds a reusable voice from your own writing samples") and `mimic`. Publishes its own eval honestly: "The latest independent public result is a **no-ship**: UNSLOP materially improved recall and repair over plain Luna, but it did not yet meet the precision, damage, or whole-document safety bar." — [README](https://github.com/theclaymethod/unslop)
- **etodanik/deslop** — 57 stars. "Most de-slop skills hand the model a list... Without a check, the rewrite often swaps one tell for another: in this repo's tests, a Claude reviser left every Claude tell in place (6.2 per answer before and after) until a check listed them"; "A second tells-only pass made answers worse in a blind test (5–0)." — [README](https://github.com/etodanik/deslop)
- **gabelul/slopbuster** — 48 stars; 152 patterns, "Two passes — because removing AI patterns without adding voice produces sterile text"; admits sentence-length variance "did not discriminate". Demo is marketing copy. — [README](https://github.com/gabelul/slopbuster)
- **Ptlimited/writing-craft** — nine rules from a blind test of 50 samples; Sonnet 5 scored 10.2 → 12.3/15 with the skill. Prompts were "everyday writing jobs" (LinkedIn posts, hooks), not fiction. — [README](https://github.com/Ptlimited/writing-craft)
- **nuwrldnf8r/book_editor_skill** — staged developmental→line→voice→copy passes; humanizer "hard-blocks delivery while em dashes or curly quotes remain". Memoir/literary fiction. — [README](https://github.com/nuwrldnf8r/book_editor_skill)
- Language ports with many stars: op7418/Humanizer-zh (25,066), epoko77-ai/im-not-ai (Korean, 7,087), MrGeDiao/shuorenhua (3,100). — search API results

### Inferences
- No repo found targets English progression-fantasy / LitRPG / translated-webnovel voice specifically. English fiction tools are aimed at literary fiction or fanfic; the webnovel-specific packages are Chinese and focus on pacing ("爽点", hooks), tracking, and platform rules.
- The author's complaints (stacked fragments, "deep" lines, reactions that don't feel lived) match the "shapes" and "narrator watches instead of thinks" findings in fiction-prose-style better than anything in the generic humanizers.
- Star counts do not track fiction quality: the two highest-starred humanizers are non-fiction tools; the most careful fiction work has single-digit stars.

### Gaps
- Could not list repo file trees (GitHub API blocked per repo), so only files named in READMEs were read; oh-story's deslop SKILL.md and haowjy's style-creator prompt were not read in full.
- No independent user reports were checked; all "evidence" is from the repos' own READMEs.

## Which are specifically webnovel / light novel / serial / CJK style?

### Takeaway
Many Chinese ones, a few Korean/Japanese, none English-webnovel. Chinese packages are the most mature for serial-scale bookkeeping.

### Cited Findings
- Chinese: zenstory-ai/oh-story-claudecode (9,469★), tance-mang/chinese-webnovel-skills (195★), zy-zmc/tianming-skill (164★), xiaofeng-928/chinese-longnovel-skill (77★, "50章分阶段规划、状态回证、伏笔追踪"), TulanCN/vibe-noveling (33★), WindXRan/fanqie-radar (38★, ranking scraper), aimerfeng/novel-to-webnovel (3★, "翻译腔小说 → 中文网文风格... Convert translated novels (JP light novels, MTL drafts)"). — GitHub search results, e.g. [oh-story](https://github.com/zenstory-ai/oh-story-claudecode), [xiaofeng](https://github.com/xiaofeng-928/chinese-longnovel-skill), [novel-to-webnovel](https://github.com/aimerfeng/novel-to-webnovel)
- Korean: mane23-ai/claude-novel-skill (17★, "체계적 소설 작성 AI 협업 스킬"). Japanese: tanaka-naoki/japanese-creative-writing (2★, kaidan/novels). — [mane23-ai](https://github.com/mane23-ai/claude-novel-skill), [tanaka-naoki](https://github.com/tanaka-naoki/japanese-creative-writing)
- haowjy/creative-writing-skills mentions "serial fiction" in its pitch. — [README](https://github.com/haowjy/creative-writing-skills)

### Inferences
- The "author truth vs reader-known" timeline in oh-story is a useful idea for a 1000-chapter serial with secrets (this project already has `bible/secrets.md`).

### Gaps
- Korean/Japanese repos were not read beyond descriptions.

## Which have evidence they work, and what review/critique loops do they use?

### Takeaway
Real evidence is rare and mostly self-reported. The repos that publish failure numbers (fiction-prose-style, unslop, deslop, writing-craft) are the most credible, and all report that self-review or extra rewrite passes can make prose worse.

### Cited Findings
- fiction-prose-style: blind gold judge across 5 shuffled rounds with a different model family; reviewer subagent with no access to the writer's reasoning; a scanner against a baseline of liked chapters; optional trained paragraph detector on Hugging Face. "In roleplay prompt tests, self-review cost the prose its fun." — [SKILL.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/SKILL.md)
- fiction-prose-style cross-model diagnosis: "two models from different families (Claude and Codex) each wrote a candid diagnosis of the other's habits... Each caught what the other couldn't see in itself. Codex found the structural habits; Claude found the sentence-level ones." — [SKILL.md](https://raw.githubusercontent.com/unkarelian/fiction-prose-style/main/SKILL.md)
- writing-craft: with/without A/B under one blind judge, 10.2 vs 12.3 of 15 (non-fiction). — [README](https://github.com/Ptlimited/writing-craft)
- unslop: paired with-skill/without-skill arms, result "no-ship". — [README](https://github.com/theclaymethod/unslop)
- deslop: scan → revise → re-scan against original with fact check → stop; second pass worse 5–0. — [README](https://github.com/etodanik/deslop)
- Claude-Book: reviewer agents loop max 3 iterations. — [README](https://github.com/ThomasHoussin/Claude-Book)
- haowjy: critic lanes (one focus per pass) plus reader-sim on pivotal scenes. Calliope: beta-reader persona panel. — [haowjy](https://github.com/haowjy/creative-writing-skills), [Calliope](https://github.com/Calliope-Editor/writing-skills)

### Inferences
- Approaches that differ from a banned-pattern list:
  1. **Gold passages / few-shot from the author's own approved chapters** and a baseline built from them (fiction-prose-style, sepia persona exemplars).
  2. **Style extraction** from the author's prose into a profile (haowjy style-creator, xianzl forge-novel-style, unslop teach).
  3. **Calibration against real pre-2022 human writing in the same genre**, measuring rates (questions in narration, ellipses, "!") instead of only banning phrases (fiction-prose-style §13).
  4. **Structure-level choices before drafting** (sepia architecture sheet, prose-craft-2 Posture Board, xianzl story-engine gate).
  5. **Blind pairwise judging against a gold excerpt** by a different model family.
  6. **Narrow reviewer that flags only, never rewrites**, told that zero flags is fine.
  7. **Reader simulation** (reader-sim, beta-reader panel).
  8. **Adding human mess**, not just removing tells: "leave it loose", unclosed minor logic, irrational choices (fiction-prose-style, tance-mang human).
  9. **Sampling tricks**: sam-paech/antislop-sampler (363★) "uses a backtracking mechanism to go back and retry with adjusted token probabilities when it encounters a disallowed word or phrase" — [README](https://github.com/sam-paech/antislop-sampler). This needs local-model logit access, so it cannot be used with Claude in Claude Code (inference).
- The most transferable lesson for this project: lists alone produce substitute tics; a narrow fresh-eyes flagger plus comparison against the author's approved passages is what the stronger repos converge on.

### Gaps
- No third-party benchmark compares these fiction skills against each other.
