# Rules, risks and alternative tools for publishing an AI-generated anime episode of an original webnovel (as of Dec 2026)

Source note: every WebFetch attempt failed (support.google.com and artificialintelligenceact.eu are blocked by this session's network; royalroad.com returned 403). **All findings below are from search-result snippets/summaries only, not full pages I read.** Treat exact wording as unverified until checked on the primary page.

## 1. Copyright/IP: style references from existing anime, naming studios/shows in prompts, anime-style disputes

### Takeaway
A *style* alone is generally not protected (Japan's Agency for Cultural Affairs says style is an "idea"), but using actual frames from Chainsaw Man/Frieren as image references, or naming shows/studios, raises the chance of outputs that reproduce protected characters/scenes, and Japanese rights holders (CODA, incl. Shueisha and Aniplex) are actively complaining about AI tools. Safe practice: describe the look in generic words, use your own (or licensed) reference images, never reproduce existing characters, and don't put show/studio names in prompts or titles.

### Cited Findings
- Japan's Agency for Cultural Affairs position (2024 "General Understanding on AI and Copyright"): style or art style is an "idea" and ideas are not protected; if AI only imitates a style without reproducing scenes or stories, "it seems difficult to raise copyright issues" (snippet) — [Asia Economy, Apr 2025](https://www.asiae.co.kr/en/article/2025040209072774447); [Chambers AI & IP 2026 Japan](https://chambers.com/practice-guides/guides/ai-intellectual-property-2026/japan/law-and-practice)
- The guidance is "not legally binding, nor should it be considered as a definite legal assessment" (snippet) — [Agency for Cultural Affairs](https://www.bunka.go.jp/english/policy/copyright/)
- Infringement analysis turns on similarity plus "reliance"; reliance may be presumed if the AI learned from the work, even if the user didn't know (snippet) — [WIPO/Ueno slides](https://www.wipo.int/documents/d/office-japan/docs-en-tatsuhiro-ueno_general-understanding-on-ai-and-copyright-in-japan_set.pdf); [IBA on Article 30-4](https://www.ibanet.org/Japans-AI-training-exception)
- Nov 2025: Japan's CODA (members include Studio Ghibli, Square Enix, Bandai Namco, Aniplex, Kadokawa, Shueisha) asked OpenAI to stop using members' content to train Sora 2, rejected opt-out, and said Japanese law in principle requires prior permission (snippet) — [PC Gamer](https://www.pcgamer.com/software/ai/square-enix-bandai-and-other-japanese-studios-demand-openai-stop-using-their-content-without-permission-drop-a-not-too-subtle-hint-about-legal-trouble-if-it-doesnt); [Pocket Gamer.biz](https://www.pocketgamer.biz/japans-coda-urges-openai-to-stop-using-member-content-to-train-models-like-sora-2); [Hypebeast](https://hypebeast.com/2025/11/openai-sora-2-faces-coda-challenge-from-studio-ghibli-square-enix)
- Reports said Sora 2 produced outputs closely resembling Ghibli/Bandai Namco material incl. Dragon Ball scenes/characters; a Japanese minister said copyright compliance should be maintained in AI development (snippet) — [Notebookcheck](https://www.notebookcheck.net/Japanese-entertainment-giants-accuse-OpenAI-s-Sora-2-of-copyright-infringement-citing-unauthorized-use-of-IP-as-training-data.1155102.0.html); [GamesRadar](https://www.gamesradar.com/entertainment/animation-movies/japanese-content-trade-group-whose-membership-includes-studio-ghibli-calls-for-its-work-to-stop-being-used-to-train-ai-without-permission)
- Disney and NBCUniversal sued Midjourney (June 2025) alleging its image and video tools reproduced characters; Jan 2026 the studio suits were merged in California federal court; the same plaintiffs also sued China's MiniMax (Hailuo) on Sept 16 [2025]. No ruling/settlement found (snippet) — [Bloomberg Law](https://news.bloomberglaw.com/esg/disneys-output-focus-puts-fresh-spin-on-ai-copyright-litigation); [DeepLearning.AI The Batch](https://www.deeplearning.ai/the-batch/disney-and-universal-sue-midjourney-alleging-the-image-generator-violates-their-intellectual-property-rights); [Law360 docket page](https://www.law360.com/cases/6849920dbaefe0fe54b77b08/articles)

### Inferences
- Uploading Chainsaw Man frames as a "style reference" means uploading copyrighted stills (Shueisha/MAPPA material) to a third-party service; the output is fine *if* it only shares a look, but image-to-video tools lean heavily on references and can copy composition/character design. Lowest-risk path: build your own reference sheet (your own dragon design, generated from text descriptions or drawn/commissioned), and keep a written prompt log showing the style was described generically.
- Putting "Chainsaw Man", "MAPPA", "Ghibli" in a public title, description or tags invites takedowns/claims and confuses viewers about affiliation; keep names out of anything published.
- This is not legal advice; for monetised or commercial release, a lawyer check is sensible.

### Gaps
- No court ruling (US, EU or Japan) on "anime style" outputs found as of Dec 2026.
- No platform-specific rule found on uploading third-party frames as references (each tool's ToS would govern; not checked).

## 2. Platform rules for posting AI video (YouTube, TikTok, X, Webnovel/Royal Road) and EU AI Act Article 50

### Takeaway
YouTube and TikTok require labels for *realistic* AI content; an obviously animated anime episode is likely outside the mandatory label, but tools that embed C2PA metadata can trigger auto-labels anyway, and labelling is harmless. On YouTube the bigger money risk is the "inauthentic content" (mass-produced) policy, not AI per se. Royal Road bans AI-generated artwork for covers. EU AI Act Art. 50 applies from 2 Aug 2026; for evidently fictional/artistic deepfake-type content, disclosure is reduced to a non-intrusive notice that it is AI-generated.

### Cited Findings
- YouTube: creators must disclose "realistic content that is meaningfully altered or synthetically generated", at upload; YouTube may auto-label content made with its GenAI tools, with C2PA metadata, or detected as AI (snippet) — [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en)
- YouTube: disclosing AI content "won't limit a video's audience or impact its eligibility to earn money" (snippet of official page) — [YouTube Help](https://support.google.com/youtube/answer/14328491?hl=en)
- YouTube's "repetitious content" policy was renamed "inauthentic content" on 15 July 2025 and reportedly enforced harder in Jan 2026; it targets mass-produced templated content, AI or not (third-party, snippet; no official 2026 announcement found) — [vidIQ](https://vidiq.com/blog/post/youtube-ai-monetization/); [AIR Media-Tech](https://air.io/en/youtube-glossary/what-is-youtubes-ai-content-disclosure-policy)
- Claimed YPP strike ladder for repeated non-disclosure (90-day suspension, then removal) is from a third-party guide and NOT confirmed by official pages — [vidIQ](https://vidiq.com/blog/post/youtube-ai-monetization/)
- TikTok: creators must label AI content showing realistic images, audio or video; TikTok may auto-label content made with its AI effects or uploaded with C2PA Content Credentials; late 2025 it added invisible watermarks (snippet) — [TikTok Support](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content); [TikTok Newsroom Nov 2025](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en)
- TikTok ads with realistic AI content reportedly need a visible disclosure (July 2026; marketing blog, unverified) — [Common Thread Co](https://commonthreadco.com/blogs/coachs-corner/tiktok-ai-ad-disclosure-rules-ecommerce-2026)
- Royal Road content guidelines: "No such exceptions are granted for AI-generated artwork" (covers) (snippet; page returned 403 to fetch) — [Royal Road KB 114](https://www.royalroad.com/support/knowledgebase/114)
- Royal Road text policy: AI-assisted / AI-generated tags and chapter warnings; policy posts date from 2023 (snippet) — [Royal Road blog 57](https://www.royalroad.com/blog/57); [blog 85](https://www.royalroad.com/blog/85/ai-update-writathoncomplete)
- Other web-novel platforms are tightening: Japan's Syosetsuka requires AI-usage disclosure from 1 Sept 2026; Korea's Ridibooks bans AI-created works in principle (snippet) — [Niche Gamer](https://nichegamer.com/largest-japanese-web-novel-platform-mandates-ai-usage-disclosure/); [Rest of World](https://restofworld.org/2026/china-ai-web-novels/)
- EU AI Act Art. 50(2) and (4) obligations apply from 2 Aug 2026; Code of Practice on Transparency of AI-Generated Content published 10 June 2026, judged adequate 9 July 2026; signing voluntary, obligations are not; optional EU icon in Annex I (snippet) — [European Commission](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content); [Orrick, Aug 2026](https://www.orrick.com/en/Insights/2026/08/EU-AI-Act-Transparency-OBLIGATIONS-for-AI-Generated-Content-Article-50)
- Art. 50(4): for deep fakes forming part of an "evidently artistic, creative, satirical, fictional or analogous work", the duty is limited to disclosing that content was generated/manipulated, in a manner that does not hamper display or enjoyment of the work (snippet) — [EU AI Act Service Desk, Art. 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50); [Stibbe](https://www.stibbe.com/publications-and-insights/deep-fakes-real-transparency-labelling-deep-fakes-and-ai-generated-public)
- Commission Art. 50 guidelines published (EUR-Lex C/2026/6005; 20 July 2026); the artistic carve-out reportedly does not extend to many marketing/advertising uses (snippet) — [EUR-Lex](https://eur-lex.europa.eu/eli/C/2026/6005); [Reed Smith](https://www.reedsmith.com/our-insights/blogs/viewpoints/102nfqg/always-read-the-label-eu-ai-transparency-rules-and-questions-that-remain-unanswe/)

### Inferences
- A "deep fake" under the Act resembles existing persons, objects, places or events and would falsely appear authentic; a stylised cartoon dragon and hawk likely is not one at all. Even so, a one-line credit ("Animated with AI tools") in description/end card costs nothing and covers YouTube, TikTok and Art. 50(4) in one go. If the episode is used as an *advert* for the novel, the advertising caveat makes the label more important.
- For Royal Road, don't use AI art as the novel's cover; using an AI trailer as off-site promotion isn't covered by the snippets found, so ask staff first.

### Gaps
- Webnovel (China Literature) author/promotion policy on AI art or video: not found.
- X (Twitter) synthetic media policy: not found in searches.
- Exact Art. 50 text and definition of "deep fake" (Art. 3(60)) not read directly; site blocked.

## 3. Can the person own/protect the AI-generated episode?

### Takeaway
In the US, prompts alone don't make you the author; only human contributions (your novel's story/characters, script, edits, arrangement, hand-made art, voice, music) are protectable. The novel and its characters stay fully yours.

### Cited Findings
- US Copyright Office Part 2 report (29 Jan 2025): "given current generally available technology, prompts alone do not provide sufficient human control" to make users authors; re-prompting is like "re-rolling the dice" (snippet) — [Copyright Office NewsNet 1060](https://copyright.gov/newsnet/2025/1060.html); [IPWatchdog](https://ipwatchdog.com/2025/01/29/part-two-copyright-office-ai-report-says-creative-prompting-doesnt-constitute-authorship/id=185455/)
- Protection can cover human-authored work perceptible in output, and creative selection/arrangement/modification; using AI as an assistive tool does not bar copyright in the larger work; case-by-case; no new legislation recommended (snippet) — [Copyright Alliance summary](https://copyrightalliance.org/ai-report-part-2-copyrightability/); [LoC Copyright blog](https://blogs.loc.gov/copyright/2025/02/inside-the-copyright-offices-report-copyright-and-artificial-intelligence-part-2-copyrightability/)

### Inferences
- Practical protection: own the script, storyboard, edit, sound, music and any self-drawn keyframes; keep project files and prompt logs as evidence of human contribution. Raw AI clips can be reused by others in the US.

### Gaps
- EU position on AI-output copyright (originality = "author's own intellectual creation") not researched in this pass; no 2026 EU case found.

## 4. Alternatives to Higgsfield for anime video (origin, strengths, pricing)

### Takeaway
Higgsfield is a US (San Francisco) aggregator that resells several models, including Chinese ones (Kling etc.). For non-Chinese options: Google Veo via Flow (US), Runway (US), Midjourney video (US); Luma and Pika are US too (not confirmed in sources here). Sora is gone (app/API discontinued, announced Mar 2026). The strongest anime/video models in rankings are mostly Chinese (Kling/Kuaishou, Seedance/ByteDance, Hailuo/MiniMax, Vidu/Shengshu, PixVerse).

### Cited Findings
- Higgsfield: founded 2023 by ex-Snap GenAI lead Alex Mashrabov, HQ San Francisco; multi-model platform aggregating models from several providers; $1.3B valuation Jan 2026 (snippet) — [TechCrunch Jan 2026](https://techcrunch.com/2026/01/15/ai-video-startup-higgsfield-founded-by-ex-snap-exec-lands-1.3b-valuation/); [Wikipedia](https://en.wikipedia.org/wiki/Higgsfield_AI)
- OpenAI announced 24 March 2026 it is discontinuing the Sora app and API; Disney deal wound down (snippet) — [Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app); [Engadget](https://engadget.com/ai/openai-is-shutting-down-its-sora-video-generation-app-211023358.html)
- Chinese models hold 8 of top 10 spots in one ranking; HKU study: better visual quality than US rivals but weaker safeguards; Seedance 2.0 Pro (ByteDance) topped a 12-model ranking; Kling (Kuaishou) ~$500M annualised revenue; Hailuo (MiniMax) and Vidu (Shengshu) >$10M ARR (snippet) — [SCMP HKU study](https://scmp.com/tech/tech-trends/article/3372107/chinese-video-ai-models-beat-us-rivals-visual-quality-lag-safeguards-hku-study); [KrASIA](https://kr-asia.com/chinas-video-ai-startups-are-doing-what-llm-firms-havent-making-money); [Digit](https://www.digit.in/features/general/chinese-ai-video-generation-has-overtaken-the-us-heres-why-bytedance-and-kuaishou-are-winning.html)
- Kling v3 led a text-to-video leaderboard (June 2026); Veo 3.1 praised for temporal consistency and audio; Runway described as the most mature ecosystem/control (blog snippets) — [dev.to comparison](https://dev.to/tekmag/veo-31-vs-runway-gen-45-vs-kling-30-best-ai-video-generator-compared-2026-14bl); [llm-stats](https://llm-stats.com/leaderboards/best-ai-for-video-generation)
- Anime-specific ranking (by PixVerse, self-serving): PixVerse, Runway, Kling, Hailuo (image-to-anime consistency), Pika, Luma — [PixVerse blog](https://pixverse.ai/en/blog/best-ai-anime-video-generators-2026)
- Google Flow/Veo 3.1: free tier with 50 daily Flow credits; Google AI Pro $19.99/mo (credit count conflicts: 200 vs 1,000/mo across sources); Ultra 25,000 credits/mo, ~$249.99/mo (third-party); one blog claims Veo 3.1 Fast/Quality leave Flow on 5 Dec 2026 (unverified) (snippet) — [Google Flow](https://labs.google/flow); [Google One support](https://support.google.com/googleone/answer/16287445); [MindStudio](https://www.mindstudio.ai/blog/google-flow-pricing-credits-tiers-explained)
- Runway: free 125 one-time credits; Pro $28/user/mo billed annually with 2,250 credits/mo; Standard 625 credits ≈ 52 s of Gen-4.5 (review site) (snippet) — [Runway pricing](https://www.runwayml.com/pricing); [AIMultiple](https://aimultiple.com/ai-video-pricing)
- Midjourney: image-to-video; basic plan ~$8–10/mo (third-party, unverified); Midjourney is a defendant in the Disney/Universal suit — [pricemyai comparison](https://pricemyai.pages.dev/compare/google-veo-vs-runway/); [Bloomberg Law](https://news.bloomberglaw.com/esg/disneys-output-focus-puts-fresh-spin-on-ai-copyright-litigation)

### Inferences
- Higgsfield itself is US-origin, but which *model* runs underneath matters for the employer rule: choosing Kling/Seedance/Hailuo inside Higgsfield still sends data to Chinese-origin models. On a work device, stick to Veo (Flow), Runway, Midjourney (and probably Luma/Pika, unverified). Personal devices: Kling directly is the strongest value pick for anime motion per these rankings.
- No tool makes a full ~20-minute episode in one go; every option produces 5–15 s clips that have to be cut together, with consistent character references and separate voice/music. Pricing scales with seconds generated and retries.

### Gaps
- Luma, Pika origin/pricing and PixVerse origin (believed Beijing-based, not confirmed in these results) not sourced.
- Kling direct pricing not retrieved.
- No independent anime-specific benchmark found; rankings are blog/vendor-written.
