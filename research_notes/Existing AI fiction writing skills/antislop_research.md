# Anti-slop research and tools for LLM creative writing (2024-2026)

Research date: 2026-12-16. Network notes: arxiv.org, alphaxiv.org and eqbench.com were blocked from this session, so paper content marked "(search snippet)" comes from search-engine summaries, not from reading the paper. GitHub repos were cloned and read directly (marked "(read in repo)").

## 1. Which concrete techniques reduce slop / AI voice for a closed model like Claude, and what is the evidence?

### Takeaway
The techniques with the strongest measured effects (backtracking samplers, FTPO/DPO fine-tuning, fine-tuning on an author's full works) all need model weights or sampler access, so they cannot be used with Claude. What is left for Claude is prompt-level work: draft-then-edit passes against a known taxonomy of AI idiosyncrasies, giving the model strong human-written source material (titles, passages), and running an external lint on the output. The evidence for prompt-only methods is weaker: few-shot editing helps but "falls far short of human expert performance", and in-context style imitation was strongly disliked by expert readers.

### Cited Findings
**Sampler / fine-tune methods (NOT usable with Claude):**
- Antislop Sampler "uses a backtracking mechanism to go back and retry with adjusted token probabilities when it encounters a disallowed word or phrase"; since 2024-10-13 it also supports regex bans, e.g. to "prevent over-used phrasing like 'not x, but y'". Works with local transformers models, koboldcpp (v1.76+), open-webui. (read in repo) — [antislop-sampler README](https://github.com/sam-paech/antislop-sampler)
- The README says per-token logit biasing is "quite ineffective since most slop words & phrases are more than one token, and it impairs output quality if we downregulate all those partial-word tokens". (read in repo) — [antislop-sampler README](https://github.com/sam-paech/antislop-sampler)
- Antislop paper (Paech, Roush, Goldfeder, Shwartz-Ziv; arXiv 2510.15061, Oct 2025; ICLR 2026): sampler "suppresses 8,000+ patterns while maintaining quality, whereas token banning becomes unusable at just 2,000"; FTPO fine-tuning "reduces slop by approximately 90% while maintaining quality"; DPO "suffers significant degradation in writing quality and lexical diversity despite achieving weaker suppression". (search snippet; paper not read) — [arXiv 2510.15061](https://arxiv.org/abs/2510.15061); [ICLR 2026 listing](https://iclr.cc/virtual/2026/poster/10008156)
- Auto-Antislop pipeline: generate baseline, find slop with slop-forensics, regenerate with antislop-vllm, fine-tune with FTPO. Requires an NVIDIA GPU and open weights (default config unslops gemma-3-4b-it). (read in repo) — [auto-antislop](https://github.com/sam-paech/auto-antislop)
- Chakrabarty, Ginsburg, Dhillon (arXiv 2510.13939, preprint): in-context prompting to imitate authors was "strongly disfavored by MFA-trained readers for both stylistic fidelity (OR=0.16) and writing quality (OR=0.13)"; fine-tuning ChatGPT on authors' complete works reversed this (fidelity OR=8.16, quality OR=1.87). Reader counts differ between versions (v1: 159; latest: 28 MFA + 516 general readers). (search snippet) — [arXiv 2510.13939](https://arxiv.org/abs/2510.13939); [UMSI news](https://si.umich.edu/about-umsi/news/when-ai-learns-authors-voice-even-experts-prefer-it)

**Prompt / process methods (usable with Claude):**
- "Can AI writing be salvaged?" (Chakrabarty, Laban, Wu; CHI 2025): professional writers edited LLM paragraphs; their agreed problems were formalised into a 7-category idiosyncrasy taxonomy (examples: clichés, unnecessary exposition). LAMP corpus = 1,057 instruction/response pairs with expert edits (literary fiction, creative non-fiction). Few-shot prompting "can detect and rewrite problematic spans" but "falls far short of human expert performance". Preference order: writer-edited > LLM-edited > raw LLM text. No significant quality difference between GPT-4, Claude 3.5 and Llama 3.1. (search snippet) — [arXiv 2409.14509](https://arxiv.org/abs/2409.14509)
- Pron vs Prompt (EMNLP 2024): 5,400 expert assessments preferred novelist Patricio Pron over GPT-4 Turbo on every dimension; but "GPT-4 writes more creatively using Pron's titles than its own titles", i.e. human-supplied creative seeds improved the model's output. (search snippet) — [ACL Anthology 2024.emnlp-main.1096](https://aclanthology.org/2024.emnlp-main.1096)
- Echoes in AI (Xu et al., PNAS Aug 2025): human stories have significantly higher "Sui Generis" (plot uniqueness) scores than GPT-4/LLaMA-3 stories; LLM plots reuse a shared set of elements; "very small variance appeared across different instruction prompts" (i.e. prompt rewording barely changed plot sameness). (search snippet) — [arXiv 2501.00273](https://arxiv.org/abs/2501.00273); [PMC mirror](https://pmc.ncbi.nlm.nih.gov/articles/PMC12415252)
- Measuring AI "Slop" in Text (Shaib, Chakrabarty, Garcia-Olano, Wallace; Sep 2025): expert-interview taxonomy; style dimensions reportedly include repetition, templatedness, unnatural fluency, off-register tone, unnecessary complexity; binary slop judgments are somewhat subjective but correlate with coherence/relevance; automated/LLM methods "struggle" to capture it. Code: github.com/cshaib/slop. (search snippet; dimension list from a secondary summary, unverified) — [arXiv 2509.19163](https://arxiv.org/abs/2509.19163)
- Temperature/min-p: EQ-Bench generates at temperature 0.7, min_p 0.1. (read in repo) — [creative-writing-bench README](https://github.com/EQ-bench/creative-writing-bench). Claude's API exposes temperature but not min-p; in Claude Code/skills there is no sampler control at all. I found no measured study of temperature effects on Claude's fiction specifically.

### Inferences
- For this project (Claude via skills only), the realistic stack is: (1) the author supplies the creative seeds (premise twists, titles, beats) since human seeds measurably helped GPT-4; (2) Claude drafts; (3) a separate editing pass targeted at a named taxonomy (the LAMP/CHI taxonomy is the best-evidenced one) rewrites flagged spans; (4) a deterministic script lints for known slop phrases and the "not X, but Y" pattern; (5) the author does final edits, which the research says is the step that matters most.
- "Style transfer from the author's own text" via examples in the prompt is supported only weakly: the one controlled study found in-context imitation lost badly to human experts with MFA readers. Voice examples are still useful as rejected-line/fix pairs (what the project already does), but they should not be expected to produce a human voice alone.
- Plot-level sameness ("Echoes in AI") is not fixed by phrase banning or prompting; it argues for the author owning story decisions, which matches the project's CLAUDE.md.

### Gaps
- Could not read the Antislop paper itself (arXiv blocked), so its human-baseline frequency numbers and per-model results are not quoted.
- Could not confirm the 7 category names in the CHI 2025 taxonomy from the primary source.
- No controlled study found on persona prompts ("write as a webnovel author") for fiction quality.
- No study found measuring draft-then-rewrite with Claude specifically.

## 2. Do banned-phrase lists work, or do models switch to new tells (whack-a-mole)?

### Takeaway
At the sampler level, bans work (thousands of phrases with quality kept), but Paech's own pipeline is built on the assumption that new slop appears once old slop is banned, so it re-profiles and re-bans over several iterations. At the prompt level (a "do not use these words" list in instructions), there is controlled evidence that negative instructions can raise the chance of the forbidden token, and no creative-writing study showing they work. A post-hoc lint that detects and then forces a rewrite is the closed-model equivalent of the sampler's backtracking.

### Cited Findings
- Auto-antislop config: "Iteration 1: Generates a dataset using antislop, banning those strings & ngrams. Recomputes the slop strings/ngrams at the end & adds any new slop to the ban lists"; "Iteration 2+: Extra iterations catch slop that emerges after the initial set is banned"; "num_iterations: 2 # Minimum 2 iterations (this is enough to catch most slop)". Defaults ban the top 600 slop phrases first, then 100 new ones per later iteration. (read in repo) — [auto-antislop config](https://github.com/sam-paech/auto-antislop/blob/main/auto_antislop_config.yaml)
- The same config ships (commented-out) regexes for "it's not x, it's y", "not just X -- Y", "no longer just X. It is Y" and "not X, but Y" constructions, showing the author treats these as structural tells, not words. (read in repo) — [auto-antislop config](https://github.com/sam-paech/auto-antislop/blob/main/auto_antislop_config.yaml)
- Antislop sampler README: "It's recommended that you roll your own slop list! The slop_phrase_prob_adjustments.json file is mostly auto-generated ... not well optimised or curated." (read in repo) — [antislop-sampler](https://github.com/sam-paech/antislop-sampler)
- Token-level banning "becomes unusable at just 2,000" patterns vs sampler 8,000+. (search snippet) — [arXiv 2510.15061](https://arxiv.org/abs/2510.15061)
- "Don't Think of the White Bear" (arXiv 2511.12381, 2025): instructions like "do not mention X" can increase the probability of X ("ironic rebound"); introduces ReboundBench. (search snippet) — [arXiv 2511.12381](https://arxiv.org/abs/2511.12381)
- arXiv 2601.08070 (Jan 2026) studies negative constraints ("do not use the word Paris") and finds weaker suppression in failing cases. Not creative writing. (search snippet) — [arXiv 2601.08070](https://www.arxiv.org/pdf/2601.08070)
- I found no controlled study of banned-word prompt lists in creative writing; practitioner posts recommend positive reformulation but give no data. (search snippet) — [16x Eval blog](https://eval.16x.engineer/blog/the-pink-elephant-negative-instructions-llms-effectiveness-analysis)

### Inferences
- Whack-a-mole is real and expected by the tool authors: banning removes specific strings, and the model substitutes the next most likely phrasing. The fix in the research is iteration plus pattern-level (regex/structure) bans, not ever-longer word lists.
- For Claude: keep long banned-phrase lists out of the drafting prompt (rebound risk, and they eat context), describe the wanted voice positively in the prompt, and run the banned list as a check after drafting. Re-profile the project's own chapters periodically to find this model's new tells, which is the slop-forensics approach applied to one's own output.

### Gaps
- No quantitative data found on substitution rate (how often a banned phrase is replaced by a near-synonym tell) for any model, open or closed.
- No data on whether a prompt-level ban list changes Claude's output either way.

## 3. Are there public slop lists or detectors that can run locally as a lint step?

### Takeaway
Yes. EQ-Bench's creative-writing-bench repo ships the exact lists and the slop-index function used on the leaderboard (MIT), and slop-forensics can build a custom list from any text corpus, including the project's own chapters compared against a human baseline. Both run offline for scoring; only the dataset-generation step calls an API.

### Cited Findings
- `creative-writing-bench/data/` contains `slop_list.json` (1,000 single words), `slop_list_bigrams.json` (200), `slop_list_trigrams.json` (200), `slop_phrase_prob_adjustments.json` (50,084 phrase entries), `human_writing_profile.json`, and `negative_criteria.txt`. (read in repo, counts computed locally) — [creative-writing-bench](https://github.com/EQ-bench/creative-writing-bench)
- Sample top trigrams: "voice barely whisper", "took deep breath", "heart pounding chest", "could shake feeling", "casting long shadows", "air thick scent", "smile playing lips", "days turned weeks", "felt like eternity", "shiver run spine" (stop words removed). Sample phrase entries: "testament to", "tapestry", "barely above a whisper", "eyes never leaving", "practiced ease", "maybe, just maybe", "maybe that was enough", "little did he know", "was only just beginning". The single-word list is heavy with generated fantasy names (aelara, aethelgard, elara...). (read in repo) — [creative-writing-bench data](https://github.com/EQ-bench/creative-writing-bench/tree/main/data)
- Leaderboard slop index (`core/metrics.py`, `calculate_slop_index`): takes the first 600 entries of `slop_phrase_prob_adjustments.json`, weights each, counts whole-word regex matches, and returns `(slop_score / total_words) * 1000`. The comment says "This is the way it's calculated for the eqbench creative writing leaderboard." Dependencies: joblib, wordfreq, nltk. (read in repo) — [metrics.py](https://github.com/EQ-bench/creative-writing-bench/blob/main/core/metrics.py)
- A third-party wiki says the displayed slop score weights roughly 60% slop words, 25% "not X but Y" patterns, 15% slop trigrams. Not confirmed in the repo code I read. (search snippet) — [aiwiki Creative Writing v3](https://www.aiwiki.ai/wiki/creative_writing_v3)
- EQ-Bench judge "negative criteria": Unearned Transformations, Incongruent Ending Positivity, Overwrought, Purple Prose, Amateurish, Unsurprising or Uncreative, Tell-Don't-Show, Weak Dialogue, Meandering. (read in repo) — [negative_criteria.txt](https://github.com/EQ-bench/creative-writing-bench/blob/main/data/negative_criteria.txt)
- slop-forensics (MIT, 2025): profiles over-represented words/bigrams/trigrams against common English, builds slop lists, and clusters models into a "phylogenetic tree" by shared slop. Dataset generation needs an OpenAI-compatible key (OpenRouter); profiling and list creation run on local JSONL. (read in repo) — [slop-forensics](https://github.com/sam-paech/slop-forensics)
- Auto-antislop's `human_writing_profile.json` was generated with slop-forensics from the human-written Reddit WritingPrompts dataset (Nitral-AI/Reddit-SFW-Writing_Prompts_ShareGPT), giving a human baseline to compare against. (read in repo) — [auto-antislop data](https://github.com/sam-paech/auto-antislop/tree/main/data)
- Shaib et al. slop measurement code is at github.com/cshaib/slop (not inspected). (search snippet) — [arXiv 2509.19163](https://arxiv.org/abs/2509.19163)

### Inferences
- A `tools/slop_lint.py` for this project is straightforward: load the EQ-Bench trigram/bigram/phrase lists plus the "not X, but Y" regexes from auto-antislop, report hits and a per-1000-words index for each chapter, and feed into `tools/review_gate.py`. It should be paired with a project-specific list built by running slop-forensics' profiling on the project's own approved vs rejected passages.
- The generic lists are tuned to the average LLM story (often fantasy, often older models). Lines the author has flagged ("He had owned a tail for about half a day and he already hated it.", "That was fine, probably.") contain no listed phrase; they are rhythm/stance tells (wry deadpan closer, hedge tag). A list will not catch these; they need the structural regexes or the editing-pass taxonomy.

### Gaps
- Did not run the lint on the project's chapters (out of scope for this research task).
- Licence of the EQ-Bench data files assumed MIT from repo; not separately checked per file.

## 4. What do benchmarks say about Claude models' creative writing vs others?

### Takeaway
Claude models sit at or near the top of both public creative-writing benchmarks, but EQ-Bench is judged by Claude Sonnet 4.6 with self-bias explicitly not controlled, and both benchmarks use LLM judges, so neither measures "sounds human" directly. The CHI 2025 human-expert study found no significant quality difference between GPT-4, Claude 3.5 and Llama 3.1 paragraphs.

### Cited Findings
- EQ-Bench Creative Writing v3 method: 32 prompts x 3 iterations, temp 0.7, min_p 0.1, rubric + pairwise Glicko Elo, judge Claude Sonnet 4.6, outputs truncated to 4,000 chars. Biases "not explicitly controlled for include potential judge self-bias ... and 'slop' bias (favoring overused tropes)". (read in repo) — [creative-writing-bench README](https://github.com/EQ-bench/creative-writing-bench)
- Elo snapshot from the repo's `elo_results.zip` (repo last commit 2026-06-24; normalised Elo): claude-fable-5 2192 (1st), claude-opus-4-7 2179 (2nd), gpt-5.5 2019, claude-opus-4-8 1988, gpt-5.4 1987, claude-sonnet-4-6 1946, claude-opus-4-6 1924, glm-5.2 1793 ... claude-sonnet-4.5 1756, claude-opus-4-5 1746, claude-3.5-sonnet 1449, claude-3.7-sonnet 1400. The live site may be newer. (read in repo, computed locally) — [creative-writing-bench](https://github.com/EQ-bench/creative-writing-bench)
- Lech Mazur's Creative Story-Writing Benchmark (current README, 68 writer models, 138,084 judgments by multiple evaluator models): 1 GPT-6.3 Astra (high) 4.254; 2 GPT-6.2 Astra 4.222; 3 Claude Fable 5.2 (high) 3.477; 5 Claude Fable 5.1 3.439; 6 Claude Opus 5 (xhigh) 3.380; 7 Claude Opus 5.5 (high) 3.259. (read in repo) — [lechmazur/writing](https://github.com/lechmazur/writing)
- Critics: one vendor post claims EQ-Bench agreed with expert writers only 43% of the time; this comes from a competing benchmark vendor. (search snippet) — [Surge AI Hemingway-bench](https://surgehq.ai/blog/hemingway-bench-ai-writing-leaderboard)
- No significant differences in perceived quality or edit types across GPT-4, Claude 3.5 and Llama 3.1. (search snippet) — [arXiv 2409.14509](https://arxiv.org/abs/2409.14509)

### Inferences
- Benchmarks say Claude is among the best at LLM-judged story quality; they do not say Claude avoids AI voice. Every model in the human-expert studies still needed heavy expert edits. Model choice is not the fix; process is.
- The model running this project (Opus 5.5) ranks 7th on Mazur's board, close to the Claude Fable models; switching model would change quality only marginally on these measures.

### Gaps
- Could not read eqbench.com for the current per-model slop scores (blocked); no Claude-specific slop index number is cited here.
- No benchmark found that uses human readers to measure "reads as AI" across current Claude models.
