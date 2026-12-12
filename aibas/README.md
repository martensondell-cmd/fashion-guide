# AI-bas – en kort video av personen som bas för AI-bild och AI-film

Featurekort. Tillagd 12 december 2026 på Mårtens begäran.

## Vad den gör

Varje profil kan ladda upp en kort video av sig själv under **Profil → Din AI-bas**. Med personens godkännande plockar körningen ut en stillbild ur videon och använder den som Image 1 i FASHN, så att AI-bilden och AI-filmen av veckans look visar personen själv i stället för en påhittad modell.

## Krav på videon

- 5–15 sekunder, högst 30 MB (spela in i 1080p, inte 4K).
- Helfigur från huvud till fötter, rakt framifrån, sedan ett långsamt varv.
- Bra ljus, enkel bakgrund, ingen annan i bild. Neutrala, ganska nära kläder.
- Bara personen i videon får ladda upp och godkänna den. Barn får aldrig förekomma.

## Datamodell

Dokumentet `profil/aibas` (för andra profiler `p/<personid>/profil/aibas`), separat från `profil/jag` så att det inte skrivs över när svaren sparas.

| Fält | Vad |
|---|---|
| `video` | asset-id för videon |
| `samtycke` | `true` när personen bockat i godkännandet |
| `samtycke_tid` | ISO-tid för godkännandet |
| `typ`, `storlek`, `uppdaterad` | filtyp, byte, ISO-tid för uppladdningen |
| `ram` | asset-id för stillbilden körningen valt ut |
| `ram_skapad` | datum då rutan valdes |

På outfits: `video_aibas: true` när personens AI-bas användes.

## Appen (index.html)

`visaAiBas()` (bladet), `sparaAB()` (skriver dokumentet), `AB()` (läser det), `abSam()` (raden i menyn). Uppladdning via `assets.upload`, borttagning raderar videon, rutan och dokumentet. Menyknappen `data-act="aibas"` finns i båda profilvyerna.

## Så snappas den upp av körningar

"The Fashion Stylist · daglig jakt", steg 4B (AI-BAS och FASHN-KLIPP):

1. Använd bara om `video` finns och `samtycke === true`.
2. Saknas `ram`, eller är `uppdaterad` senare än `ram_skapad`: hämta videon med `read_asset`, plocka en skarp helfigursruta med ffmpeg, kontrollera med Read, ladda upp och sätt `ram`, `ram_skapad`.
3. Till FASHN skickas rutan som base64-data-URI (JPEG, högst 640 px, cirka 60 KB) som Image 1, plaggbilderna efter. Aldrig själva videon, aldrig en annan profils AI-bas.
4. Förhandsbilden kontrolleras (plagg och likhet) innan video görs. Taket på 2 FASHN-klipp per profil och ISO-vecka gäller.

## Integritet

Videon ligger privat i appen. Det enda som lämnar appen är en stillbild, och bara med personens eget godkännande. Allt som görs märks "AI-genererad". Godkännandet kan tas tillbaka och videon raderas när som helst.

## Kända begränsningar

- Rutan skickas nedskalad (base64 i verktygsanropet), vilket kan göra likheten sämre än med full upplösning.
- Videon själv används inte som rörelsereferens; FASHN-filmen görs från AI-stillbilden.
