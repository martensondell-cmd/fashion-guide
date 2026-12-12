# fashion-guide

Stilguide, AI-video och research för appen **The Fashion Stylist** (Mårtens personliga stylist-agent, artefakt-slug `34b607f4-f2d9-4425-9024-9cd77cee2e97`).

Flyttat hit 12 december 2026 från grenen `claude/stilguide-ai-video-research` i `martensondell-cmd/loparkompisen`. Historiken (tre commits) följde med.

## Innehåll

| Sökväg | Vad |
|---|---|
| `stylistvideo/stylistvideo.py` | Gör videoklipp: lägen `flatlay`, `plagg` och `fashn`, plus funktionen `lagg_musik`. |
| `stylistvideo/README.md` | Featurekort: datafält (`video`, `video_typ`, `video_ai`, `video_still`, `video_skapad`, `video_krediter`, `veckans`), FASHN-taket och arbetsflödet. |
| `bildvisning/README.md` | Featurekort: hela produkten i bild, liknande bild (`bild_snarlik`) och helskärm. |
| `aibas/README.md` | Featurekort: AI-bas – kort video av personen (`profil/aibas`) som bas för FASHN-bild och film. |
| `stylistvideo/musik/` | Musikförrådet. `spar.json` = `[{fil, bpm, stamning, profil, kalla, licens}]`. Spåren görs med Suno i en vanlig chatt. |
| `reports/` | Rapport: AI-video och en fångande stilguide. |
| `research_notes/` | Underlag till rapporten. |

## Så används det av schemalagda körningar

Den schemalagda uppgiften **"The Fashion Stylist · daglig jakt"** (steg 4B) klonar det här repot, gren `main`:

```
git clone --depth 1 https://github.com/martensondell-cmd/fashion-guide
```

Saknar körningen åtkomst lägger den själv till repot med `add_repo` (owner `martensondell-cmd`, repo `fashion-guide`).

## Vidareutveckling

- Lägg nya features under en egen mapp och skriv ett featurekort (README) med data, sökvägar och fält.
- Uppdatera prompten för den schemalagda uppgiften i samma veva, så att ingen feature blir liggande oanvänd.
