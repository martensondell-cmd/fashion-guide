# Musik och montage: gratis musik och gratis videobygge för stilguidens korta modevideor (läget december 2026)

Insamlat 2026-12-12. Webbkällor hämtades via WebFetch, ofta som cachade kopior från 10–12 december 2026. Egna mätningar gjordes med ffmpeg 6.1.1 i molnmiljön, som har 2 vCPU och ingen GPU. Uppgifter som inte kunde verifieras är markerade.

## (a1) AI-musikgeneratorer: gratisnivå, rätt till output och offlinekörning på CPU

### Takeaway
Tjänsterna i molnet duger inte för automatisk daglig produktion. Suno ger gratiskonton bara 7 nedladdningar totalt och enbart för icke-kommersiellt bruk, Udio har stängt nedladdningar och ElevenLabs gratisnivå kräver attribuering och saknar kommersiell licens. Stable Audio Open Small är det enda verifierade alternativet som är både offline och CPU-vänligt med fri användning av outputen: Stability Community License gäller under 1 MUSD i omsättning och man äger själv det som genereras. Modellen ger dock bara klipp på upp till 11 sekunder, och de låter mer som ljuddesign än som "låtar". MusicGen kan köras lokalt men vikterna är CC-BY-NC, alltså inte för kommersiellt bruk.

### Cited Findings
- **Suno (gratis):** Gratiskonton får högst 7 "lifetime trial downloads", bara för personligt och icke-kommersiellt bruk. Strömning och delning inne på Suno är fortfarande obegränsad. Nedladdade gratislåtar har ingen kommersiell rätt, den kräver betald nedladdning på Pro/Premier. Begränsningen gäller från 3 september, även för äldre låtar. Hjälpsidan beskriver ändringarna som "coming in September 2026" men visar redigeringsdatum 25 nov 2026, så datumen bör stämmas av mot suno.com/terms-september-2026 — [Suno Help: Upcoming Changes FAQ](https://help.suno.com/en/articles/13614785)
- Suno: när en modell pensioneras stoppas bara nya genereringar med den. Befintliga låtar påverkas inte — [Suno Help](https://help.suno.com/en/articles/13614785)
- Suno och Warner: enligt sökträffarnas rubriker justerade Suno sina ägarvillkor efter ett partnerskap med Warner Music. Artikeln hämtades inte, så detta är OVERIFIERAT — [Music in Africa (rubrik)](https://www.musicinafrica.net/magazine/suno-adjusts-ai-music-ownership-terms-after-warner-music-partnership)
- **GEMA mot Suno, Münchendomstolen 31 juli 2026:** Suno befanns ansvarigt för upphovsrättsintrång. Domstolen ansåg att memorerade verk i modellen faller utanför TDM-undantaget och att Suno ansvarar för outputen även när användaren skrivit detaljerade prompter. Domstolen meddelade förbud för Tyskland. Domen har inte vunnit laga kraft — [The Next Web, 4 sep 2026](https://thenextweb.com/news/google-lyria-3-5-gemini-app-api-music-generation-gema-suno-munich-ruling-deezer-uploads)
- **Udio:** Efter förlikningen med Universal (okt/nov 2025) kan låtar inte längre laddas ner, strömmas eller användas i egna projekt. Udio och Universal planerade en betald, fullt licensierad tjänst till 2026 — [The Decoder, 3 nov 2025](https://the-decoder.com/udios-copyright-deal-with-universal-music-frustrates-users/). Om villkoren har ändrats under 2026 är inte kontrollerat.
- **ElevenLabs (Eleven Music):** Gratisplanen har ingen kommersiell licens. Publicerat gratisinnehåll måste attribueras, och för musik ska "Eleven Music" anges — [ElevenLabs Help](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md). Det finns separata modellvillkor för Eleven Music, med en version arkiverad 21 nov 2025 ([Eleven Music terms](https://elevenlabs.io/eleven-music-model-specific-terms)). Dessa lästes inte i detalj.
- **Google Lyria 3 / 3.5 (Gemini):** Lyria 3.5 finns för "alla Gemini-användare globalt" på webb och mobil. Den ger spår på ett par minuter, medan Lyria 3 Clip ger 30-sekundersklipp. Alla spår har en SynthID-vattenstämpel. Artikeln säger inget om användningsrätt eller kommersiellt bruk, och inte heller om gratisnivåns gränser — [The Next Web, 4 sep 2026](https://thenextweb.com/news/google-lyria-3-5-gemini-app-api-music-generation-gema-suno-munich-ruling-deezer-uploads); se även [Google-bloggen om Lyria 3](https://blog.google/innovation-and-ai/products/gemini-app/lyria-3/) och [Lyria 3 Pro](https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/) (ej hämtade)
- **Stable Audio Open Small:** Licensen är Stability AI Community License. Modellen ger upp till 11 s stereo i 44,1 kHz och är optimerad för Arm-CPU, med färdiga LiteRT/TFLite-modeller. Träningsdatan består av cirka 486 000 inspelningar från Freesound och FMA, licensierade CC0, CC BY eller CC Sampling+ — [Hugging Face: stable-audio-open-small](https://huggingface.co/stabilityai/stable-audio-open-small); [Stability/Arm-nyhet](https://stability.ai/news/stability-ai-and-arm-release-stable-audio-open-small-enabling-real-world-deployment-for-on-device-audio-control)
- **Stable Audio Open 1.0:** Även den har Community License, och modellkortet finns på [Hugging Face](https://huggingface.co/stabilityai/stable-audio-open-1.0). Enligt allmänna källor ger den upp till cirka 47 s, men det är inte verifierat här.
- **Stability Community License:** Gratis för forskare, utvecklare, småföretag och kreatörer med under 1 MUSD i årsomsättning. Användaren äger outputen gentemot Stability och får använda den fritt inom lagen och Acceptable Use Policy. Licensen kan återkallas vid brott mot villkoren. Kommersiell användning i en produkt kräver registrering hos Stability — [stability.ai/license](https://stability.ai/license)
- **Meta MusicGen (AudioCraft):** Finns i storlekarna 300M, 1.5B och 3.3B. Koden är MIT men vikterna är CC-BY-NC 4.0, alltså icke-kommersiella. Modellen är tränad på cirka 20 000 timmar licensierad musik (Meta, Shutterstock, Pond5). Avsedd användning är främst forskning och utforskande av amatörer, inte nedströmsappar utan ytterligare riskbedömning — [MusicGen model card](https://facebookresearch.github.io/audiocraft/model_cards/MUSICGEN_MODEL_CARD.html)
- Riffusion och Stable Audio 3 Medium hann inte kontrolleras. Det finns en community-ONNX-konvertering med namnet "Stable Audio 3 Medium" på [Hugging Face](https://huggingface.co/innermost47/stable-audio-open-3-medium-onnx), men dess licens och ursprung är inte verifierade.

### Inferences
- Appen är privat och används av en enda person. Det talar för att icke-kommersiella licenser som MusicGen (CC-BY-NC) och Suno gratis fungerar juridiskt för privat visning. Suno räcker ändå inte för dagliga körningar eftersom gratiskontot bara har 7 nedladdningar totalt.
- MusicGen-small (300M) borde gå att köra på CPU, men långsamt. Körtiden på 2 vCPU har inte mätts.
- Det mest hållbara är förmodligen att bygga ett litet förråd: generera eller ladda ner cirka 10–30 spår en gång, lagra dem som assets och låta den dagliga körningen bara välja spår och klippa dem till takten. Det är billigare och stabilare än att generera nytt varje dag.

### Gaps
- Gratisnivåns exakta kvoter för Gemini/Lyria, och om output från gratiskonton får användas utanför Google, gick inte att verifiera.
- Rubriken "Lyria 3.5 till alla" kontrollerades inte mot en Google-källa.
- Riffusions gratisnivå och villkor (2026) kontrollerades inte.
- Körtid för MusicGen-small och Stable Audio Open Small på x86-CPU utan GPU är inte uppmätt.

## (a2) Royaltyfria bibliotek: licens, attribuering, automatisk nedladdning

### Takeaway
Pixabay Music (ingen attribuering) och Incompetech (CC BY 4.0, kräver credit) är enklast juridiskt. Inget av biblioteken har ett officiellt API för musik. Pixabays API täcker bara bilder och video och förbjuder massnedladdning. YouTube Audio Library laddas ner manuellt i Studio. Uppbeats gratisnivå är mycket snål. Praktiskt betyder det att spåren laddas ner manuellt en gång och sedan lagras.

### Cited Findings
- **Pixabay:** Licensen omfattar "images, video, audio and other media". Innehållet får användas och bearbetas gratis, attribuering krävs inte men uppskattas. Det är förbjudet att sälja eller distribuera filer fristående i oförändrad form, och innehåll med igenkännbara varumärken får inte användas kommersiellt. Användaren ansvarar själv för eventuella tredjepartsrättigheter — [Pixabay License Summary](https://pixabay.com/service/license/); [Pixabay Terms](https://pixabay.com/service/terms/)
- **Pixabay API:** Har endpoints bara för bilder (`/api/`) och video (`/api/videos/`), inte för ljud. Gränsen är 100 anrop per 60 s, svar ska cachas i 24 h och systematisk massnedladdning är inte tillåten — [Pixabay API docs](https://pixabay.com/api/docs/)
- Pixabay-musik kan ge Content ID-anspråk på YouTube. Det framgår av en tredjepartsblogg och är inte verifierat hos Pixabay — [Mubert-blogg](https://mubert.com/blog/pixabay-music-licence-content-id-claims)
- **YouTube Audio Library:** Finns bara i YouTube Studio och laddas ner manuellt som MP3. Spår under YouTubes standardlicens kräver ingen attribuering, medan CC-spår kräver credit i beskrivningen. Sidan säger inget om användning utanför YouTube — [YouTube Help](https://support.google.com/youtube/answer/3376882)
- **Incompetech (Kevin MacLeod):** Musiken är CC BY 4.0. Credit ska ange Kevin MacLeod, incompetech.com och spårets titel, och placeras där tittaren lätt hittar den. Där credit inte går att ge, till exempel i TV- eller radioreklam, finns en betald Standard License — [Incompetech FAQ](https://incompetech.com/music/royalty-free/faq.html)
- **Uppbeat:** Gratisplanen ger "3 free downloads". Det framgår inte om det gäller per månad eller totalt. Gratisplanen avser individuellt bruk på egna kanaler, medan "commercial digital use" kräver Pro eller Business — [Uppbeat pricing](https://uppbeat.io/pricing); licenstexter: [Basic](https://uppbeat.io/uppbeat-basic-license)
- **Free Music Archive / ccMixter:** Båda har musik under olika CC-licenser som varierar per spår (BY, BY-SA, BY-NC och så vidare) — [CC: music communities](https://creativecommons.org/about/music-communities/); [CC wiki: FMA](https://wiki.creativecommons.org/wiki/Free_Music_Archive). Nuvarande status för FMA:s API och ägarskap 2026 är inte verifierat.

### Inferences
- I den dagliga molnkörningen är de flesta webbplatser blockerade, men pip, npm och GitHub fungerar. Musiken behöver därför finnas i förväg, antingen som uppladdade assets i artefakten (max 32 MiB per fil) eller i ett repo.
- För en privat app är attribuering enkel att lösa, till exempel med en "Musik: …"-rad i videokortet. Då fungerar både CC BY (Incompetech, många FMA/ccMixter-spår) och Pixabay.

### Gaps
- Inget officiellt API för automatisk nedladdning av musik hittades hos Pixabay, YouTube, Incompetech eller Uppbeat.
- Om FMA:s API eller dataset (t.ex. forskningsdatasetet "fma" på GitHub) får användas för detta är inte kontrollerat.

## (a3) Regler i Sverige/EU (Stim m.m.): privat kontra offentlig användning

### Takeaway
Stim licensierar offentligt framförande och tillgängliggörande, till exempel musik i verksamheter och online. Stims egna sidor säger inget om helt privat bruk. En app som bara ägaren själv använder är sannolikt privat bruk, men det är en tolkning och inte bekräftat. Delas videorna publikt, till exempel på TikTok eller Instagram, eller används de kommersiellt, gäller licensvillkoren för respektive spår och plattform.

### Cited Findings
- Stim: den som spelar musik i en verksamhet behöver Stim-licens, och vilken licens som krävs beror på verksamhet och användning — [Stim: Music license – how it works](https://stim.se/en/music-license-how-it-works); översikt: [stim.se/en/license](https://stim.se/en/license)
- Stim har en AI-licens som gäller kopiering av musik för att träna AI-tjänster. Licensen omfattar även att distribuera genererad output, men inte storskalig reklam eller TV/film, som kräver separat avtal — [Stim FAQ: AI-licens](https://www.stim.se/en/faq/ai/what-is-included-in-stims-ai-license)
- Enligt 12 § URL är det som regel tillåtet att framställa ett eller några få exemplar för privat bruk, och den som bara visar klipp privat är skyddad. Undantaget kräver laglig förlaga (det gäller inte kopior från olovliga källor). Svaret är från 2018 och kan vara inaktuellt — [Lawline](https://lawline.se/answers/privat-bruk-av-upphovsrattsligt-skyddat-material-samt-ensamratten-till-exemplarframstallning); lagtext: [URL 1960:729 (riksdagen)](https://data.riksdagen.se/dokument/sfs-1960-729.html)
- Det rättsliga läget i EU för AI-musik är i rörelse, med GEMA mot Suno i München som exempel (ej lagakraftvunnen) — [The Next Web](https://thenextweb.com/news/google-lyria-3-5-gemini-app-api-music-generation-gema-suno-munich-ruling-deezer-uploads)

### Inferences
- Musik under royaltyfri licens eller CC-licens, alltså inte Stim-repertoar, kräver normalt ingen Stim-licens. Licensvillkoren hos källan styr. Detta är en tolkning och inte sagt av Stim.
- Om artefakten delas med andra eller görs publik är det inte längre privat bruk. Då behöver varje spår ha en licens som tillåter det.

### Gaps
- Någon Stim-sida om privata appar eller webbsidor utan publik hittades inte.
- Ingen juridisk källa från 2026 om offentligt tillgängliggörande (2 § URL) för en delad artefakt hittades.

## (b) Gratis videomontage: ffmpeg, Remotion, MoviePy, Motion Canvas/Revideo, i webbläsaren, filstorlekar

### Takeaway
Ren ffmpeg (zoompan för Ken Burns, xfade för övergångar, overlay för friläggningar, drawtext för text) räcker och är snabbt på CPU. Ett 15 s klipp i 1080x1920 renderades på cirka 5 s på 2 vCPU. MoviePy (MIT), Revideo (MIT) och Motion Canvas (MIT) är gratis. Remotion är gratis för individer. I webbläsaren kan man animera friläggningar med CSS/Canvas och exportera med WebCodecs via Mediabunny (MPL-2.0) eller ffmpeg.wasm (MIT). Filstorleken styrs i praktiken av bitrate-tak: med 4 Mbit/s blir 15 s högst cirka 7,5 MB.

### Cited Findings
- Molnmiljöns ffmpeg 6.1.1 har filtren `zoompan`, `xfade`, `drawtext` och `overlay`. Det verifierades lokalt med `ffmpeg -filters`, och filtren beskrivs i [ffmpeg filters docs](https://ffmpeg.org/ffmpeg-filters.html) (sidan hämtades inte i denna session).
- **Remotion:** Gratis för individer (även kommersiellt), för organisationer med upp till 3 personer och för ideella föreningar. Company License kostar 25 USD/mån per skapare. "Automators" betalar 0,01 USD per rendering med minst 100 USD/mån — [Remotion License FAQ](https://www.remotion.dev/docs/license/faq.md). npm-paketet `remotion` 4.0.549 uppdaterades 2026-12-07 (npm-registret).
- **Licenser enligt pip/npm-registren (kontrollerat 2026-12-12):** MoviePy 2.2.1 är MIT ([PyPI](https://pypi.org/project/moviepy/)). @revideo/core 0.11.0 är MIT, senast ändrat 2026-07-10. @motion-canvas/core 3.17.2 är MIT, senast ändrat 2025-02, alltså inte särskilt aktivt. @ffmpeg/ffmpeg (ffmpeg.wasm) 0.12.15 är MIT, senast 2025-04. mediabunny 1.66.7 är MPL-2.0, ändrat 2026-12-10 och alltså aktivt.
- **Egna mätningar** i molnmiljön (2 vCPU, libx264 preset medium, AAC 128k, 30 fps, 1080x1920, zoompan på 2x uppskalad bild):
  - 15 s, ren packshot-liknande bild (vit bakgrund och mjuk form), CRF 23: **0,42 MB**, renderat på cirka **5 s**.
  - 15 s, extremt detaljrik syntetisk bild (fraktal), CRF 23 utan tak: 57,8 MB. Med CRF 28: 26,2 MB.
  - Samma fraktal med `-crf 23 -maxrate 4M -bufsize 8M`: **4,8 MB**.
  - Två bilder med brus, zoom och xfade, CRF 23 utan tak: 75 MB. Det är ett värsta fall, eftersom bruset gör varje bildruta unik.
  - Slutsats: storleken beror mycket på innehållet. Ett bitrate-tak (t.ex. 3–5 Mbit/s) gör storleken förutsägbar och ligger långt under artefaktens gräns på 32 MiB.
- **TikToks rekommendationer:** Vertikalt 9:16, minst 720p, hook inom de första 6 sekunderna och erbjudandet inom de första 3 sekunderna. Text bör visas med 5–10 ord per sekund, man bör använda ljud eller musik och hålla sig inom UI-säkerhetszonen. Sidan anger ingen rekommenderad total längd — [TikTok Ads: Creative best practices](https://ads.tiktok.com/help/article/creative-best-practices?lang=en). Fler underlag finns i [TikTok Creative Codes (PDF)](https://ads.tiktok.com/business/library/Creative_Codes_ENG.pdf) (ej hämtad).

### Inferences
- **Pipeline för ett plagg:** packshot → zoompan (långsam inzoomning, 3–5 s per bild) → xfade → drawtext med plaggnamn → musik med `afade` in/ut, klippt till hel takt. Takten kan räknas fram från BPM som lagras ihop med varje spår.
- **Pipeline för en outfit:** friläggningar placeras med `overlay` och tidsstyrda uttryck (t.ex. `enable='between(t,a,b)'` och x/y som funktion av t), så att plaggen "flyger in" till en flat-lay ett i taget i takt med musiken. Med 3–7 plagg på 0,5–1 takt vardera blir det naturligt 8–15 s.
- **I webbläsaren:** samma flat-lay-animation går att göra live med CSS transforms eller Canvas direkt i artefakten, utan att någon video lagras. Med "story-format" (swipe mellan plagg) och en `<audio>`-spelare behövs ingen rendering alls. Export till MP4 kan vid behov göras med Mediabunny (WebCodecs).
- zoompan ger ofta "darr" om man inte skalar upp bilden först. Uppskalningen i mätningen ovan är en vanlig motåtgärd, men källan är inte verifierad i denna session.

### Gaps
- Inga oberoende studier (Meta eller TikTok) om optimal längd för modevideor med just produktbilder hittades. TikToks sida anger ingen längd.
- Metas creative guidance för Reels hämtades inte.
- Licensfilerna för Revideo och Motion Canvas på GitHub kunde inte läsas: GitHub-API:t nekade åtkomst till dessa repon i den här schemalagda körningen. Licenserna ovan kommer från npm-registret.
- Webbläsarstöd för WebCodecs-kodning (H.264) i Safari 2026 är inte kontrollerat.
