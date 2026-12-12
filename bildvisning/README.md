# Bildvisning – hela produkten, liknande bild och helskärm

Featurekort. Tillagd 12 december 2026 på Mårtens begäran.

## Vad den gör

| Del | Vad som händer |
|---|---|
| Hela produkten | Appen beskär aldrig produktbilder eller klipp (`object-fit: contain` på pins, närbilder, plaggbitar och video). Körningen väljer bara bilder där hela plagget syns: packshot först, annars märkets modellbild i helfigur. Närbilder och detaljbilder används inte. |
| Liknande bild | Går butikens foto inte att hitta eller ladda ned visas en bild på ett snarlikt plagg (samma typ, färg och form) med etiketten "Liknande bild – inte exakt plagget" och en förklarande rad. |
| Helskärm | Tryck på en bild eller ett klipp så öppnas det i helskärm (svart bakgrund, ✕ eller Esc stänger). I flödet spelar ▶-knappen klippet direkt i helskärm. |

## Datamodell

Samma fält för alla profiler; för andra profiler än "jag" ligger dokumenten under `p/<personid>/`.

- `forslag/<id>.bild` – asset-id för produktbilden.
- `forslag/<id>.bild_kalla` – `"butik"`, `"butik (modellbild – hela plagget syns)"` eller `"snarlik produkt (<märke>)"`.
- `forslag/<id>.bild_snarlik` – `true` när bilden visar ett snarlikt plagg.
- `forslag/<id>.bild_snarlik_not` – en mening: varför, vad bilden visar och vilket plagg man faktiskt köper.
- `forslag/<id>.bild_url` – butikens egen bildadress. Sätts aldrig från en liknande bild.

Regler: en liknande bild får aldrig `bild_fri`, används aldrig i flatlay-, plagg- eller FASHN-klipp, och byts mot butikens riktiga bild så snart den går att hämta (då tas `bild_snarlik` och `bild_snarlik_not` bort).

## Appen (index.html)

- CSS: `.vid`, `.pz img`, `.dimg img` → `object-fit: contain`; klasserna `.fsov`, `.fsx`, `.fsnot`, `.fsbtn`, `.snarlik`.
- JS: `helskarm(id, typ, not)` öppnar överlägget; en klicklyssnare i capture-fasen fångar alla element med `data-fs` (asset-id), `data-fst` (`v` video, `i` bild) och `data-fsnot` (text). `snl(f)` ritar etiketten, `snlNot(f)` ger texten. `vid()` har inga inbyggda kontroller på plats längre; trycket öppnar helskärm.
- Bakåtkompatibelt: förslag utan de nya fälten visas som förut.

## Så snappas den upp av körningar

"The Fashion Stylist · daglig jakt" (steg 3, PRODUKTBILD och LIKNANDE BILD): kontrollerar med Read att hela plagget syns, byter ut närbilder (högst 6 per körning) och sätter fälten ovan. Dagboken nämner vilka liknande bilder som använts och varför.

## Kända blockerade bildkällor (12 dec)

`image.hm.com`, `lp2.hm.com` och `image-resizing.booztcdn.com` svarar 403 från körningens nätverk. `media.cos.com`, `media.arket.com` och `img01.ztat.net` fungerar.

