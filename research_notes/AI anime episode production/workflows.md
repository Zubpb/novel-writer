# How individuals produce long-form AI anime (2025-2026): workflows, results, limits

Method note: Web fetches to most sites were blocked by the session's network allowlist (screenweaver.ai, agihunt.info, animeaistudio.com, wikipedia.org, substack.com all failed DNS). Only github.com could be fetched. **Almost every finding below is from search-result snippets/summaries and is marked [snippet].** The one fully read source is marked [read]. Much of the material is vendor blogs selling an anime tool, so treat cost and time numbers as indicative.

## 1. Notable AI anime made by individuals or small teams (2025-2026)

### Takeaway
A handful of solo creators have finished 14-20+ minute AI anime episodes, taking roughly a month or about 75 hours per episode and spending hundreds to under $2,000. The best-known "AI anime", *Twins Hinahima*, was a studio production that its own producers said took about as much labour as normal TV anime, and fans largely panned it.

### Cited Findings
- **GHOSTLINE (solo, 14 min):** Reddit user MiraMusic "solo-created the first episode of GHOSTLINE, a 14-minute anime, handling script, animation, editing and audio with AI tools including Claude, Seedance and Grok Imagine. The whole process took about a month from idea to finished episode." Switching video models mid-production "caused the art style to visibly shift from scene to scene." [snippet, secondary aggregator; the original Reddit post was not verified] — [AGI Hunt](https://agihunt.info/en/p/1a2795f111f60b0e2a822117293)
- **Lost Garden (solo, multi-episode):** ScreenWeaver's blog says "Two episodes, 38 minutes of anime, one person. Episode 2 cost $1,850 and 75 hours." Episode one used "ScreenWeaver for the screenplay and storyboard and Imaginode for image and video generation." [snippet] — [ScreenWeaver: How I made a Japanese-style anime with AI](https://www.screenweaver.ai/blog/how-i-made-japanese-style-anime-with-ai); [Lost Garden: Best AI anime](https://www.lostgarden.world/en/best-ai-anime)
  - Conflicting figure: a different ScreenWeaver page summary gives "$1,852 and 75 hours for 21 finished minutes", "about 400 shots kept, around 2.4 generations per kept shot", about $88 per minute. [snippet] — [ScreenWeaver: AI film production cost](https://www.screenweaver.ai/blog/ai-film-production-cost)
  - Caveat: the creator runs the tool vendor, so these are promotional. A search for independent coverage of Lost Garden found none. [snippet]
- **Twins Hinahima (studio, Japan, released 28 March 2025):** Promoted as "95% AI". Rated 4.95/10 on MyAnimeList and 4.5/10 on IMDb per a search summary; AniList refused to list it. [snippet] — [ComicBook.com](https://comicbook.com/anime/news/ai-anime-kaka-creation-twins-hinahima-outrage/); [Anime Senpai](https://www.animesenpai.net/we-have-zero-interest-in-adding-ai-generated-anime-anilist-refuses-to-list-twins-hinahima-on-their-platform/); [BusinessMirror](https://businessmirror.com.ph/2025/04/12/anime-using-ai-gets-mixed-reactions-after-first-episode-release/)
  - Critics pointed to "inconsistencies and uncanny looks in some frames"; others said it "looks better than 3D CGI anime at least". [snippet] — [BusinessMirror](https://businessmirror.com.ph/2025/04/12/anime-using-ai-gets-mixed-reactions-after-first-episode-release/)
  - CBR argued the "95% AI" label isn't true because there was a lot of human involvement. [snippet] — [CBR](https://www.cbr.com/ai-anime-cringey-gimmick-artificial-intelligence/)
  - Producer interview (ITmedia): nearly 30,000 sequential character stills, over 100,000 with intermediate material, cut to 10,000-15,000 frames then finished with AI; "単純に物量でいえば作画アニメーションと大きく変わらない" (in raw volume, not much different from hand-drawn animation). Producer Iizuka said TV anime took the same labour as normal TV anime. AI "has no concept of time" and struggles with continuity, so they thinned 3DCG frame sequences fed to it; they switched from Unreal Engine to Unity because AI needed clean lines. Human animators did final touch-ups. [snippet] — [ITmedia アニメノミライ](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2); [AdverTimes](https://www.advertimes.com/?p=515782)
- **Tokyo University of the Arts graduate piece:** a student worked the script with ChatGPT and selected 89 of about 600 generated images for an AI anime (ratio ~15%). [snippet; 2024 article, outside the date range] — [ITmedia](https://www.itmedia.co.jp/news/article/2402/01/1240201154/2)
- **Runway AI Film Festival 2025:** Grand Prix "Total Pixel Space" (Jacob Adler, 9 min 28 s); Gold "JAILBIRD"; Silver "ONE". Coverage mentions "cyberpunk anime" among styles, but no winning anime entry or its toolchain was identified. [snippet] — [Tech Brew](https://www.techbrew.com/stories/2025/06/06/runway-ai-film-festival-2025); [Gigazine](https://wbgsv0a.gigazine.net/gsc_news/en/20250630-runway-ai-movie-festival-aiff-2025)
- **China "AI 漫剧" industry (short serialized AI comic-dramas):** industry articles put mid-tier AI manju at roughly 800-1,200 RMB per minute, lowest tier 350-500 RMB per minute, versus 2,000-5,000 RMB for traditional. Soochow Securities estimate: AI cuts per-minute cost from 2,000-5,000 RMB to 1,000-2,500 RMB. [snippet] — [woshipm](https://www.woshipm.com/ai/6287979.html); [Beijing News](https://m.bjnews.com.cn/detail/1769062834129084.html)
  - One solo creator made 20+ AI short dramas between March and November; one 40+ minute drama cost about 800 RMB (live-action style, not anime). [snippet] — [36Kr](https://eu.36kr.com/zh/p/4095734455845382)
  - A 60-episode x 2-minute AI drama was quoted at about 150,000 RMB for compute, rerolls ("抽卡") and rendering alone, excluding labour. [snippet] — [Tencent News](https://news.qq.com/rain/a/20260422A07P2Z00)
- **Japan, December 2025:** solo "ネタ動画" (gag video) festivals such as "#総制作費ワンコイン映画祭" and an "AIフェスティバル 2025" were reported; one team started with dance videos without story or voice as "anime TikToker" content. [snippet] — [ITmedia アニメノミライ](https://www.itmedia.co.jp/news/article/2506/05/1250605048/)
- **Higgsfield specifically:** no named anime episode made with Higgsfield was found. Higgsfield's anime page offers Kling 3.0 ("clean, dynamic action"), Seedance 2.0 ("coherent multi-shot anime sequences"), Sora 2, Veo 3.1 and Hailuo; "Popcorn" turns a script or scene list into a shot-by-shot storyboard. [snippet] — [Higgsfield AI Anime Video Generator](https://higgsfield.ai/ai-anime-video-generator); [Higgsfield Creator Hub](https://higgsfield.ai/blog/ai-animated-short-film-2026)

### Inferences
- The realistic solo benchmark is GHOSTLINE / Lost Garden: ~14-20 minutes per episode, a month of evenings or ~75 focused hours, low thousands of dollars at most.
- Public reception of "AI anime" is hostile on anime platforms (AniList refusal, low MAL score). A webnovel adaptation labelled as AI anime should expect that.

### Gaps
- No verified view counts for GHOSTLINE or Lost Garden.
- Couldn't read the original GHOSTLINE Reddit post or the full ScreenWeaver write-up (network blocked); the 38 min vs 21 min conflict for Lost Garden is unresolved.

## 2. The workflow, step by step, with tools

### Takeaway
Everyone builds an episode shot by shot, not from one prompt: script, then locked character sheets, then a storyboard/shot list, then stills, then image-to-video clips (often with start/end frames), then voice, music and editing. Consistency comes from reference sheets reused in every shot, plus a character LoRA/"Element" for long projects.

### Cited Findings
- Vendor consensus: "AI can make an anime episode today only shot by shot"; "the answer is still no for a reliable, continuity-safe 20-minute episode from a single prompt." Common pipeline: script, lock character sheets, board each shot, generate stills, animate, add voice, edit. [snippet] — [Anime AI Studio](https://www.animeaistudio.com/blog/can-ai-make-a-full-anime-episode); [SoulVid](https://www.soulvid.ai/blog/tutorials/can-ai-make-a-full-anime-episode/)
- **A full open pipeline on GitHub [read]:** `ai-anime-gtm` is a 10-step pipeline meant to run in Claude Code: genre research, story bible, character bible with "8 locked reference images" per character, 10-episode outline, per-episode "~200-word script, 8-shot storyboard", video generation "8–15 clips of 5–10 seconds, generated in batches of 5" (~60 min/episode), ElevenLabs voiceover, CapCut/剪映 edit into 60-90 s or 3-5 min episodes, thumbnails, then a 72-hour completion-rate check (≥30% to continue). Tools: Doubao, Claude, Seedance 2.0/Jimeng, GPT, ElevenLabs, CapCut, Canva. "Every shortcut here causes full retakes later." No dollar figures. — [GitHub: Pr-Derrick/ai-anime-gtm](https://github.com/Pr-Derrick/ai-anime-gtm)
- **Flova-based tutorial:** Kling 2.6 and Veo 3.1 for motion, ElevenLabs for voice. [snippet] — [My Living AI](https://www.mylivingai.com/the-ai-anime-workflow-nobody-is-talking-about-flova-ai-tutorial/)
- **Start/end frames:** design a clean 2D key frame and use it as the start frame, "since Kling 4.5 accepts a start frame but not a character sheet"; start+end frames suit transformations; Kling lets you bind up to three "Elements" present in the frame; frames should be similar "or the model may cut". [snippet] — [VidGuy](https://www.vidguy.ai/blog/how-to-make-ai-anime-with-kling-4-5); [PromptsRush](https://promptsrush.com/blog/how-to-keep-characters-consistent-in-kling-ai)
- **Character LoRA / custom model:** upload "10-20 clear images" from different angles to Kling's Custom Models, training "30-60 minutes" [snippet] — [aitwin.ninja](https://aitwin.ninja/consistent-ai-character-videos/). Another guide: train Soul ID (Higgsfield) or a LoRA on 20+ images, or generate a turnaround sheet with Nano Banana Pro or Flux Kontext [snippet] — [martini.art](https://martini.art/en/blog/how-to-build-consistent-ai-character). Flick recommends a LoRA on 50+ images for a full film, only worth it "at large shot counts" [snippet] — [Flick](https://flick.art/blog/img2img-consistent-character)
- **Separate identity from scene prompt:** store the character reference once; each shot prompt covers only action, camera, environment. [snippet] — [gen.pro](https://gen.pro/blog/consistent-ai-characters-across-videos)
- **Voice & lip sync:** Kling's built-in voice "mispronounces a lot" and degrades past ~10 s; ElevenLabs reads cleanly but the mouth doesn't match exactly. Alternative: still image into Kling Avatar or OmniHuman with an ElevenLabs/Fish Audio dialogue track. An older note says Kling lip sync only works on human characters. [snippet] — [Phosphene](https://phosphene.cc/blog/ai-anime-character-voice-design); [Tom's Guide](https://www.tomsguide.com/ai/ai-image-video/kling-just-added-lip-syncing-and-its-a-game-changer-for-ai-video)
- ScreenWeaver: one reference audio clip per character keeps voices identical; "most AI anime fails in the timing, not in the drawing", so retime motion in the edit. [snippet] — [ScreenWeaver](https://www.screenweaver.ai/blog/how-i-made-japanese-style-anime-with-ai)
- Editing: CapCut/剪映 named in the GitHub pipeline [read] — [GitHub](https://github.com/Pr-Derrick/ai-anime-gtm). No source found that compared DaVinci Resolve or Premiere for this.

### Inferences
- For the author's novel, a dragon MC is non-human, so lip-sync tools built for human faces may fail; narration or voice over non-talking shots is the safer route.
- Locking one video model for the whole episode matters (GHOSTLINE's style shift).

### Gaps
- No sourced info on upscaling tools (e.g. Topaz) or subtitle tooling for AI anime specifically.
- No sourced comparison of music/SFX tools (Suno, Udio, ElevenLabs SFX) used in these projects.

## 3. Ratios, hours and cost per finished minute

### Takeaway
Expect roughly 2.4-4 generations per usable shot (25-40% keep rate), about 3-4 hours of work per finished minute for an experienced solo creator, and anywhere from ~$25 to several hundred dollars per finished minute depending on how much you reroll.

### Cited Findings
- invideo: on a 3-minute animated episode, "164 clips were generated and 41 were used", a 25% selection rate; budget "approximately 3 generations per usable shot" and assume "30–40% of credits go to iteration". Documented AI shorts cost ~$750-$5,000 total, ~$315-$750 per finished minute; cheapest case a 3-minute episode by 2 people for ~$950. [snippet; vendor] — [invideo FAQ](https://invideo.io/faq/how-much-does-it-cost-to-make-an-ai-short-film-in-2025/); [invideo cost per minute](https://invideo.io/faq/how-much-does-ai-generated-animated-content-cost-per/)
- ScreenWeaver: Lost Garden ~2.4 generations per kept shot, ~$88/min; a six-minute solo short "about $140 in cash" for a month of subscriptions and "roughly 60 hours of your time". [snippet; vendor] — [ScreenWeaver](https://www.screenweaver.ai/blog/ai-film-production-cost)
- Elser AI claims $1.80 per minute, counting only the subscription and ignoring rerolls. [snippet; vendor] — [Elser AI](https://www.elser.ai/blog/the-math-behind-elser-ai-how-much-does-it-really-cost-to-make-an-anime)
- China AI manju: 350-1,200 RMB (~$50-$170) per minute at low/mid tier. [snippet] — [woshipm](https://www.woshipm.com/ai/6287979.html)
- Twins Hinahima: ~30,000 stills reduced to 10,000-15,000 frames. [snippet] — [ITmedia](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2)

### Inferences
- 75 hours / ~20 minutes (Lost Garden) ≈ 3.5-4 hours per finished minute; 60 hours / 6 minutes (ScreenWeaver estimate) = 10 hours per minute for a less practised creator. A first-timer should plan on the higher number. (My arithmetic.)
- Cost is driven by rerolls, not subscription price.

### Gaps
- No independent (non-vendor) audit of any of these numbers.

## 4. Biggest failure modes and workarounds

### Takeaway
Character drift across shots, style shifts between models, bad timing/motion, and long talking-head dialogue are the main breakages. Creators work around them by locking references and one model, re-rendering failed shots, keeping one character per shot, and leaning on narration and short shots.

### Cited Findings
- Drift is "the top failure" and post-processing can't fix it; re-render instead. [snippet] — [Kompozy](https://kompozy.io/how-to/how-an-ai-anime-is-created)
- When two characters morph into each other, split the shot; dialogue scenes expose drift because faces stay on screen longer. [snippet] — [scenema.ai](https://scenema.ai/articles/how-to-keep-character-consistency-in-ai-video); [Nereo](https://www.nereo.io/blog/seedance-2-0-character-consistency)
- A 2026 ByteDance/Rice benchmark found cross-shot consistency degrades as the distance between a character's appearances grows; regenerate only failed shots and review sequences back-to-back. [snippet; benchmark not read directly] — [LongStories](https://longstories.ai/blog/why-ai-characters-change-between-scenes)
- Style shift when switching video models mid-production (GHOSTLINE). [snippet] — [AGI Hunt](https://agihunt.info/en/p/1a2795f111f60b0e2a822117293)
- AI lacks a sense of time and struggles with continuity (Twins Hinahima producers). [snippet] — [ITmedia](https://www.itmedia.co.jp/news/article/2506/05/1250605048/2)
- Viewers flagged "inconsistencies and uncanny looks in some frames" even in a studio production. [snippet] — [BusinessMirror](https://businessmirror.com.ph/2025/04/12/anime-using-ai-gets-mixed-reactions-after-first-episode-release/)
- Motion comic route: for most motion comics "voiceover narration is simpler and looks fine"; tools such as Dreamina and LlamaGen animate still panels with camera pushes. [snippet; vendor] — [Elser AI comic-to-video](https://www.elser.ai/blog/ai-comic-to-video-workflow-in-2026-from-static-panels-to-motion-in-minutes); [Dreamina](https://dreamina.capcut.com/resource/motion-comics)

### Inferences
- First-person narration (which matches the novel's POV) over action shots avoids most lip-sync and dialogue-drift problems.

### Gaps
- No sourced data on hand errors specifically in anime-style video models in 2026.

## 5. Is a full 20-minute episode realistic for one person?

### Takeaway
Yes, but only just: two documented solo cases did 14-20+ minutes in about a month / 75 hours. Pipelines and guides favour starting with short episodes (1-5 minutes) and testing audience response before scaling.

### Cited Findings
- GHOSTLINE: 14 minutes, one person, about a month. [snippet] — [AGI Hunt](https://agihunt.info/en/p/1a2795f111f60b0e2a822117293)
- Lost Garden: ~75 hours per episode, one person. [snippet; vendor] — [ScreenWeaver](https://www.screenweaver.ai/blog/ai-film-production-cost)
- The GitHub pipeline targets 60-90 s or 3-5 min episodes and only scales to more episodes if a 72-hour completion rate ≥30%. [read] — [GitHub](https://github.com/Pr-Derrick/ai-anime-gtm)
- "No" to a continuity-safe 20-minute episode from one prompt. [snippet] — [Anime AI Studio](https://www.animeaistudio.com/blog/can-ai-make-a-full-anime-episode)

### Inferences
- Recommendation for the author: make a 1-3 minute opening/trailer for chapter 1 first, locking the dragon's character sheet, one video model and one voice. That tests the pipeline and cost before committing ~75+ hours to a full episode.

### Gaps
- No creator interview found that explicitly recommends "trailer first"; this recommendation is inferred from the short-episode pipelines and the effort numbers.
