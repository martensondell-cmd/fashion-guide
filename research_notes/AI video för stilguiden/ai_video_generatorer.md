# AI-videogeneratorer för realistiska modevideor (gratis/nästan gratis), läge december 2026

Researched 2026-12-12. Most numbers come from third-party aggregators, because vendor pricing pages often could not be fetched or were truncated. Aggregators frequently disagree. Each disagreement is flagged where it occurs. **Check vendor pages before relying on any limit.**

## 1. Hosted tools: free tiers, limits, reference images, rights, API

### Takeaway
As of Dec 2026, recurring free video generation exists in four places:
- Google (Vids: 6 Gemini Omni clips/month; AI Studio Veo, rate-limited). Note that the Gemini app itself appears to have no video for no-plan users.
- Kling: daily credits, watermarked, personal use only.
- Hailuo/MiniMax: watermarked daily clips.
- Pika and PixVerse: small daily or weekly credits.

OpenAI Sora is gone: the app was discontinued and the API shut down. No free tier offers an API. The cheapest paid APIs are Veo 3.1 Lite at about $0.05–0.08/s, LTX-2.3 Fast at $0.06/s, and Gemini Omni Flash at about $0.10/s.

### Cited Findings
**Google (Veo / Gemini Omni / Vids / AI Studio)**
- Google Vids gives personal (free) Google accounts **6 AI video clip or avatar generations per month combined**. It uses Gemini Omni 1.1 Flash, generates at 1080p, and adds an invisible SynthID watermark. Source dated 2026-09-24; it gives no region list (EU availability unverified) — [TechRepublic](https://www.techrepublic.com/article/news-google-vids-free-ai-video-generation-limits/)
- Gemini Omni works with text, images and existing video as input. A free promo offered up to 10 videos for non-subscribers from July 30 to Aug 11, 2026. That promo has **ended** — [Android Authority](https://androidauthority.com/free-gemini-omni-videos-3695658)
- Gemini Apps help center: video generation is checked for Google AI Plus, Pro and Ultra. The no-plan column appears unchecked. Video is a "High" usage prompt type. In the EU/EEA, a Google AI plan requires age 18 or older — [Google Gemini Help](https://support.google.com/gemini/answer/16275805)
- HeyGen's roundup (updated 2026-12-02) says Veo 3 in **AI Studio** is rate-limited rather than credit-based, watermark-free at 1080p, with built-in audio, at 60–90 s per clip at peak — [HeyGen blog](https://www.heygen.com/en-in/blog/free-ai-video-generators). Swfte (2026-05-06) instead says "Veo 3 Free: 3 videos per 24 h, up to 8 s, 1080p, no watermark, commercial rights" — [Swfte](https://www.swfte.com/blog/best-free-ai-video-generators-2026). These are third-party claims. I could not confirm them against Google's own documentation.
- Gemini API pricing page: Gemini Omni Flash (`gemini-omni-1.1-flash`) costs about **$0.10 per second of 720p video**. Its free tier is listed as "Not available" — [Google AI pricing](https://ai.google.dev/pricing?authuser=4) (stored copy from 2026-10-27)
- Veo 3.1 API per-second prices, citing Google's pricing page as read on 2026-10-13 — [BenchLM](https://benchlm.ai/md/media-pricing/veo.md):

  | Model | 720p | 1080p | 4K |
  |---|---|---|---|
  | Veo 3.1 | $0.40/s | $0.40/s | $0.60/s |
  | Veo 3.1 Fast | $0.10/s | $0.12/s | $0.30/s |
  | Veo 3.1 Lite | $0.05/s | $0.08/s | — |

- Veo 3.1 clip lengths are 4, 6 or 8 s at 24 fps, up to 4K. Google AI Pro costs $19.99/month and includes video generation. Gemini Omni Flash clips are 8 s (extendable) at 1080p — [Tech Insider](https://tech-insider.org/best-ai-video-generator-2026/) (modified 2026-10-11)
- Veo 3.1 reference and editing features ([Google Developers Blog](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-controls-in-the-gemini-api), 2025-10-15):
  - **"Ingredients to video" accepts up to 3 reference images** of a character, object or scene (`reference_images`). This is the closest fit for "several garments in one video".
  - First/last frame interpolation (`image`, `last_frame`).
  - Scene extension to "a minute or more".
  - Native audio.
  - Requires a paid API key.

**OpenAI Sora**
- OpenAI announced on 2026-03-24 that it would shut down the Sora app and APIs — [Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app?stream=top), [Neowin](https://www.neowin.net/news/openai-to-shut-down-sora-app-and-apis-as-it-shifts-focus-to-coding-ai/), [CBS News](https://www.cbsnews.com/news/sora-ai-openai-discontinues)
- Tech Insider gives the dates: app discontinued 2026-04-26, APIs shut down 2026-09-24. Last list price was $0.10/s (720p) to $0.70/s (1080p Pro) — [Tech Insider](https://tech-insider.org/best-ai-video-generator-2026/). I did not verify these dates against an OpenAI primary source.

**Kling (Kuaishou)**
- Current version is Kling 3.0, with Turbo and Omni variants. Clips are 10–15 s with native audio and multilingual lip-sync. Kling 4.0 Flash has been in limited access since Sept 2026. API is about $15.12/min (720p Standard, about $0.25/s) and about $20.16/min (1080p Pro) — [Tech Insider](https://tech-insider.org/best-ai-video-generator-2026/)
- AIReiter, 2026-07-08 — [AIReiter](https://aireiter.com/blog/kling-ai-free-tier-2026):
  - Free tier is **66 credits/day**, no rollover (reported as cut from 166).
  - A 5 s standard clip costs about 10–25 credits; a 10 s clip about 50.
  - Watermark on every free export.
  - **No commercial use on free.**
  - A "multi-elements" mode costs about 60 credits.
  - No free API. The smallest official API package costs $9.80.
  - Paid plans are about $6.99, $25.99 and $64.99 per month.
- Conflicting figures:
  - HeyGen says Kling 3.0 free is "66 standard generations per month at 720p" with a 660-credit monthly allowance — [HeyGen](https://www.heygen.com/en-in/blog/free-ai-video-generators).
  - Swfte says "6 videos/day, 5 s, 720p, watermark" — [Swfte](https://www.swfte.com/blog/best-free-ai-video-generators-2026).

**Other vendors** (Swfte, May 2026, unless noted — [Swfte](https://www.swfte.com/blog/best-free-ai-video-generators-2026))
- **Hailuo/MiniMax:**
  - Swfte: unlimited watermarked 5 s 720p clips, plus 5 clean 6 s clips/day; queues of 5–15 min; commercial rights granted.
  - HeyGen (Dec 2026) says only "3–5 watermarked generations/day" — [HeyGen](https://www.heygen.com/en-in/blog/free-ai-video-generators).
- **Pika:**
  - Swfte: 30 credits/week, about 5 clips of 4 s at 720p, small logo, commercial rights granted.
  - HeyGen says credits reset daily, about 3–5 clips/day.
- **Luma Dream Machine:**
  - Swfte: 30/month, 5 s, 720p, watermark.
  - HeyGen: 8 draft videos/month, watermarked. Supports first- and last-frame keyframes.
- **Runway Gen-4:** 125 one-time credits, no refresh (about 2–5 short clips), watermark. Swfte and HeyGen agree on this.
- **PixVerse:** 80 credits/day, 5 s = 30 credits (about 2–3/day). Clean at 540p or watermarked at 720p. Commercial terms not stated.
- **Genmo (Mochi 1):** 100 signup credits plus 10/week, 480p hosted, no watermark. Weights are Apache 2.0.
- **Seedance 2.0 (ByteDance):** free credits at launch, allowance may change — [HeyGen](https://www.heygen.com/en-in/blog/free-ai-video-generators)

### Inferences
- For **manual** free use, the most realistic options are Google Vids (6/month, 1080p, SynthID, image input) and Kling daily credits (watermark, personal use only, which fits private use).
- For an **automated daily run**, no free API exists. The cheapest is about 8 s × $0.05 ≈ **$0.40 per clip** (Veo 3.1 Lite 720p) or about $0.80 (Gemini Omni Flash).
- Veo 3.1's "ingredients" feature caps at 3 reference images. Outfits with more than 3 garments must be combined into one collage image first, or use first-frame image-to-video from a pre-composed outfit image.
- The cloud sandbox blocks most websites. Calling Google or Kling APIs from it will probably require an allowlist. Verify this.

### Gaps
- No primary-source free limits were found for Adobe Firefly video, Meta (Vibes/Movie Gen), Vidu, Higgsfield or Krea.
- Exact current Kling free limits conflict between sources (66/day versus 66/month).
- I did not verify whether Google Vids' free AI video is available in Sweden.
- The exact AI Studio Veo free quota is unconfirmed.
- Swfte's model versions (Kling 2.0, Pika 2.2, PixVerse 4) look outdated against Dec 2026.
- I found no SEK prices.

## 2. Open-weight models: hardware and free GPU options

### Takeaway
No modern open video model runs practically on CPU only. Every source assumes a GPU, with 8–24 GB VRAM at minimum and often 10–25 min per 5 s clip on consumer cards. Free GPU options:
- HF ZeroGPU: a 48 GB slice, but only 5 min/day.
- Kaggle: T4/P100, about 30 h/week.
- Colab free: T4, unquantified.

Wan 2.2 5B (TI2V) or LTX-2.x on Kaggle are the most plausible free self-hosted route, but they are slow and not suited to a no-GPU sandbox.

### Cited Findings
**Wan** ([dev.to GPU guide](https://dev.to/jovan_chan_9500711396d4e6/wan-21-22-and-27-for-local-ai-video-generation-which-gpu-can-actually-run-it-2026-guide-12ka), June 2026)
- **Wan 2.1 14B:** about 54–65 GB VRAM at full precision.
- **Wan 2.1 1.3B:** 8.19 GB, about 4–6 min per 480p clip on an RTX 4060.
- **Wan 2.2 5B:** "runs cleanly at 480p on any 12 GB card", and 720p/24fps on an RTX 4090.
- **Wan 2.2 14B with GGUF + CPU offload:**
  - About 6–8 GB VRAM at 480p.
  - 18–22 min per 5 s 480p clip on an RTX 4070.
  - About 5 min on an RTX 4090.
  - Needs 32 GB system RAM or more.
- **Wan 2.7** (2026-04-22): 4K, up to 20 s, practical minimum 24 GB VRAM. The source is unclear about whether its weights are open.
- The Wan family is described as Apache 2.0.
- No CPU-only timings exist.

**LTX-2.x (Lightricks)** ([invideo](https://invideo.io/blog/ltx-ai-video-generator/), Aug 2026)
- LTX-2.3 22B (dev and 8-step distilled) is open weights under the LTX-2 Community License, which allows commercial use with conditions.
- It generates **native audio and video in one pass**, with image-to-video and up to 4K/50fps (Pro).
- About 10 s clips.
- API prices: Fast $0.06/s at 1080p; Pro $0.08/s.
- Lightricks claims it is 18× faster than Wan 2.2 (a vendor claim).
- LTX-2.5 repos exist on HF — [HF Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5). I did not check details.

**Mochi 1**
- Apache 2.0 weights, 480p hosted — [Swfte](https://www.swfte.com/blog/best-free-ai-video-generators-2026)

**HF ZeroGPU (official docs)** — [HF docs](https://huggingface.co/docs/hub/spaces-zerogpu.md)
- Hardware: half an RTX Pro 6000 Blackwell (48 GB) by default, or a full card (96 GB, 2× quota).
- Daily quota: unauthenticated 2 min, **free account 5 min**, PRO 40 min.
- Over-quota for PRO users costs $1 per 10 GPU-minutes.
- Free accounts older than 30 days can host 2 ZeroGPU Spaces. Gradio only. Default 60 s per call.

**Colab and Kaggle** ([gpuperhour](https://gpuperhour.com/blog/free-cloud-gpus-and-credits), 2026-09-21)
- **Colab free:** sessions of at most 12 h, no published quota, GPU usually T4.
- **Kaggle:** T4/P100, 12 h sessions, about 30 GPU h/week (user-reported).
- **Modal Starter:** $30/month of free compute.

### Inferences
- With 5 min/day, ZeroGPU covers roughly one to a few short clips per day from a large model on a 48 GB slice. That depends on whether a public Space for Wan/LTX is up.
- Calling a public Space from the sandbox needs HF to be reachable, since `huggingface.co` is likely allowed through pip/GitHub access. Verify this.
- Kaggle allows notebook automation through its API, but whether a fully automated daily video run is allowed under Kaggle's terms is unverified.

### Gaps
- No official Kaggle weekly hour figure.
- No CPU benchmarks for any current model.
- No HunyuanVideo 1.5, CogVideoX or SkyReels figures were collected (not searched due to budget).
- Colab's terms restrictions on generative or UI use beyond those noted were not read in the primary source.

## 3. Native music and audio

### Takeaway
Native audio is standard among the top models: Veo 3/3.1, Gemini Omni, Kling 3.0 and open LTX-2.x. Sora 2 had it but is discontinued. These models produce ambience, effects and speech. None of the sources describe them as reliable licensed background-music generators. Adding royalty-free music with ffmpeg remains the safest path.

### Cited Findings
- Native audio flags:
  - Veo 3.1: native audio with conversation and synced SFX — [Google Developers Blog](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-controls-in-the-gemini-api)
  - Gemini Omni Flash, Veo 3.1 and Kling 3.0: all flagged "Native audio: Yes", with Kling adding multilingual lip-sync — [Tech Insider](https://tech-insider.org/best-ai-video-generator-2026/)
  - LTX-2/2.3: audio and video generated jointly — [invideo](https://invideo.io/blog/ltx-ai-video-generator/)
  - Veo 3 via AI Studio free: built-in audio — [HeyGen](https://www.heygen.com/en-in/blog/free-ai-video-generators)
- Tech Insider's leaderboard (Artificial Analysis Elo, with audio, Sept 2026): Gemini Omni Flash 1,233; Kling 3.0 1080p Pro about 1,095; Veo 3.1 about 1,088 — [Tech Insider](https://tech-insider.org/best-ai-video-generator-2026/)

### Inferences
- Prompts can ask for "upbeat fashion-show music", but output quality and rights for generated music are not documented.
- Generating video without audio and adding music in a post-step is more controllable.

### Gaps
- No source assessed music quality specifically.
- Whether free tiers (Kling free, Vids) include audio is unclear.

## 4. Garment fidelity

### Takeaway
I found no independent benchmark of commercial general-purpose generators (Veo, Kling, Omni) on exact garment preservation. Academic virtual try-on work shows that even an open base model (VACE on Wan 2.1) "pastes" garments or loses detail without fine-tuning. Expect drift in pattern, text and fine detail.

### Cited Findings
- Findings from the Eevee paper (CVPR 2026 Findings) — [arXiv 2511.18957](https://arxiv.org/html/2511.18957v2):
  - Untuned VACE (Wan 2.1-based) tends to paste the garment onto the target region rather than do a real try-on. It sometimes produces solid white clothing or missing body parts.
  - Adding detailed garment images **without** fine-tuning changed little.
  - Only fine-tuning plus detail images gave the best scores.
- Specialized video try-on research is active: ChronoTailor, FashionChameleon, BooM-VVT, InstructVVT (2025–2026) — [arXiv 2506.05858](https://arxiv.org/pdf/2506.05858), [arXiv 2605.15824](https://arxiv.org/pdf/2605.15824), [arXiv 2609.04120](https://arxiv.org/pdf/2609.04120), [arXiv 2608.14070](https://arxiv.org/pdf/2608.14070)
- Veo 3.1 reference images are aimed at "consistent characters/objects", up to 3 images — [Google Developers Blog](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-controls-in-the-gemini-api)

### Inferences
- Image-to-video from a single pre-composed outfit image (first frame) will likely preserve the look better than text-only or multi-reference input. That image can be made with an image model or a cutout collage.
- Logos and fine patterns are most at risk.

### Gaps
- No review-site tests (The Verge, Tom's Guide and similar) on product or garment fidelity were found within budget.

## 5. Realistic people, watermarking/C2PA, EU AI Act

### Takeaway
EU AI Act Article 50 has applied since **2 Aug 2026**:
- Providers must mark AI video machine-readably, through signed metadata plus an imperceptible watermark under the Code of Practice.
- Deployers must visibly label deepfakes.

Google applies SynthID. Free tiers of Kling, Pika and others add visible watermarks.

### Cited Findings
- Faegre Drinker on the Article 50 timeline and duties — [Faegre Drinker](https://www.faegredrinker.com/zh/insights/publications/2026/7/eu-ai-act-commission-confirms-transparency-code-of-practice-as-adequate-and-publishes-final-version-of-its-guidelines-on-transparency-obligations):
  - Article 50 is enforceable from 2 Aug 2026. Under the AI Omnibus, systems already on the market get until **2 Dec 2026** for 50(2) marking. Watermark-detection interoperability is due by 2 Feb 2027.
  - The Code of Practice uses layered digitally signed metadata plus an imperceptible watermark. Providers must offer free detection tools.
  - Deployers must apply a clear visual label at first exposure to deepfakes. The Commission icon is acceptable.
  - Digital replicas of real people count as deepfakes.
- The Commission published the Code of Practice on marking and labelling — [European Commission](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)
- Google Vids AI clips carry an imperceptible SynthID watermark — [TechRepublic](https://www.techrepublic.com/article/news-google-vids-free-ai-video-generation-limits/)
- Google AI plans in the EU/EEA/CH/UK require users to be 18 or older — [Google Gemini Help](https://support.google.com/gemini/answer/16275805)

### Inferences
- The AI Act generally excludes purely personal, non-professional deployers from deployer duties. This source did not confirm that, so verify it against the Act's text.
- Showing synthetic, non-real models still benefits from an "AI-generated" label in the app.
- Avoid real-person likenesses and minors; vendor usage policies forbid these.

### Gaps
- I did not fetch vendor policies on real persons and minors (Google, Kling), or C2PA use per vendor.
- I did not verify the personal-use exemption under Art. 2(10).
