# How AI-assisted novelists and novel tools get prose that doesn't read as AI (2024-2026)

**Method note.** Direct page fetches failed for most of these sites: sudowrite.com, novelcrafter.com and arxiv.org do not resolve in this session's network, and royalroad.com returned HTTP 403. **Everything below comes from search-engine summaries and snippets** ([snippet]), not from pages I read in full. Quotes are what the search summaries showed. Check the original pages before quoting any wording as exact. Vendor blogs (Sudowrite, Chapter, Inkfluence, Storyloft and others) are marketing, and I say so where it matters.

## Q1: What do successful AI-assisted fiction authors say actually removes the "AI voice"?

### Takeaway
No source I found says that adding more rules works. The evidence points two ways. (a) Show the model real prose instead of describing the style. (b) The bigger lever: the human rewrites dialogue and voice-heavy lines, and keeps only part of the AI draft. The strongest evidence, a 2025-26 preregistered study, found that prompting with examples still read as AI to experts and to detectors. Only fine-tuning on the author's full body of work removed the tells.

### Cited Findings
- Chakrabarty, Ginsburg and Dhillon, "Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers" (arXiv 2510.13939). Set-up: MFA-trained expert writers against frontier models emulating 50 acclaimed authors, with excerpts of up to 450 words. In-context prompting meant giving the model examples in the prompt. With in-context prompting, MFA-trained readers "strongly disfavored" the AI text for stylistic fidelity and quality. Fine-tuning on each author's complete works reversed this, and experts then favoured the AI for stylistic fidelity. [snippet] — [arXiv 2510.13939v4](https://arxiv.org/html/2510.13939v4); [UMich news](https://michigannow.vpcomm.umich.edu/2026/01/when-ai-learns-an-authors-voice-even-experts-prefer-it/)
- Same study: AI detectors flagged about 97% of the in-context-prompted outputs and about 3% of the fine-tuned ones. The authors say fine-tuning "eliminates detectable AI stylistic quirks (e.g., cliché density)". Effect sizes differ between arXiv versions (the expert odds ratio is 8.16 in v1 and 16.65 in v4). [snippet] — [arXiv 2510.13939 v1 pdf](https://arxiv.org/pdf/2510.13939v1); [v4](https://arxiv.org/pdf/2510.13939v4)
- Companion paper: experts preferred the human writing in 82.7% of cases under in-context prompting, but preferred the AI 62% of the time after fine-tuning. [snippet] — [arXiv 2601.18353](https://arxiv.org/html/2601.18353v1)
- "Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate": few-shot prompting alone has trouble imitating implicit style. [snippet] — [arXiv 2509.14543](https://arxiv.org/html/2509.14543v1)
- A summary of the Authors Guild's best practices: "Rewrite AI-generated content in your own voice before incorporating it". This came through a Medium write-up, and I did not find the Guild's original document. [snippet] — [Medium, Craft-First Writing with AI](https://medium.com/craft-first-writing-with-ai/ai-assisted-writing-best-practices-for-craft-first-authors-f3bfdc9faaf2)
- Rie Kudan, an Akutagawa Prize winner, reportedly kept chatbot text to small pieces such as dialogue fragments and rewrote all of it. The same article describes this workflow: outline by hand, take a few AI alternatives, rewrite all dialogue yourself, then do a fact-check pass. [snippet] — [Medium, "5 Writers Who Use It and Own It"](https://medium.com/@elisabethdecordoba/what-ai-really-does-to-novels-5-writers-who-use-it-and-own-it-5de9a1132887)
- Practitioner guides (vendor or blog quality) give rules such as "write all dialogue yourself", rewrite the AI's rough pass by hand and "keep maybe 40 percent", or keep the first sentence of a suggestion and rewrite the rest. [snippet] — [lifeslittlecorner.com](https://lifeslittlecorner.com/how-to-write-a-novel-with-ai/); [storyloft.app](https://storyloft.app/use-ai-to-write-a-book-without-losing-your-voice/); [storyspark.ai](https://storyspark.ai/blog/how-to-write-a-novel-with-ai-without-losing-your-voice)
- Joanna Penn (The Creative Penn) has described using her own published fiction as examples to steer voice and tone. She frames the work as human oversight plus "author voice". Most of the material is from 2023-24. I found no 2025 source with a line-by-line method from her. [snippet] — [Creative Penn 2023 "AI-assisted artisan author"](https://www.thecreativepenn.com/2023/05/05/ai-assisted-artisan-author/); [Creative Penn 2024 with Rachelle Ayala](https://www.thecreativepenn.com/2024/06/21/collaborative-writing-with-ai-with-rachelle-ayala/); [PublishDrive Brave New Bookshelf #47](https://publishdrive.com/brave-new-bookshelf-47-embracing-ai-for-creative-authorship-with-joanna-penn-from-the-creative-penn.html)
- On banned-word lists, one critic argues a list of words won't fix writing that misses the mark. Another piece recommends a *personal* list built from your own drafts, with each hit checked in context. [snippet] — [sabinavarga.substack.com "Ban all words"](https://sabinavarga.substack.com/p/ban-all-words); [youraicopyeditor.substack.com](https://youraicopyeditor.substack.com/p/stop-your-writing-from-sounding-like)

### Inferences
- Rules and examples in a prompt make output better, but by the study's measure they don't bring it to "not AI". The things that reliably removed the AI voice were fine-tuning, which a Claude Code project can't use, and human rewriting.
- For this project, the practical lesson is that adding more rules to `no-ai-slop` and `author-voice` gives smaller and smaller returns. The likely gains come from (1) author-written anchor passages that Claude imitates, and (2) the author writing or rewriting the voice-heavy lines: MC thoughts, reactions, jokes and dialogue.

### Gaps
- I found no published workflow from a named, commercially successful webnovel or LitRPG author that uses AI for drafting. Most such authors don't disclose it.
- I couldn't read the full study PDFs, so the exact numbers come from snippets and differ between versions.

## Q2: What features do Sudowrite, NovelCrafter and others use for voice?

### Takeaway
Both main tools moved from "describe your style" towards "paste your prose". Sudowrite also briefly offered a model trained on the user's writing. NovelCrafter's own course warns that too many style rules make prose mechanical.

### Cited Findings
- **Sudowrite Muse, Style Examples.** You paste in sample passages, up to about 1,000 words in Draft. The examples are shared across your whole account, not tied to one project. In June 2025, Style Examples were added to "Excellent" prose mode. A user feature request says the 40-word "Style" description field is "very restrictive" and asks for several labeled examples per project. [snippet] — [Sudowrite changelog Jun 2025](https://feedback.sudowrite.com/changelog/adding-style-examples-to-excellent); [feature request](https://feedback.sudowrite.com/p/better-style-controls-longer-instructions-multiple-labeled-style-examples); [Muse docs](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/sudowrite-muse/4k9bFDMSyic6mFPkYFHrkZ)
- **Sudowrite "My Voice".** This trains a custom voice from your uploaded or pasted writing, up to about 4,000 words, then restyles highlighted prose. It went to early access in July 2025 and open beta in August 2025. The docs suggest a second pass if the first rewrite is too subtle. A feedback post titled "The return of My Voice", with comments from Jan and Mar (probably 2026), suggests it was withdrawn. I couldn't confirm its current status. [snippet] — [changelog Aug 2025](https://feedback.sudowrite.com/changelog/my-voice-is-now-in-open-beta); [early access Jul 2025](https://feedback.sudowrite.com/changelog/early-access-my-voice); [docs](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/my-voice-beta/5yjethEvdaYgJc1Ss3ExG5); [feedback "return of my voice"](https://feedback.sudowrite.com/p/the-return-of-my-voice)
- **Sudowrite's own reasoning** (vendor marketing): "Most AI tools claim to match your voice using a style prompt, which is just a description. Sudowrite uses actual prose samples in Story Bible, Muse, and Rewrite Customize". It also says a style instruction "influences word choice in a vague directional way. It does not learn your rhythm", and "The AI mirrors patterns better from examples than from descriptions." [snippet] — [Sudowrite blog: AI voice matching](https://sudowrite.com/blog/ai-voice-matching/); [Sudowrite blog: AI keeps your voice](https://sudowrite.com/blog/ai-keeps-your-voice/)
- **NovelCrafter style Codex entry.** The course lists the usual parts of a style entry: narrative voice, description, dialogue handling and do's and don'ts. Its troubleshooting section names "creating so many rules that writing becomes mechanical, disrupting natural flow and producing stilted prose" as a failure. The fix it gives is to focus on the key elements that matter most to the voice and to edit the rest in afterward. A related entry says rigid prose comes from rules "that don't allow for natural variation". [snippet] — [NovelCrafter: effective style entries](https://www.novelcrafter.com/courses/codex-cookbook/effective-style-entries)
- **NovelCrafter "Simple Style Mimicry" and "Your Voice" presets.** You add a snippet of your own chapter to the context, and the AI imitates it. There is also a "Style Guide Writer" preset that interviews you and writes a style guide. [snippet] — [simple style mimicry](https://www.novelcrafter.com/courses/prompts-and-presets/simple-style-mimicry); [writing samples FAQ](https://www.novelcrafter.com/help/faq/write/writing-samples); [style guide writer](https://www.novelcrafter.com/courses/prompts-and-presets/style-guide-writer)
- **NovelCrafter Voice Sheets.** A character's Codex entry can hold sample lines: how the character talks by default, how they talk to specific people, and how their speech changes with emotion. The aim is to capture the character's essence, not lines for the AI to paste in verbatim. [snippet] — [NovelCrafter: voice sheets](https://www.novelcrafter.com/courses/codex-cookbook/voice-sheets)
- NovelCrafter uses your own model provider or API key. Kindlepreneur (Dec 2025 update) calls it "the gold standard for a lot of authors". One reviewer's test found NovelCrafter kept continuity better than Sudowrite because the Codex feeds exact per-scene context. That is a single user's test, and Kindlepreneur has affiliate ties. [snippet] — [Kindlepreneur NovelCrafter review](https://kindlepreneur.com/novelcrafter-review/); [Inkfluence comparison (competitor)](https://www.inkfluenceai.com/blog/sudowrite-vs-novelcrafter-2026)
- Sudowrite's LitRPG and progression-fantasy blog recommends a story bible and character cards that track power levels, and names Claude 3.7 Sonnet as the recommended default model for those genres. [snippet] — [Sudowrite progression fantasy AI](https://sudowrite.com/blog/progression-fantasy-ai/)

### Inferences
- The project's `bible/voice-examples.md` is the same idea as NovelCrafter's style mimicry, Voice Sheets and Sudowrite's Style Examples. Industry practice says it should hold more *author-written* passages and fewer rules.
- NovelCrafter's documented warning describes the risk the author is running into: rule lists that keep growing produce stilted prose.

### Gaps
- I found no independent, controlled comparison of the tools' voice matching.
- I couldn't confirm whether Sudowrite's My Voice still exists as of December 2026.

## Q3: What role does the human play in workflows that work, and what do platforms and readers say?

### Takeaway
In the workflows people describe, the human owns the outline, the decisions, and every voice-heavy line, especially dialogue. AI supplies rough material and does the bookkeeping. Royal Road requires labels, separates "AI-assisted" from "AI-generated", and has trialled a detector. Readers watch for tells such as heavy em-dash use, but accusations are often wrong.

### Cited Findings
- Royal Road's AI policy has two tiers. "AI-Generated" means the author prompts the AI to write and "merely directs it". That content must be moderated and refined by the author. Novels with only negligible AI snippets can be tagged "AI-assisted", with a note in the author notes. Reviews and comments may not contain AI text except as quotes. The policy dates from mid-2023. [snippet] — [Royal Road blog 57](https://www.royalroad.com/blog/57)
- Royal Road trialled an AI detector for its Writathon, with a 30% threshold for disqualification. It acknowledged that some human-written chapters read as AI-edited. [snippet] — [Royal Road blog 85](https://www.royalroad.com/blog/85/ai-update-writathoncomplete)
- Reader tells: a fan guide says AI uses em-dashes "multiple times per paragraph, stack[s] emphasis inside them" and replaces commas or sentence breaks with them. Authors object that they used em-dashes long before AI. [snippet] — [rentry "Spotting AI-Written Fanfiction"](https://rentry.co/ijustmadesomebulllshit); [itch.io thread](https://itch.io/post/16238402)
- Backlash case: a fantasy author left AI prompts in a published book, and a reader posted screenshots. [snippet, headline only] — [Fandom Pulse](https://fandompulse.substack.com/p/fantasy-author-threatens-to-sue-reader); Chuck Wendig on "Shy Girl" and AI in writing, Mar 2026 [headline only] — [terribleminds](https://terribleminds.com/ramble/2026/03/20/shy-girl-ai-in-writing-and-a-new-perniciousness)
- The Chakrabarty study found that general (non-expert) readers favoured even the in-context AI text on quality, while experts did not. [snippet] — [arXiv 2510.13939v4](https://arxiv.org/html/2510.13939v4)

### Inferences
- Webnovel readers are a mixed audience. Mass readers may not notice average AI prose, but a vocal minority hunts for tells, and an exposure (left-in prompts, a detector flag) damages a reputation. Under Royal Road's tiers, AI-written chapters need a label. Webnovel.com's policy was not researched here.

### Gaps
- I didn't get Royal Road's current (2025-26) wording, because the site returned 403. Webnovel.com's AI policy was not covered.

## Q4: Advice specific to voice-driven, humorous, first-person or close-third MCs

### Takeaway
I found almost nothing specific. The general guidance points to the same answer: the narrator's voice, jokes and reactions are the parts authors keep for themselves or rewrite.

### Cited Findings
- Guides say dialogue and character voice are what the human should rewrite: "rewriting dialogue, adding specificity, and fixing character voice". [snippet] — [storyloft.app](https://storyloft.app/use-ai-to-write-a-book-without-losing-your-voice/); [lifeslittlecorner.com](https://lifeslittlecorner.com/how-to-write-a-novel-with-ai/)
- NovelCrafter's Voice Sheets let you set per-character speech, including how it shifts with emotion and by listener. [snippet] — [NovelCrafter voice sheets](https://www.novelcrafter.com/courses/codex-cookbook/voice-sheets)
- One LitRPG tool blog (Chapter) suggests ChatGPT is weakest at drafting LitRPG and strongest at pre-writing. It says a co-writing tool suits authors who draft their own prose line by line and use AI only when stuck. [snippet, vendor] — [blog.chapter.pub](https://blog.chapter.pub/best-ai-for-writing-a-litrpg-novel/)

### Inferences
- For a humorous close-third MC, the author's own short voice samples work best as anchors in the prompt: the MC's thoughts, reactions and complaints. The fresh-eyes review should compare drafts against those samples, not against a rule list. The author could also write the key reaction lines in a draft by hand, which follows the "human rewrites dialogue" pattern above.

### Gaps
- I found no source on AI-assisted comedic or snarky narration, and no webnovel author describing a voice workflow for a humorous MC.
