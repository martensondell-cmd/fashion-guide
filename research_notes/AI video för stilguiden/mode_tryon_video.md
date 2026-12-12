# Fashion-specific AI: garment images to on-model images and videos (virtual try-on, garment-to-video, outfit animation), status December 2026

Research run 2026-12-12. About 15 tool calls. GitHub API access through `gh` was refused for every try-on repo in this session ("repository not enabled for this session"), so licenses below come from vendor comparisons and mirror pages, not from the LICENSE files. Several vendors named in the brief (Pixelcut, Botika, Lalaland, Vmake, Pic Copilot, Huhu) were **not** researched because the call budget ran out. They are listed under Gaps.

## 1. Hosted try-on and AI model tools: free tiers, API pricing, image vs video, multi-garment, rights

### Takeaway
FASHN is the most complete fashion-specific API for this use case. One provider covers product-to-model, try-on, multi-garment "Agent" calls and fashion image-to-video. Pricing is roughly $0.075 per credit, a cheap 480p 5-second video costs 1 credit, and there is no free API tier. Kling's try-on is cheap per image ($0.07–0.11) and comes with commercial-use wording, but its documented try-on is image-only. Google Doppl does video try-on, but only as a consumer app, US-only, with no API found.

### Cited Findings
**FASHN**
- API credits cost $0.075 each, with a $7.50 minimum (100 credits), bought in 100-credit increments. No free credits are mentioned — [FASHN help: API pricing](https://help.fashn.ai/plans-and-pricing/api-pricing)
- Image endpoints (Product-to-Model, Model Swap and others) cost 1/2/3 credits at Fast (1K/2K/4K), 2/3/4 at Balanced and 3/4/5 at Quality. Face Reference adds +3 credits. Virtual Try-On v1.6 and Background Remove are a fixed 1 credit per output — [FASHN help](https://help.fashn.ai/plans-and-pricing/api-pricing)
- Video costs by length and resolution. A 5 s clip is 1 credit (480p), 3 (720p) or 6 (1080p). A 10 s clip is 2, 6 or 12 credits. At $0.075 per credit, a 5 s 720p clip is about $0.23 and a 10 s 1080p clip about $0.90 (my arithmetic) — [FASHN help](https://help.fashn.ai/plans-and-pricing/api-pricing)
- The FASHN docs list `tryon-max` ("premium virtual try-on with enhanced fidelity"), `tryon-v1.6`, `product-to-model` (product-only images become a person wearing them), `model-create`, `face-to-model`, `model-swap`, `edit`, `reframe`, `background-remove`, and `image-to-video` ("tasteful camera work and model movements tailored for fashion"). Experimental Agent Images and Agent Videos endpoints also exist — [FASHN docs llms-full.txt](https://docs.fashn.ai/llms-full.txt)
- **Multi-garment:** the FASHN Agent can put "each garment from images 2 to 4" on one model in one call, with up to 6 images and 8 operations per request — [FASHN docs](https://docs.fashn.ai/llms-full.txt)
- Outputs on the CDN are deleted after 3 days, and base64 outputs are available for 60 minutes, so outputs must be downloaded right away. FASHN does not train on customer content unless you opt in. You must buy credits before you can create an API key. Failed predictions cost nothing — [FASHN docs](https://docs.fashn.ai/llms-full.txt)
- On fal.ai, FASHN v1.6 and v1.5 cost $0.075 per generation — [fal.ai, "10 Best Virtual Try-On APIs in 2026" (2 Jul 2026)](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)
- Output ownership and usage rights: I did not reach FASHN's terms text. The [terms of service](https://fashn.ai/legal/terms-of-service) exist but were not fetched (see Gaps).

**Kling (Kuaishou) / Kolors Virtual Try-On**
- On Kling's own API, Virtual Try-On costs 32 units ($0.112) per image at 1K. The e-commerce video products are priced per second: "AI Apparel Replicator" at $0.182–0.28/s, "Goods Studio" at $0.238–0.28/s, and "Video Commerce" at $0.14–0.224/s (720p/1080p) — [Kling API pricing: e-commerce solutions](https://kling.ai/document-api/pricing/solutions/ecommerce.md)
- On fal.ai, Kling Kolors v1.5 try-on costs $0.07 per generation and is described as having a "commercial-use license". The source does not say whether it handles more than one garment. It is image only — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)
- Kling's virtual-try-on API page returned only metadata, so I could not verify its inputs (top + bottom, full outfit) — [Kling API doc](https://kling.ai/document-api/api/image/virtual-try-on.md)

**Other try-on APIs on fal.ai (July 2026 roundup)**
- FLUX Virtual Try-On Pro costs about $0.0375 for the first input megapixel plus $0.005 per extra megapixel. It is **single garment only**: "a second garment must be merged into one composite image first" — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)
- Leffa on fal costs $0.10 per generation and is described as "commercial-cleared". image-apps-v2 try-on costs $0.04 per image for one person and one clothing image. OmniGen V2 costs $0.15 per megapixel and takes up to 3 input images. Flux 2 LoRA Gallery costs $0.021 per megapixel. CatVTON on fal costs $0.00125 per compute second but is "research-only, not cleared for commercial use" — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)
- Lucy 2.1 VTON (realtime) costs $0.02 per second. It is the only video-capable try-on in the roundup, and it works on real-time webcam or video streams, not offline clip generation — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)

**Google Doppl**
- Doppl is an experimental Google Labs app that turns static outfit photos into AI-generated videos of a digital version of the user wearing the look. It launched on 26 Jun 2025 on iOS and Android, **US only**. No price or API is mentioned — [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/doppl/); [TechCrunch](https://techcrunch.com/2025/06/26/google-launches-doppl-a-new-app-that-lets-you-visualize-how-an-outfit-might-look-on-you)

### Inferences
- For an automated daily run without a GPU, the realistic fashion-specific path is FASHN's REST API. It reaches the outside world over HTTPS, so it only works if the sandbox's proxy allows `api.fashn.ai`, which needs testing. The other route is fal.ai (FASHN, Kling Kolors and Leffa endpoints), which has a pip client.
- A rough budget: one outfit image at about 2–3 credits, plus one 5 s 720p video at 3 credits, comes to roughly 5–6 credits, or about $0.40–0.45 per outfit video. Daily over a year that is roughly $150 (my estimate from list prices).
- Doppl is not usable from Sweden or for automation.

### Gaps
- Pixelcut, Botika, Lalaland, Vmake, Pic Copilot, Huhu and Zalando/H&M try-on experiments were not researched (budget). Their free tiers and prices are unknown.
- FASHN output ownership and commercial-use clauses were not read. FASHN's free web-app trial, if any, was not checked.
- Whether Kling's try-on API accepts top + bottom or full outfits was not verified. Kling's "AI Apparel Replicator" inputs are unknown.
- FASHN `image-to-video` parameters (duration options, camera presets, audio) were not read beyond the price table.

## 2. Open-source try-on image and video models: licenses, hardware, demos, outfits

### Takeaway
Most well-known open try-on models (IDM-VTON, CatVTON, OOTDiffusion, StableVITON, MagicTryOn) are **CC BY-NC-SA 4.0, non-commercial**. The exceptions are FASHN VTON v1.5 (Apache-2.0, about 2 GB weights, runs on consumer GPUs) and Leffa (MIT code, but its weights were trained on research datasets). They all need a GPU, so none suits a CPU-only daily sandbox except through a hosted endpoint. The video try-on models (MagicTryOn, built on Wan2.1-14B) are heavy and non-commercial.

### Cited Findings
- FASHN's comparison (published 30 Jun 2025, updated 1 Oct 2026, head-to-head tests from June 2025) reports these licenses — [FASHN blog](https://fashn.ai/blog/comparing-the-top-4-open-source-virtual-try-on-viton-models)
  - **FASHN VTON v1.5** (Jan 2026): Apache-2.0, commercial use OK. 972M parameters, about 2 GB weights, runs on consumer GPUs. Mask-free and works in pixel space. Accepts on-model or flat-lay garment photos. Supports tops, bottoms and one-pieces (not stated as multi-garment in one pass).
  - **Qwen-Image-Edit-2509 + try-on LoRAs**: Apache-2.0 base (LoRA licenses vary). 20B parameters, so a large GPU. Multi-garment outfits listed as a pro. Garment fidelity is not guaranteed.
  - **Leffa** (Dec 2024): MIT. The released weights were trained on VITON-HD/DressCode, so check those terms. About 6 s per image on an A100.
  - **OmniTry** (Aug 2025): Apache LoRA on FLUX.1-Fill-dev, which is non-commercial. Needs at least 28 GB VRAM. Built for accessories and jewelry.
  - **CatVTON** (Jul 2024): CC BY-NC-SA 4.0. Under 8 GB VRAM. Best at garment shape and structure in the 2025 tests, and handled text better than OOTDiffusion.
  - **IDM-VTON** (Mar 2024): CC BY-NC-SA 4.0. Best fabric texture and color, but hallucinated padding sections on a puffer jacket (4 of 5).
  - **OOTDiffusion** (Mar 2024): CC BY-NC-SA 4.0. Weakest in the tests. Tops only in the demos.
  - **StableVITON** (Dec 2023): CC BY-NC-SA 4.0.
- **MagicTryOn** (vivo; video try-on): CC BY-NC-SA 4.0. Built on Wan2.1-I2V-14B. Weights are on Hugging Face (`LuckyLiGY/MagicTryOn`, 14B), with MagicTryOn-1.3B added 2025-12-26 and MagicTryOn-Turbo on 2026-04-19. Upper-body and lower-body scripts are provided, and the mask section mentions dresses. No VRAM figures or hosted Space are given — [Magic-TryOn repo mirror](https://gh.r-mj.com/vivoCameraResearch/Magic-TryOn); [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)
- The Apache-2.0 tag on fal's CatVTON is contradicted: fal describes CatVTON as "research-only, not cleared for commercial use", which matches FASHN's CC BY-NC-SA listing. fal describes its Leffa endpoint as "commercial-cleared" — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)

### Inferences
- The app is private and personal, but the CC BY-NC-SA "non-commercial" condition would bite if the stylist app is ever monetised. Apache-2.0 FASHN VTON v1.5, or a paid API, is the safer default.
- Multi-garment support in open models is mostly one garment per pass (top, then bottom), chained sequentially. That accumulates artifacts, and shoes and accessories are generally unsupported (except OmniTry for accessories).
- Hugging Face Spaces (ZeroGPU) demos exist for several of these models, but they are rate-limited, intended for demos, and not reliable for unattended daily automation. This is unverified in this run.

### Gaps
- License files and hardware needs for **FitDiT, Any2AnyTryon, ViViD, Tunnel Try-on and Kolors-Virtual-Try-On** were not verified (GitHub blocked, budget). Note: Tunnel Try-on had no public code as of my last knowledge (unverified).
- Hugging Face Space availability and quotas as of December 2026 were not checked.
- The MagicTryOn GPU requirement is not stated. Wan2.1-14B typically needs data-centre GPUs, but this is unverified.

## 3. Techniques for multi-garment outfit videos

### Takeaway
The dominant, documented pipeline is two-stage. First make a still on-model outfit image (with a multi-garment try-on or product-to-model call, or sequential single-garment try-ons), then animate it with fashion-tuned image-to-video. Garment fidelity is best preserved when the video model only has to animate an already-correct still.

### Cited Findings
- FASHN's own architecture splits the work into `product-to-model` / `tryon-max` (image), then `image-to-video` (video tailored for fashion). The Agent endpoints combine several garments (images 2–4) onto one model in one call — [FASHN docs](https://docs.fashn.ai/llms-full.txt)
- Single-garment try-on APIs (FLUX VTO Pro) need garments merged into one composite image before you can dress two items — [fal.ai roundup](https://fal.ai/learn/tools/best-virtual-try-on-apis-2026)
- Qwen-Image-Edit plus try-on LoRAs can take multi-garment outfits in one edit, at the cost of fidelity guarantees and large-GPU needs — [FASHN blog](https://fashn.ai/blog/comparing-the-top-4-open-source-virtual-try-on-viton-models)
- Kling sells per-second e-commerce video products ("AI Apparel Replicator", "Goods Studio", "Video Commerce") aimed at apparel and product video — [Kling API pricing](https://kling.ai/document-api/pricing/solutions/ecommerce.md)

### Inferences
- A practical recipe for the stylist app:
  1. Use the transparent cutout PNGs (already stored) as clean garment inputs. Try-on models work best with flat-lay or packshot images on plain backgrounds.
  2. Make one outfit still with the FASHN Agent (up to 3–5 garments per call within its 6-image limit), or chain top then bottom then outerwear.
  3. Run image-to-video at 5 s, 480p or 720p.
  4. Add music and caption overlays locally with ffmpeg (CPU-only, fine in the sandbox).
- For outfits of 6–7 garments, shoes, bags and accessories probably exceed what try-on models handle. An animated flat-lay (Ken Burns / parallax with the cutouts, rendered locally) is a GPU-free, 100%-fidelity alternative for those items.
- Consistency tricks: reuse the same synthetic model (FASHN `model-create` or a fixed model image) across days, keep the seed and prompt fixed, and use short clips (5 s), since longer clips drift.

### Gaps
- No source found in this run for "elements"/"ingredients" reference-to-video features (Kling Elements, Veo ingredients) and how well they preserve garment detail. That should be covered by the general-video-model researcher.
- No published fidelity benchmark comparing two-stage vs end-to-end outfit video was found.

## 4. Legal and ethical: retailer images as input, synthetic models, EU AI Act, retailer terms

### Takeaway
Under EU AI Act Article 50, transparency obligations have applied since **2 August 2026**. Deployers must label deepfakes, and a voluntary Code of Practice (final version 10 June 2026) suggests an EU icon for the labels. A synthetic, non-existent model wearing real garments is not obviously a "deepfake" of a real person, but labelling AI video is low-cost and expected by consumers. Copyright in retailers' packshots remains the main legal risk for anything beyond private use. I found no fashion-specific legal source on it in this run.

### Cited Findings
- Article 50 obligations start on 2 Aug 2026. Deployers must clearly label deepfakes and AI-generated text published to inform the public on matters of public interest. The Code of Practice on marking and labelling AI-generated content was published on 10 June 2026 and is voluntary. It suggests the EU icon or equivalent labels. The Commission plans guidelines on Article 50's scope — [Jones Day, June 2026](https://www.jonesday.com/de/insights/2026/06/european-commission-publishes-final-code-of-practice-on-marking-and-labelling-aigenerated-content); [EC Code of Practice page](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content)
- Almost 90% of consumers want AI-generated images disclosed (Getty Images research, as cited) — [FashionUnited, Jul 2025](https://fashionunited.com/news/fashion/h-m-turns-to-ai-digital-twins-in-new-campaign-as-fashion-grapples-with-blurred-realities/2025070466982)
- In H&M's digital twins, the real models retain ownership of their twin and a revenue share. Legal advisers say questions about likeness rights and data provenance remain unresolved — [FashionUnited](https://fashionunited.com/news/fashion/h-m-turns-to-ai-digital-twins-in-new-campaign-as-fashion-grapples-with-blurred-realities/2025070466982)
- FASHN does not use customer content for training without opt-in — [FASHN docs](https://docs.fashn.ai/llms-full.txt)

### Inferences
- For a private, non-public personal app, Article 50's deployer labelling obligation is unlikely to apply in practice. Even so, a small "AI-genererad" badge on every video is cheap and future-proof, and matches consumer expectations.
- Retailer product photos are copyrighted works or photographs (in Sweden, protected as "fotografisk bild" under URL 49 a § — from general knowledge, not verified this run). Generating derivatives for private viewing is lower risk than publishing them. Sending them to third-party APIs means uploading copies, which retailer terms may restrict.
- Use only synthetic, clearly adult models. Avoid face-to-model with real people's faces unless they consent.

### Gaps
- No retailer terms of use (Zalando, H&M, Boozt etc.) on reuse of product images were fetched.
- The status of the Digital Omnibus proposals to delay parts of the AI Act was not checked here, nor whether Article 50 timing changed.
- Swedish or EU case law on AI derivatives of product photos was not researched.

## 5. Real-world brand use of AI video and imagery, and reported effects

### Takeaway
Big European players report **cost and speed** gains: Zalando says about 70% of its editorial campaign assets in Q4 2024 were AI-generated, with campaign lead time cut from up to 8 weeks to 4 days and costs cut 90%. H&M uses consented digital twins. Luxury AI videos have drawn visible backlash (Valentino, December 2025). I found no credible, independently sourced conversion or engagement uplift figures for AI product video in this run.

### Cited Findings
- About 70% of Zalando's editorial campaign assets in Q4 2024 were AI-generated. Zalando produces trend content in under 24 hours and is piloting digital twins (3D replicas of real models made with ORENDT STUDIOS). It says AI content is reviewed but does not say it is labelled — [Zalando corporate, 7 May 2025](https://corporate.zalando.com/en/node/10764)
- Per Reuters, Zalando says AI cut its campaign lead times from up to 8 weeks to as little as 4 days and reduced costs by 90% — [FashionUnited citing Reuters](https://fashionunited.com/news/fashion/h-m-turns-to-ai-digital-twins-in-new-campaign-as-fashion-grapples-with-blurred-realities/2025070466982); [The Star/Reuters](https://www.thestar.com.my/tech/tech-news/2025/05/07/zalando-uses-ai-to-speed-up-marketing-campaigns-cut-costs)
- H&M's AI digital twins campaign launched 2 Jul 2025 with Swedish firm Uncut. The digital models are "clearly tagged" — [FashionUnited](https://fashionunited.com/news/fashion/h-m-turns-to-ai-digital-twins-in-new-campaign-as-fashion-grapples-with-blurred-realities/2025070466982)
- On 2 Dec 2025 Valentino posted an AI-generated, AI-labelled DeVain bag video that drew "hundreds" of critical comments ("cheap", "lazy", "disturbing"). Other examples: Jil Sander, MCM, Burberry, Hugo Boss (AI imagery on e-commerce since 2023) and Peek & Cloppenburg. Parallel Pictures claims AI e-commerce imagery can cut costs by up to 70% (a vendor claim) — [Glossy](https://www.glossy.co/fashion/luxury/luxury-fashions-ai-marketing-experiments-hit-a-turning-point)

### Inferences
- Engagement gains are asserted widely on vendor blogs (Firework, Tolstoy, Genra and others), but those are marketing sources and were not used. Treat any "X% conversion lift" claims as unverified.
- The backlash pattern suggests audiences punish obviously generic or "uncanny" AI video. Garment fidelity and natural motion matter more than spectacle, which supports short, subtle clips.

### Gaps
- No Business of Fashion, Vogue Business or Retail Dive articles were fetched (budget).
- No independent A/B data on AI product video and PDP conversion was found.
