# Stylistvideo – videoklipp i The Fashion Stylist

Featurekort enligt färdigheten *feature-livscykel*. Tillagd 12 december 2026 på Mårtens begäran ("Kör på FASHN", Suno-konto för musik).

## Vad den gör

Gör korta videoklipp i 9:16 av plagg och outfits för appen The Fashion Stylist
(artefakt `34b607f4-f2d9-4425-9024-9cd77cee2e97`) och visar dem i appen.

| Läge | Kostnad | Vad som händer |
|---|---|---|
| `flatlay` | Gratis | Outfitens frilagda plagg (`bild_fri`) flyger in ett i taget i takt med musiken och lägger sig som en flatlay med titel och pris. Plaggen återges exakt. |
| `plagg` | Gratis | Ett plagg: långsam zoom på produktbilden (`bild`) med namn, märke och pris (röd prislapp vid rea). |
| `fashn` | Betalt, cirka 11 FASHN-krediter (≈0,80 USD) per klipp | FASHN-kopplingen (`generate_images` + `generate_videos`) sätter upp till 6 plagg på en AI-modell (1k, 9:16) och gör 5 s video i 720p. Klippet får etiketten "AI-genererad". Reservväg: läget `fashn` i skriptet med `FASHN_API_KEY`. |

Alla klipp: 1080×1920, H.264, CRF 23 med tak 4 Mbit/s (högst cirka 7,5 MB för 15 s), AAC 128k om musik anges, fade in/ut på ljudet.

## Datamodell i appen

Samma fält för båda profilerna; för andra profiler än "jag" ligger dokumenten under `p/<personid>/`.

- `outfits/<id>.video` – asset-id för ett mp4-klipp. Visas i stället för flatlay-bilden.
- `outfits/<id>.video_typ` – `"flatlay"` | `"fashn"`.
- `outfits/<id>.video_ai` – `true` när klippet är AI-genererat (visar etiketten "AI-genererad").
- `outfits/<id>.video_still` – asset-id för FASHN:s stillbild (valfritt).
- `outfits/<id>.veckans` – ISO-vecka, t.ex. `"2026-W50"`. Looks med aktuell vecka visas överst på Idag under "Veckans look".
- `outfits/<id>.video_fashn_url`, `video_fashn_still_url`, `video_fashn_utgar`, `video_krediter` – FASHN-länkar när klippet inte kunde sparas i appen (giltiga 3 dagar).
- `forslag/<id>.video`, `video_typ` (`"plagg"` | `"fashn"`), `video_ai` – samma för enskilda plagg.
- `forslag/<id>.bild_url` – butikens publika bildadress, indata till FASHN.

Appen (index.html): funktionerna `vid()`, `veckaNu()` och visningen i `outfitScr`, `pinOutfit`, `plaggScr`, `pinPlagg` och `vIdag`. I flödet visas ett stillastående klipp med ▶; i närbilden spelas det upp ljudlöst i loop med kontroller. Användare med "minska rörelse" får ingen autouppspelning.

## Musik

Förråd i `stylistvideo/musik/` med `spar.json`: en lista med `{fil, bpm, stamning, profil, kalla, licens, skapad}`.
Spåren görs en gång med Suno (via Suno-kopplingen i en chatt) och sparas här, så att de dagliga körningarna inte behöver anropa Suno.
Spåren är för privat bruk i appen. Delas klipp offentligt gäller Suno:s villkor för Mårtens plan.

Saknas musik blir klippen ljudlösa.

## Inkoppling och förutsättningar

- **Suno:** egen koppling på claude.ai: Anpassa → Kopplingar → + → Lägg till egen koppling, namn "Suno", URL `https://api.suno.com/mcp`, logga in med Suno-kontot. Kräver inga nycklar.
- **FASHN:** egen koppling på claude.ai, URL `https://api.fashn.ai/mcp`, OAuth (ansluten 12 dec). Drar API-krediter (provklipp 12 dec: bild 1 + video 10 krediter). Indata: butikernas publika bild-URL:er (`forslag.bild_url`) eller base64-data-URI.
- **Nätverk:** resultaten levereras på `media.fashn.ai`/`cdn.fashn.ai` och raderas efter 3 dagar. Domänerna måste tillåtas under Inställningar → Funktioner för att klippen ska kunna sparas i appen; annars sparas länken i `video_fashn_url` med `video_fashn_utgar`.
- **Kopplingar i körningen:** FASHN och Suno måste finnas i den schemalagda uppgiftens egna kopplingar.
- **Tak:** högst 2 FASHN-klipp per profil och ISO-vecka (Mårtens beslut 12 dec, cirka 3 USD i veckan för två profiler). Under 15 krediter görs inga FASHN-klipp. Ändras bara av Mårten.

## Så snappas den upp av körningar

Den schemalagda uppgiften "The Fashion Stylist · daglig jakt" (`trig_01SuDK2cELK9uPDaJEjh2TFc`) har ett videosteg:

1. Väljer veckans looks (`veckans`) per profil på måndagar, eller om veckan saknar sådana.
2. Gör `flatlay`-klipp av nya outfits och `plagg`-klipp av nya rea- eller kvalitetsplagg, gratis.
3. Gör `fashn`-klipp av veckans looks via FASHN-kopplingen, inom taket. Annars `flatlay` och en rad i dagboken om vad som saknas.
4. Laddar upp klippen med `upload_asset` och sätter fälten ovan.

Körningens feature-kontroll jämför appens fält med prompten och skriver i dagboken om något nytt saknas.

## Utveckling och underhåll

- **Invarianter:** profilernas data blandas aldrig; inga riktiga ansikten utan personens eget samtycke; inga minderåriga; FASHN-klipp märks alltid "AI-genererad"; inga pris eller länkar som inte verifierats samma dag.
- **Bakåtkompatibilitet:** outfits och plagg utan `video` visas som förut.
- **Test:** `python3 stylistvideo.py flatlay --bilder a.png b.png c.png --titel Test --ut /tmp/t.mp4` och titta på en ruta med ffmpeg. Efter ändring i appen: plocka ut skriptet ur index.html och kör `node --check`.
- **Borttagning:** ta bort fälten ovan, funktionerna i appen och videosteget i körningen. Asset-filerna raderas med `delete_asset`.

## Användning

```
python3 stylistvideo.py flatlay --bilder kavaj.png trojan.png byxa.png --titel "Kavaj och ballong" \
  --undertitel "Skarp kreatör · Jobbet" --pris "6 414 kr" --musik musik/lugn-96.mp3 --bpm 96 --ut ut.mp4
python3 stylistvideo.py plagg --bild packshot.jpg --titel "Enkelknäppt kavaj i ull" --undertitel "COS" --pris "3 250 kr" --ut ut.mp4
FASHN_API_KEY=... python3 stylistvideo.py fashn --bilder kavaj.png skjorta.png byxa.png skor.png \
  --modell "en man i 45-årsåldern, 190 cm, smal" --musik musik/lugn-96.mp3 --ut ut.mp4
```
