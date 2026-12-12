# Fångande personlig stilguide: engagemangsfunktioner, video och fallgropar (status december 2026)

Research run on 2026-12-12. Sources were fetched with WebFetch and some came from stored copies retrieved Oct–Dec 2026. Older data is marked **[ÄLDRE]**. Claims I found no source for are listed under Gaps.

## 1. Which features do leading apps use to drive engagement?

### Takeaway
In 2025–2026 the leading players converge on three patterns. They show the user in the clothes (AI try-on or generated images of "you in the look"), they push fresh personalised collections (weekly outfit images, "boards made for you", AI collages from saved items), and they offer a conversational assistant that knows context and history. Wardrobe apps (Whering, Acloset, Indyx) keep users coming back with weather- and calendar-based outfit-of-the-day, stats such as cost-per-wear, and light social/challenge mechanics. The best documented effect is Stitch Fix's: clients who used Vision (personalised images of themselves in outfits) more than doubled their spend.

### Cited Findings
**Stitch Fix**
- Stitch Fix Vision launched in beta in October 2025. Clients upload photos and receive **personalised outfit images of themselves every week**, in a gallery where they can save, share, buy, or add looks to their next Fix. — [Digital Commerce 360, 2026-06-26](https://www.digitalcommerce360.com/2026/06/26/stitch-fix-vision-ai-tool-see-it-on-me/)
- "See it on me" (announced 2026-06-24) adds a button wherever outfit recommendations appear in Freestyle that generates an image of the user wearing the look on demand. — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/06/26/stitch-fix-vision-ai-tool-see-it-on-me/)
- CEO Matt Baer (Q3 FY2026 earnings call, 2026-06-10): clients who used Vision generated "more than a 100% lift in Freestyle spend over 90 days". Note that this is self-reported by the company and likely affected by self-selection, since already engaged clients are the ones who try new features. — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/06/26/stitch-fix-vision-ai-tool-see-it-on-me/)
- Original launch: [Business Wire, 2025-10-06](https://www.businesswire.com/news/home/20251006436689/en/Stitch-Fix-Introduces-Stitch-Fix-Vision-a-GenAI-Powered-Style-Visualization-Experience)

**Pinterest**
- AI-upgraded boards (2025-10-27): new tabs, including "Make it yours" for fashion boards, which recommends products. **"Styled for you"** turns the user's saved fashion Pins into "dynamic AI-powered collages" where clothes and accessories can be mixed and matched (test in the US/CA). **"Boards made for you"** are personalised boards combining editorial curation and AI, with "trending styles and weekly outfit inspiration", delivered to the home feed and inbox. No metrics were published. — [Pinterest Newsroom](https://newsroom.pinterest.com/news/pinterest-boards-get-ai-powered-upgrade-for-personalized-experience/)
- Pinterest also launched Pinterest Assistant, a conversational visual shopping assistant. I did not read its details. — [Pinterest Newsroom](https://newsroom.pinterest.com/news/pinterest-assistant-revolutionizing-the-way-you-shop-online/)

**Zalando**
- The Zalando Assistant launched in October 2024 in all 25 markets, in local languages. The March 2025 upgrade linked it to the customer account (preferences, purchase history), added a more colourful design, and made it **context-aware**: it offers conversation starters based on the page the user is on, e.g. "I see you are interested in Women's jeans" followed by "Show me flared jeans". More than 2 million customers had used it, and in a pilot **"high-value interactions" (likes, add-to-cart) rose 40%**. — [Zalando Corporate, 2025-03-27](https://corporate.zalando.com/en/node/10755)
- In November 2026 size advice was integrated into the assistant, using size data from 53 million customers. Trade press also reports in-chat checkout. I could not read the full text: only headlines were seen, and RetailBoss blocked fetching. — [FashionUnited DE](https://fashionunited.de/nachrichten/business/zalando-integriert-grossenberatung-in-ki-assistenten/2026111169336); [Modaes](https://www.modaes.com/global/companies/zalando-is-refining-its-ai-assistant-using-sizing-data-from-53-million-customers)

**Google (Doppl / try-on)**
- **Doppl (Google Labs' try-on app with AI video of the user in outfits) was shut down on 2026-04-30** and removed from the app stores. Google gives no reason and points users to its virtual try-on in Search instead. — [Google Labs Help](https://support.google.com/labs/answer/16537062?hl=en)
- In December 2025, Doppl had added a shoppable discovery feed shortly before it closed. — [TechCrunch, 2025-12-08](https://techcrunch.com/2025/12/08/googles-ai-try-on-app-doppl-adds-a-shoppable-discovery-feed)
- Virtual try-on in Search: the user uploads a full-length photo and can save or share the looks. Price tracking with agentic "buy for me" was also announced. The announcement covered **only the US**. No usage metrics were given. — [Google blog, 2025-05-20](https://blog.google/products/shopping/google-shopping-ai-mode-virtual-try-on-update/)

**Wardrobe apps**
- **Whering** (App Store GB, 4.6/5 from 3.1k ratings, recently updated): outfit planner based on the wardrobe **and the weather** (location can be changed for trips), statistics (**cost-per-wear**, wear rate, new vs. pre-loved, **colour palette**, longevity), a "Dress Me" outfit shuffler, lookbooks, moodboards, packing lists, and social features (browse friends' wardrobes, style submissions). — [App Store](https://apps.apple.com/gb/app/id1519461680)
- **Acloset** (App Store US, 4.5/5 from 5.8k ratings): OOTD calendar plus a **home-screen widget**, weather-based suggestions up to 7 days ahead, wear statistics, cost-per-wear, an AI stylist chat (incl. **colour analysis** and fit diagnosis), try-on, a community, and a **weekly challenge** where users share outfits on a theme. — [App Store](https://apps.apple.com/us/app/acloset-ai-fashion-assistant/id1542311809)
- Indyx: competing wardrobe app (not checked in detail). — [App Store](https://apps.apple.com/us/app/-/id1599179405)

### Inferences
- The biggest documented driver is **"you in the clothes"**: Stitch Fix Vision, Google try-on, Doppl, and Acloset try-on. For the user's app, a weekly "you in the week's look" image is likely to move more than video of garments.
- Doppl shutting down suggests that a standalone try-on/video app was not enough on its own. The value seems to lie in try-on **inside** an existing flow (Stitch Fix Freestyle, Google Search).
- The user's app already has most of the "editorial + AI" pieces Pinterest is now launching (style boards, masonry, combo cards). The quickest wins are probably to **package** them as a weekly drop ("Veckans look") with a clear rhythm, plus context-aware prompts in the Zalando style.
- The proven retention mechanics in wardrobe apps are the outfit of the day with weather and calendar, cost-per-wear and wear statistics, and themed weekly challenges. All are cheap to build for a private app, given that weather data and the wardrobe already exist.

### Gaps
- I found no public retention or DAU figures for Whering, Acloset, Indyx or Cladwell.
- Not researched in this pass: ASOS, Lookiero, Amazon (Lens Live/try-on), TikTok Shop, Instagram, Cladwell.
- Zalando's 2026 features (size advice, checkout) are confirmed only through headlines.
- Whether Google's try-on is available in Sweden as of December 2026 is not confirmed.

## 2. Video vs. static images: evidence on engagement and conversion

### Takeaway
The evidence that video in itself increases conversion is weak and dated. The widely cited figures come from video vendors' own data around 2014. The best UX research (Baymard) shows that a minority actually watches product videos. Academic work suggests that **the content of the video matters more than the format**: showing the product in use, worn, or in context beats video that only shows its appearance. AI video with music is therefore more of an "atmosphere" element than a proven engagement driver.

### Cited Findings
- **Baymard** (usability testing, 2019) **[ÄLDRE]**: 41% of users watched product videos and 59% did not, and some users simply dislike video. Recommendation: place videos in the image gallery at the top, use a play icon on the thumbnail, and do not hide them behind separate tabs (a third of testers had trouble with that). — [Baymard](https://baymard.com/research-articles/embedding-product-page-videos)
- **Liveclicker/MarTech** (2015, data from 2013–2014, vendor analysing its own customers) **[ÄLDRE, låg tillförlitlighet]**: retailers with video on most product pages reported conversion near 9%, 79% higher than those with video on 0–25% of pages. 57% reported AOV at least 50% higher among customers who watched video. — [MarTech](https://martech.org/retailers-using-product-videos-report-much-higher-aov-conversion-rates)
- **Academic** (Frontiers in Psychology, 2022, Chinese samples of n=144 and n=188, kettles and canvas shoes): **"usage" video** (the product in use or its result) gave higher purchase intention than **"appearance" video** (colour, shape): 5.43 vs. 4.49 and 5.84 vs. 4.43 on 7-point scales. The effect ran through **mental imagery**, which was the strongest mediator, and through perceived diagnosticity. It disappeared when product ratings were low. — [Frontiers](https://www.frontiersin.org/articles/10.3389/fpsyg.2022.812579/full)
- Contentsquare (updated 2026-07-30): 83% of fashion visits happen on mobile, while desktop converts 40–70% better. The article contains no video-specific numbers for clothing pages. — [Contentsquare](https://contentsquare.com/blog/ux-spotlight-using-videos-on-clothing-sites-product-pages/)

### Inferences
- If video is added, it should show **the outfit on a body or in the occasion's setting** (mental imagery: "this is me at the dinner"). A slideshow of cutout garments set to music likely adds little.
- Video should be **opt-in** (tap to play, short) rather than the main format. That suits the roughly 60% who do not watch video, and the static flat-lay remains the "shopping list".
- A cheap intermediate step is a short "Ken Burns"/crossfade animation of existing flat-lays and boards as a "Veckans look" story, with no generative video cost.

### Gaps
- I found no independent, recent (2024–2026) controlled study of fashion video vs. images measuring conversion.
- I found no data on AI-generated video specifically versus real video, nor on how music affects fashion engagement.

## 3. Personalisation, "why this suits you", and editorial storytelling

### Takeaway
Consumers trust AI recommendations less than people's, and in fashion they value price help and explanations above "recommendations". Clear explanations ("why this suits you", tied to the style profile, colour palette and occasion) and a curated, human/editorial framing therefore likely build both trust and engagement. Pinterest combines "editorial expertise and AI", and Zalando uses context-aware openers.

### Cited Findings
- ACI Worldwide/YouGov (>3,300 consumers, UK+US, published 2026-09-25): only **7% of fashion shoppers trust AI to buy on their behalf**. Price-drop alerts and cross-retailer price comparison ranked highest, well ahead of personalised recommendations (18%) and outfit suggestions (17%). — [Retail Customer Experience](https://www.retailcustomerexperience.com/news/most-fashion-shoppers-dont-trust-ai-to-make-purchases/)
- Ipsos Consumer Tracker (2024) **[ÄLDRE]**: share who would trust recommendations from each source: friends/family 89%, store staff 65%, a retailer's AI based on purchase history 51%, a generative AI tool 38%. The most wanted AI help was finding a cheaper product (about 24%) and **explaining differences between products** (about 19%). Ipsos concludes that recommendations may be "a step too far" and that assistance is more welcome. — [Ipsos](https://www.ipsos.com/en-us/shoppers-prefer-ai-explain-things-and-save-them-money-not-recommend-products)
- Pinterest's "Boards made for you" explicitly combine **editorial curation and AI** and deliver "weekly outfit inspiration". — [Pinterest Newsroom](https://newsroom.pinterest.com/news/pinterest-boards-get-ai-powered-upgrade-for-personalized-experience/)
- Zalando's context-aware openers and account-linked personalisation were followed by a 40% increase in high-value interactions in a pilot. — [Zalando Corporate](https://corporate.zalando.com/en/node/10755)

### Inferences
- The user's app has an advantage here: the four price levels, the shopping list and the diary note from the stylist already provide "price help" and a human voice. Recommendations:
  - On every suggestion, add a short **"Därför passar den dig"** line linked to a specific profile property (colour palette, occasion, a piece already in the wardrobe, a previous "Min!" vote).
  - Show **price comparisons and price drops** for saved items, since this is what shoppers value most in surveys.
  - Expand the stylist's diary note into an **editorial weekly lookbook**: theme, three looks, a story, and the "wildcard" of the week.
- Use the votes (Min!/Kanske/Inte jag) visibly ("Du sa Inte jag till X förra veckan, så här är en mjukare variant"). This makes the personalisation feel real and invites further voting.

### Gaps
- I found no controlled study specifically on "why this suits you" explanations in fashion apps and their effect on engagement.
- I found no data on magazine/lookbook formats vs. feeds in apps.

## 4. Accessibility and motion

### Takeaway
WCAG requires that automatically playing audio longer than 3 seconds can be controlled (1.4.2) and that moving content lasting more than 5 seconds can be paused, stopped or hidden (2.2.2). Official US guidance is "if you're unsure whether to autoplay content, don't". For a video with music this means: no autoplay with sound, a clear pause control, and an alternative for people who prefer reduced motion.

### Cited Findings
- WCAG 1.4.2: audio that plays automatically for more than 3 seconds must be controllable. WCAG 2.2.2: moving or auto-updating content must be pausable or stoppable. Content moving for more than 5 seconds must be controllable, and pause/stop controls should be among the first three elements the user encounters. "If you're unsure whether to autoplay content, don't." — [Section508.gov](https://www.section508.gov/blog/avoid-auto-playing-content/)
- The A11y Project advises against autoplaying video and music. — [A11y Project](https://www.a11yproject.com/posts/never-use-auto-play/)

### Inferences
- Implement: autoplay only **muted**, or not at all. Music should start only after a tap. Provide a visible pause button. Respect `prefers-reduced-motion: reduce` by showing a static poster image or the flat-lay instead of video and Ken Burns effects. Add text captions or a text overlay for any spoken content. Make sure everything in the video (prices, links) is also available as text, i.e. the shopping list.

### Gaps
- I did not fetch the MDN/W3C pages on `prefers-reduced-motion` and WCAG 2.3.3 (Animation from Interactions). The recommendation above is based on standard practice and is not cited here.

## 5. Pitfalls: notification fatigue, too many items, trust in AI

### Takeaway
The main risks are irrelevant or too frequent notifications, too low trust in AI-driven purchases, and the format becoming an end in itself (video for its own sake). The evidence on notifications is mostly old and of low quality, but it consistently points to relevance and frequency as the reasons users opt out.

### Cited Findings
- Braze (2016, n=14 employees, not statistically significant) **[ÄLDRE, svag]**: reasons for opting out were irrelevant or unpersonalised push (30%), too many notifications (25%), default refusal (25%), and no interest (20%). The article also cites a Delvv survey in which 78% said most push notifications are irrelevant. — [Braze](https://www.braze.com/resources/articles/opt-out-of-push-notifications-why-users-do-it)
- Only 7% trust AI to buy for them, so users want control before handing over the purchase. — [Retail Customer Experience/ACI-YouGov 2026](https://www.retailcustomerexperience.com/news/most-fashion-shoppers-dont-trust-ai-to-make-purchases/)
- Doppl, a standalone AI-video try-on app, was shut down after less than a year. — [Google Labs Help](https://support.google.com/labs/answer/16537062?hl=en)

### Inferences
- A single **weekly drop** (e.g. Sunday evening: "Veckans look + dagboksanteckning") is probably better than daily push. The daily suggestions can live in the app or on a widget without push.
- Limit each view to a few curated items: 3 looks, and the 4 price levels as a toggle rather than everything at once. This keeps the stylist feel, as opposed to a feed.
- Keep purchases manual, with links. Show where prices come from and when they were checked, so stale links do not erode trust.

### Gaps
- I found no recent, high-quality study (2024–2026) on push frequency in fashion apps.
- I did not search for research on choice overload in fashion recommendations.

---

### Summary ranking (my assessment based on the above; impact × feasibility for a private web app)
1. **Weekly editorial drop** ("Veckans look"): the stylist's diary as a lookbook with three looks, the wildcard, and a "Därför passar den dig" line. High impact, low cost (Pinterest/Stitch Fix weekly rhythm).
2. **"Därför passar den dig" + vote memory** on every suggestion. High trust value, low cost (Ipsos, ACI/YouGov).
3. **Outfit of the day with weather and calendar from your own wardrobe** + widget/start view. Proven in Whering/Acloset, medium cost.
4. **Price-drop alerts on "Min!" items**. Shoppers' most wanted AI feature (ACI/YouGov), medium cost.
5. **Wardrobe statistics and cost-per-wear + a monthly theme challenge** (capsule, "wear the wildcard"). Medium impact, low/medium cost (Whering/Acloset).
6. **"Du i looken"** (AI image of the user in the outfit, weekly). Best documented effect (Stitch Fix, company-reported), but needs a photo upload, image generation and privacy handling.
7. **Short AI video with music**: opt-in, muted autoplay at most, reduced-motion fallback, showing the outfit in context rather than garments in isolation. Weakest evidence, highest cost (Baymard 41% watch; Frontiers: "usage" content beats appearance).
