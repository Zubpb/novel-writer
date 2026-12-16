# Higgsfield (higgsfield.ai) for long-form anime video, as of December 2026

Note on sourcing: higgsfield.ai and most third-party pages could not be fetched from this session (the network blocks those hosts). **Every fact below comes from web-search result snippets, not full pages I read**, unless stated otherwise. Plan prices and model lists from the user's own screenshots (Dec 2026) are treated as ground truth for current prices. Third-party pricing blogs disagree with each other, so check the in-app "Generate N credits" figure before budgeting.

## 1. Credits per second for each video model, and what "unlimited" covers

### Takeaway
For the user's listed models, the best-supported rates are Kling 4.5 Preview at about 4 credits/s for a 480p draft and 15 credits/s at 1080p, and Seedance 2.5 at 3/7/16 credits/s for 480p/720p/1080p. "Unlimited" is a time-limited promo bonus on certain models, sits on a slower separate queue, and comes with unquantified fair-use limits. Sources disagree on which plans get it and for how long.

### Cited Findings
- Plans (user screenshot, Dec 2026): free trial 30 days ($0, then $59/mo); Starter $19/mo, 270 credits; Plus $47 first month (renews $59), 1,200 credits; Ultra $79 first month (renews $129), 3,000 credits; also 6K and 9K tiers; annual billing saves up to 69%; "unlimited models for 7 days" on Plus/Ultra; Seedance 2.5 "Unlimited 30 days" promo. — user screenshots
- Third-party summary: plans run "$19 to $375 a month for 270 to 9,000 credits"; at list price that is about $0.049/credit on Plus, $0.043 on Ultra and $0.042 on Ultra 6K/9K. API use is billed separately in dollars, not plan credits. — [Wireflow](https://www.wireflow.ai/blog/higgsfield-ai-pricing), [OpenArt](https://openart.ai/blog/higgsfield-ai-pricing-guide/), [Renoise (Dec 2026)](https://renoise.ai/blog/higgsfield-ai-pricing) (snippet, aggregated)
- **Kling 4.5 Preview:** a 45 s 480p draft costs 45 credits (about $2.21 on Plus) and the same clip at 1080p costs 112.5 credits (about $5.53). Clips run up to 45 s with multiple shots and native sound, and an optional 480p Draft lets you preview before rendering at 1080p. — [Higgsfield blog: Kling 4.5 on Higgsfield](https://higgsfield.ai/blog/kling-4-5-on-higgsfield), [Origami](https://origami.sa/en/blog/kling-4-5-ai-video-45-seconds/) (snippet)
  - Conflict: the same search snippet also quotes "4 credits per second for a 480p draft and 15 credits per second at 1080p", which gives 180 and 675 credits for 45 s, not 45 and 112.5. Pixeldojo lists 79 (draft) and 293 (1080p) for 45 s, and Nereo lists 124 and 484, which probably reflect other platforms. The user's own screenshot showed "Generate 20 → 10 credits" (a discount). — [Pixeldojo](https://pixeldojo.ai/guides/kling-4-5-preview-prompting-guide), [Nereo](https://www.nereo.io/blog/how-to-use-kling-4-5), [FourWeekMBA](https://fourweekmba.com/ai-kling-4-5-on-higgsfield-checked-38-below-fal-not-half/) (title: "38% below fal, not half")
  - Launch promo: eligible paid accounts get some free 480p Draft and 1080p generations of up to 45 s, with the number depending on plan. — [Higgsfield blog](https://higgsfield.ai/blog/kling-4-5-on-higgsfield) (snippet)
- **Seedance 2.5 (ByteDance):** 3, 7 and 16 credits/s at 480p, 720p and 1080p. A 10 s 720p clip is 70 credits ($3.43), and an 8 s clip is 128 credits at 1080p, 56 at 720p and 24 at 480p. — [Higgsfield: Seedance 2.5 pricing 2026](https://higgsfield.ai/blog/seedance-2-5-pricing-2026), [Segmind, 6 Dec 2026](https://www.segmind.com/higgsfield-alternative) (snippet)
  - No confirmed Higgsfield 4K or Draft-mode rate for 2.5. Higgsfield's post says it is native 480p/720p "on most integrations" with 4K upscaling on some. — same sources (snippet). The user's screenshot does show "4K, Draft, 4s-30s".
- **Happy Wan (Alibaba):** launched 7 Dec 2026 on Alibaba Cloud Model Studio and Higgsfield. It was the anonymous "Black Falcon" entry that topped Higgsfield Arena. Clips run up to 45 s (Wan 3.0 allowed 30 s), it takes up to 70 references per generation, output is 1080p with optional audio, and References and Frames are among its modes. One page says 33.75 credits per Arena video against 80 for Seedance 2.5. — [DataCamp](https://www.datacamp.com/es/blog/happy-wan), [Let's Data Science](https://letsdatascience.com/news/alibaba-launches-happywan-video-model-with-45-second-single-0b8f9e8a) (snippet; single outlet, Arena figures are Higgsfield's own leaderboard)
- **Genjutsu (video-to-video restyle):** Standard costs 2/7/12 credits/s at 480p/720p/1080p, and Lite costs 2 at 720p and 4 at 1080p. Higgsfield says Lite costs about one-third as much as Standard and supports 4–30 s clips, up to 10 reference images, and 720p or 1080p output. — [Oakgen](https://oakgen.ai/blog/higgsfield-genjutsu-pricing), [Higgsfield blog: Genjutsu](https://higgsfield.ai/blog/higgsfield-genjutsu) (snippet). Developer API price: Motion Transfer $0.1540/$0.3446/$0.8346 per video second at 480p/720p/1080p. — [open.higgsfield.ai](https://open.higgsfield.ai/models/higgsfield/genjutsu/motion-transfer/v1.0/playground) (snippet)
- Other models (context): Veo 3.1 about 40 credits per 4 s, Veo 3.1 Fast about 16; Gen-4.5 12 credits/s; MAGI-2 2.5 credits/s at 1080p. — [pricing roundup snippets](https://www.zolyp.com/blog/higgsfield-pricing) (snippet, unverified)
- **Unlimited:** Higgsfield says unlimited access is for personal human use, with no automation, scripting, credential sharing or reselling. Its Terms (section 10.6, as quoted by secondary sites) tie unlimited use to fair-use limits that are not quantified, and put unlimited models on a separate queue with no speed or capacity guarantee. — [Higgsfield: All Unlimited explained](https://higgsfield.ai/blog/higgsfield-all-unlimited-explained), [Aliteq](https://aliteq.com/higgsfield-unlimited-explained), [SaaSCRMReview](https://saascrmreview.com/higgsfield-unlimited/) (snippet)
  - Conflicting scope: Aliteq (14 Dec 2026) says only the Scale business plan gets unlimited Seedance 2.5, at 720p with clips up to 25 s, for a 30-day window on yearly billing. Higgsfield's 7-day bonus post lists Seedance 2.5 across several plans for 7 days. OpenArt says Scale gets 7 days and individual plans don't get it. — [Aliteq](https://aliteq.com/higgsfield-unlimited-explained), [Higgsfield 7-day bonus](https://higgsfield.ai/blog/higgsfield-7-day-unlimited-bonus), [OpenArt](https://openart.ai/blog/higgsfield-ai-pricing-guide/) (snippet)

### Inferences
- Unlimited windows are 7–30 days and capped at 720p, so they suit the draft and iteration phase. Do the bulk of the exploring inside one window, then spend paid credits on 1080p finals.
- Credits per month are small next to an episode's needs (see section 7). The episode will span several months of a plan or need the 6K/9K tier.

### Gaps
- No official rate table was readable. The Kling 4.5 numbers conflict internally (45/112.5 per 45 s versus 4/15 per second).
- No Higgsfield credit rate found for Higgsfield Isekai, Seedance 2.5 Flash, Seedance 4K, or Happy Wan per second.
- Whether unused credits roll over was not found.

## 2. Higgsfield Isekai and Genjutsu: what they are

### Takeaway
Neither is a general text-to-anime episode model. Isekai redraws people from photos into short anime or cartoon scenes using ready-made scene templates (a "gift" product). Genjutsu is video-to-video: it remixes or restyles existing footage, including a restyle variant whose default is "Cel-Shaded CG Anime". Both are Higgsfield-branded, but I found nothing on what base model they run on.

### Cited Findings
- Isekai "redraws the people in the photos as chosen anime characters". You pick a ready-made scene and supply a photo per character, or upload your own reference animation video of 4–30 s. With your own reference video you can use up to 10 images of people and locations combined per generation. It is marketed for birthday and anniversary "gifts". — [note.com D-aerial (Dec 2026)](https://note.com/d_aerial/n/n7b1932f56005?hl=en), [note.com UM Creative Lab, marked "Official Information, Untested"](https://note.com/edit_ai_lab/n/n7da40ee7ef6e?hl=en), [Clipie](https://www.clipie.ai/blog/meet-higgsfield-isekai) (snippet)
- Genjutsu remixes a video with your own characters, products or clothes. Variants are motion-transfer, object-swap, and restyle, with restyle defaulting to "Cel-Shaded CG Anime". Reference-image limits conflict: 30 in one source, 1–8 for motion transfer in a GitHub integration. — [GitHub PR](https://github.com/COG-GTM/higgsfield-app-templates/pull/3), [open.higgsfield.ai](https://open.higgsfield.ai/models/higgsfield/genjutsu/motion-transfer/v1.0/playground) (snippet)
- Genjutsu style swap can turn anime-style clips into live action or the reverse. — [Higgsfield blog: Genjutsu](https://higgsfield.ai/blog/higgsfield-genjutsu) (snippet)

### Inferences
- For an original novel with non-human characters (the small dragon), Isekai's photo-of-a-person template flow is a poor fit. Genjutsu is useful as a final "make it look like one anime style" pass over clips from Kling, Seedance or Wan, which could help the style consistency the user complained about.
- The default "Cel-Shaded CG Anime" look is 3D-ish cel shading, not hand-drawn 2D, so it may not match the gritty hand-drawn style the user wants.

### Gaps
- No official Higgsfield page for Isekai was found. Its style options, credit cost and underlying model are unknown.
- The underlying base models of Isekai and Genjutsu are unknown. Higgsfield may fine-tune a third-party (possibly Chinese-origin) model, which matters for the employer's policy.

## 3. Studios, Agentic, Popcorn, Soul ID: storyboard and character consistency

### Takeaway
Higgsfield's own anime-series workflow is: design characters as images (Soul 2.0), lock identity with Soul ID (20+ consistent reference portraits), build connected shot sequences in Popcorn, animate multi-shot scenes in Cinema Studio 4.0 (up to 30 s per generation, up to 50 references), and restyle with Genjutsu. The agentic "Supercomputer" workspace plans the steps and routes them to tools from a chat. Higgsfield's own example is a 5-minute episode built from about 30 shots, so an episode is still assembled by hand from many clips.

### Cited Findings
- Anime guide: create anime reference images with Soul 2.0, animate in Cinema Studio 4.0, or restyle existing footage into anime with Genjutsu. Characters can be saved for reuse across a series. — [Higgsfield: How to make an anime series with AI](https://higgsfield.ai/blog/how-to-make-anime-series-with-ai) (snippet)
- A guide maps a 30-shot workflow for a five-minute episode using Soul 2.0, Cinema Studio 4.0 and Genjutsu. — [RuntimeWire](https://runtimewire.com/article/higgsfield-anime-series-soul-cinema-studio-genjutsu) (snippet, headline: "Higgsfield pitches a five-minute anime episode made from roughly 30 AI shots")
- Soul ID: for an invented or stylized character, create the portrait set first, then train Soul ID on it. The minimum is 20+ consistent reference portraits, and identity carries across multiple video models. — [Higgsfield: keep characters consistent](https://higgsfield.ai/blog/keep-characters-consistent-ai-animated-series), [Soul ID post](https://higgsfield.ai/blog/sould-id-best-character-consistency) (snippet, vendor claims)
- Popcorn handles storyboards and image sequences with "frame-by-frame visual memory". A Japanese guide's pipeline: train Soul ID once, use a clean location reference, generate shots with Seedance, and run connected multi-shot sequences in Popcorn. — [Higgsfield Popcorn post](https://higgsfield.ai/blog/how-to-keep-ai-persona-consistent-higgsfield-popcorn), [JA guide](https://higgsfield.ai/ja/blog/consistent-characters-locations) (snippet)
- Cinema Studio 4.0 makes 30-second multi-shot scenes from up to 50 references, double version 3.5's 15 s. One review claims 1 minute in native 4K, which is unconfirmed. It sits inside "Higgsfield Supercomputer", an agent workspace where you describe the project in natural language and it plans and routes steps. — [PR Newswire](https://www.prnewswire.com/news-releases/higgsfield-cinema-studio-4-0-gives-ai-filmmakers-more-control-over-every-scene-302921818.html), [Vibepaper](https://vibepaper.io/articles/higgsfield-cinema-studio-4-director-guide) (snippet)
- For narrated long-form, Higgsfield points to its Explainer tool (up to 10 minutes). A claim that it auto-generates cohesive videos "well past 10 minutes" reads as promotional. — [Higgsfield long video generator](https://higgsfield.ai/ai-long-video-generator), [AINewsRound](https://ainewsround.com/blog/higgsfield-takes-ai-video-from-1-minute-to-over-10) (snippet)

### Inferences
- A 20-minute episode at Higgsfield's own ratio (30 shots per 5 minutes) is about **120 shots**, or more for action scenes with fast cuts.
- Soul ID is designed around faces and personas. Whether it works for a non-human dragon character is untested. A fallback is a fixed set of reference images used with the Reference mode of Kling or Happy Wan.

### Gaps
- No source showed Soul ID or Popcorn tested on stylized 2D anime or on non-human characters.
- What exactly the "Studios", "Agentic" and "MCP" tabs in the user's screenshot contain was not confirmed beyond the Supercomputer description.

## 4. Audio: voice, lip sync, sound effects, music

### Takeaway
Higgsfield has text-to-speech (preset voices plus voice cloning), voice change, translation with lip sync, and a Lipsync Studio. Several video models generate native sound or effects with the clip. I found no music generator, so music needs an outside tool.

### Cited Findings
- Higgsfield Audio offers 21 voice presets, voice change in any of your videos, and translation with lip sync in 10 languages. — [Higgsfield on X](https://x.com/higgsfield/status/2028918594621587868) (snippet)
- A third-party guide says the tab offers TTS, voice change, translation into 18 languages, and voice cloning from a short consented sample. Lip sync lives in Lipsync Studio under Video. "Higgsfield Intone" gives a character a consistent voice with lip sync. — [AdTestBench](https://adtestbench.com/guides/higgsfield-lipsync/) (snippet)
- Native audio with video: Cinema Studio 4.0, Seedance 2.5, Kling 4.0, WAN 3.0 and Veo 3.1. For dedicated foley, Higgsfield suggests outside tools such as ElevenLabs Video-to-Sound or Stable Audio. — [Higgsfield geo blog](https://geo.higgsfield.ai/blog/what-tool-generate-realistic-foley-sound-effects-ai-video) (snippet)
- No Higgsfield music generator was found. — same search

### Inferences
- Plan on a separate music source and on doing the final sound mix in an outside editor (for example DaVinci Resolve).

### Gaps
- No credit costs found for Audio, Lipsync Studio or Intone. Lip-sync quality on 2D anime faces or a dragon's mouth is unknown.

## 5. Moderation: what gets flagged

### Takeaway
There are two filter layers: Higgsfield's own, on the prompt and on uploaded reference images, plus each model provider's filter (Kling, Wan, Seedance and others), and Higgsfield can't see or override the provider's. False positives are common. Named or recognizable copyrighted IP in the prompt or reference image triggers IP blocks, and Seedance runs its own extra IP check. Credits are refunded automatically for most blocked generations.

### Cited Findings
- Safety filters run "during prompt processing and during image upload or reference input". Providers (Nano Banana, Seedream, Kling, Sora 2, MiniMax, Wan, Veo) have their own independent systems on top. Higgsfield "doesn't have access to the internal moderation rules of external model providers". Commonly flagged safe content includes swimwear, athletic content, medical imagery, certain reference images and ambiguous wording. The fix is to reword, change the reference image, or switch models. Higgsfield can't override a classifier but returns credits for confirmed false positives, automatically for almost all models. — [Higgsfield help: content flagged as NSFW](https://higgsfield.ai/creator-hub/help-center/troubleshooting/content-flagged-as-nsfw.md), [Higgsfield enterprise help](https://higgsfield-enterprise-help.higgsfield.app/docs/troubleshooting-safety) (snippet)
- IP blocks: prompts or reference images that name or depict recognizable copyrighted characters, brands or licensed IP are blocked. "Reference images can trigger an IP block on their own" even without names in the prompt. Some models, "such as Seedance", run their own IP check that Higgsfield can't override. The advice is to describe the visual characteristics instead of naming the franchise. — [Higgsfield help: blocked for copyright or IP](https://higgsfield.ai/creator-hub/help-center/troubleshooting/my-generation-blocked-for-copyright-or-ip) (snippet)
- The Terms forbid circumventing or bypassing any content filter. — [Aliteq](https://aliteq.com/higgsfield-copyright-blocked), [AIDealsPro](https://aidealspro.com/higgsfield-this-content-violates-our-guidelines/) (snippet)

### Inferences
- The user's repeated "Content was flagged by the safety system" errors most likely came from (a) the **Chainsaw Man reference image** (recognizable licensed IP, which can block on its own), and/or (b) the **Seedance IP check**, and/or (c) the violent wording ("hawk dives at", "blasts off the edge", "impact frame", "young" creature attacked by a predator). Removing the copyrighted reference image and describing the style in words is the first fix. If it still fails, switch models, since each provider's thresholds differ.
- Words implying a *young* creature in danger may trip child-safety heuristics. This is not confirmed by any source; it is a hypothesis worth testing by swapping "young/baby" for "small".

### Gaps
- No documentation found on how "young" or minor-coded words or creature violence are handled. No list of blocked franchise names.

## 6. Commercial use rights, and who makes the models (origin)

### Takeaway
The user owns outputs and may use them commercially on any plan (Terms section 4.4). Free-plan videos carry a watermark. Indemnification against IP claims is Enterprise-only, and outputs may be used for training unless on Enterprise. Higgsfield itself is a US company in San Francisco, but its main video models for this task (Kling, Seedance, Happy Wan/Wan) come from Chinese companies.

### Cited Findings
- "You own your outputs." Terms section 4.4: the company does not claim ownership of inputs or outputs and doesn't tie commercial use to a plan, and there is no separate commercial license to buy. Free plans have embedded watermarks, and paid plans download without them. The user grants Higgsfield a non-exclusive, worldwide, royalty-free license to operate the service. Outputs aren't guaranteed exclusive, and IP indemnification is Enterprise-only. Training use applies unless you're on an Enterprise agreement. A Terms update happened around July/August 2026. — [Higgsfield help: who owns my generations](https://higgsfield.ai/creator-hub/help-center/account-and-privacy/who-owns-my-generations-and-can-i-use-them-commercially), [Higgsfield Terms update](https://higgsfield.ai/blog/terms-of-use-privacy-policy-update), [Artlist comparison](https://artlist.io/blog/artlist-vs-higgsfield-comparison/), [MindStudio on ToS backlash](https://mindstudio.ai/blog/higgsfield-terms-of-service-backlash) (snippet)
- Higgsfield: headquartered at 535 Mission St, San Francisco, and founded in 2023 by Alex Mashrabov (ex-Snap AI head) and CTO Yerzat Dulat. Funding: $8M seed (2024, Menlo), $80M Series A extension at $1.3B valuation (Jan 2026), and $400M Series B at $5.4B led by DST Global (Aug 2026). — [TechCrunch](https://techcrunch.com/2026/01/15/ai-video-startup-higgsfield-founded-by-ex-snap-exec-lands-1.3b-valuation/), [SiliconANGLE](https://siliconangle.com/2026/08/17/higgsfield-raises-400m-at-5-4-billion-valuation-to-scale-video-and-image-generation-platform/), [CB Insights](https://www.cbinsights.com/company/higgsfield-agents) (snippet)
- Happy Wan is Alibaba's model. — [Let's Data Science](https://letsdatascience.com/news/alibaba-launches-happywan-video-model-with-45-second-single-0b8f9e8a) (snippet)
- Seedance is sold on ByteDance's Dreamina/CapCut platform. — [Dreamina Seedance 2.5 pricing](https://dreamina.capcut.com/seedance/seedance-2-5-pricing-2026) (snippet)

### Inferences
- Kling is made by Kuaishou (China) and Seedance by ByteDance (China). This is widely known background, not directly quoted in a snippet this session; the Dreamina/CapCut link supports ByteDance for Seedance. Wan and Happy Wan are Alibaba (China).
- **Policy implication:** Higgsfield is a US wrapper, but nearly every model the user listed for this task is Chinese-origin. Using Higgsfield on a work device would very likely conflict with the employer's ban, depending on whether the policy covers the vendor or the model. The user should use a personal device. Non-Chinese options on Higgsfield include Veo 3.1 (Google), Sora 2 (OpenAI) and Gen-4.5 (Runway), but they cost more per second.
- For a published webnovel adaptation (the user's own original IP), commercial use is fine on a paid plan. The bigger risk is accidental IP resemblance if a copyrighted style reference such as Chainsaw Man is used, since there is no indemnity below Enterprise.

### Gaps
- Origin of Higgsfield's in-house models (Soul, Isekai, Genjutsu, Cinema Studio) was not found; they may be built on third-party bases.
- The full Terms text was not readable.

## 7. Estimate: ~20 minutes of final footage at 3–5 attempts per shot

### Takeaway
About **32,000–60,000 credits (roughly $1,400–$2,900)** with a draft-then-final workflow on Kling 4.5. Rendering every attempt at 1080p raises that to about 54,000–96,000 credits ($2,300–$4,700). At Ultra's 3,000 credits a month, even the low end is about 11 months of credits, so a full episode needs the 6K/9K tiers, top-ups, or heavy use of unlimited windows. Audio, music, keyframe images and editing come on top.

### Cited Findings (inputs used)
- Kling 4.5: 4 credits/s 480p draft, 15 credits/s 1080p. — [Higgsfield blog](https://higgsfield.ai/blog/kling-4-5-on-higgsfield) (snippet; see the conflict in section 1)
- Seedance 2.5: 7 credits/s 720p, 16 credits/s 1080p. — [Higgsfield Seedance 2.5 pricing](https://higgsfield.ai/blog/seedance-2-5-pricing-2026) (snippet)
- Genjutsu Lite: 4 credits/s at 1080p. — [Oakgen](https://oakgen.ai/blog/higgsfield-genjutsu-pricing) (snippet)
- $/credit: about $0.049 (Plus list), $0.043 (Ultra list), $0.042 (6K/9K). — [Wireflow](https://www.wireflow.ai/blog/higgsfield-ai-pricing) (snippet). Ultra promo $79/3,000 ≈ $0.026 (user screenshot, first month only).

### Inferences (my arithmetic, 20 min = 1,200 s of final footage, about 120–150 shots)
| Workflow | Credits | At $0.043 (Ultra) | At $0.049 (Plus) |
|---|---|---|---|
| Kling 4.5: 3–5 drafts at 480p (4/s) + 1–2 finals at 1080p (15/s) | 14,400–24,000 + 18,000–36,000 = **32,400–60,000** | $1,390–$2,580 | $1,590–$2,940 |
| Kling 4.5: every attempt at 1080p, 3–5× | 54,000–90,000 | $2,320–$3,870 | $2,650–$4,410 |
| Seedance 2.5 at 720p, 3–5× | 25,200–42,000 | $1,080–$1,810 | $1,230–$2,060 |
| Seedance 2.5 at 1080p, 3–5× | 57,600–96,000 | $2,480–$4,130 | $2,820–$4,700 |
| Optional Genjutsu Lite 1080p style pass, 1–2× | +4,800–9,600 | +$210–$410 | +$235–$470 |

- If the Kling figure of 45/112.5 credits per 45 s is right instead (about 1 and 2.5 credits/s), the Kling rows fall by roughly 4–6×, to about 8,000–15,000 credits ($350–$650). The in-app price on the generate button settles which is true. The user's screenshot showing 10 credits for a generation suggests the lower rates or a launch discount.
- An unlimited window (720p only, 7–30 days, slow queue) could absorb most of the draft attempts at zero marginal cost, leaving only the 1080p finals at about 18,000–36,000 credits. Batch the iteration work into that window.
- Practical time cost: 120–150 shots × 3–5 attempts is about 400–750 generations, plus character sheets, editing, voice, music and mixing. That is weeks of work for one person, not one prompt.
- A realistic first step: make a 1–2 minute pilot scene to measure the real credits per usable second before buying a big tier.

### Gaps
- Real attempt counts for anime action (likely above 5 for complex fights) are unknown.
- Costs of images (Soul 2.0 keyframes, Soul ID training), audio and lip sync were not found.
- Whether 6K/9K tier pricing has the same promo discounts as Plus and Ultra.
