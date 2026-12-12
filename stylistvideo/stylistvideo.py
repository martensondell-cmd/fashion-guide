#!/usr/bin/env python3
"""Videoklipp till appen The Fashion Stylist.

Tre lägen:
  flatlay  Gratis. De frilagda plaggen i en outfit flyger in ett i taget i takt
           med musiken och lägger sig som en flatlay. Plaggen återges exakt.
  plagg    Gratis. Ett enskilt plagg: långsam zoom på produktbilden med namn och pris.
  fashn    Betalt (FASHN API, kräver miljövariabeln FASHN_API_KEY och att
           api.fashn.ai, cdn.fashn.ai och media.fashn.ai är tillåtna domäner).
           Plaggen sätts på en AI-modell (Agent Images, högst 6 bilder) och
           bilden animeras (image-to-video, 5 s). Musik läggs på efteråt.

Alla klipp blir 1080x1920 (9:16), H.264 med bitrate-tak (högst cirka 7,5 MB
för 15 s) och AAC-ljud om en musikfil anges. Se README.md i samma mapp.
"""
import argparse
import base64
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

from PIL import Image, ImageDraw, ImageFont

B, H = 1080, 1920
FPS = 30
BAKGRUND = (239, 233, 226)  # appens "board"-färg #efe9e2
BLACK = (14, 13, 13)
ROUGE = (179, 18, 46)
FONTMAPP = "/usr/share/fonts/truetype/google-fonts/ofl"
SERIF_I = os.path.join(FONTMAPP, "cardo", "Cardo-Italic.ttf")
SANS = os.path.join(FONTMAPP, "dmsans", "DMSans[opsz,wght].ttf")
AI_ETIKETT = "AI-genererad"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def text_center(draw, y, text, fnt, fill):
    if not text:
        return
    w = draw.textlength(text, font=fnt)
    draw.text(((B - w) / 2, y), text, font=fnt, fill=fill)


def wrap(draw, text, fnt, maxw):
    ord_, rader, rad = text.split(), [], ""
    for o in ord_:
        prov = (rad + " " + o).strip()
        if draw.textlength(prov, font=fnt) <= maxw:
            rad = prov
        else:
            if rad:
                rader.append(rad)
            rad = o
    if rad:
        rader.append(rad)
    return rader


def koda(frames_dir, antal, ut, musik=None, sekunder=None):
    """Kodar PNG-ramar till mp4 med bitrate-tak och valfri musik med fade-out."""
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
           "-i", os.path.join(frames_dir, "f%05d.png")]
    if musik:
        cmd += ["-i", musik]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
            "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart"]
    if musik:
        dur = sekunder or antal / FPS
        cmd += ["-c:a", "aac", "-b:a", "128k", "-shortest",
                "-af", f"afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 1.2):.2f}:d=1.2"]
    cmd.append(ut)
    subprocess.run(cmd, check=True)


def lagg_musik(video, musik, ut):
    """Lägger musik på en färdig video (ersätter eventuellt eget ljud)."""
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
        capture_output=True, text=True, check=True).stdout.strip() or 0)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", musik,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
                    "-af", f"afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 1.2):.2f}:d=1.2",
                    "-shortest", "-movflags", "+faststart", ut], check=True)


def ladda(path, maxw, maxh):
    im = Image.open(path).convert("RGBA")
    im.thumbnail((maxw, maxh), Image.LANCZOS)
    return im


def rutnat(n):
    """Rutor för n plagg i en 9:16-yta under rubriken (som appens flatlay)."""
    top, botten, pad = 330, 1700, 30
    cols = 1 if n <= 1 else 2 if n <= 4 else 3
    rows = math.ceil(n / cols)
    cw = (B - pad * (cols + 1)) / cols
    ch = (botten - top - pad * (rows + 1)) / rows
    rutor = []
    for i in range(n):
        r, c = divmod(i, cols)
        i_rad = min(cols, n - r * cols)
        off = (cols - i_rad) * (cw + pad) / 2
        x = pad + off + c * (cw + pad)
        y = top + pad + r * (ch + pad)
        rutor.append((x, y, cw, ch))
    return rutor


def flatlay(args):
    bilder = args.bilder[:7]
    n = len(bilder)
    takt = 60.0 / args.bpm if args.bpm else 0.6
    # ett plagg per taktslag (två slag om takten är snabb), sedan vila
    steg = takt * (2 if takt < 0.5 else 1)
    sekunder = args.sekunder or round(1.0 + n * steg + 3.5, 2)
    antal = int(sekunder * FPS)
    rutor = rutnat(n)
    plagg = [ladda(p, int(r[2] * 0.92), int(r[3] * 0.92)) for p, r in zip(bilder, rutor)]
    f_titel, f_sub, f_pris, f_small = font(SERIF_I, 86), font(SANS, 38), font(SANS, 44), font(SANS, 28)
    with tempfile.TemporaryDirectory() as tmp:
        for f in range(antal):
            t = f / FPS
            ram = Image.new("RGBA", (B, H), BAKGRUND + (255,))
            d = ImageDraw.Draw(ram)
            a = ease_out(t / 0.8)
            col = tuple(int(BAKGRUND[k] + (BLACK[k] - BAKGRUND[k]) * a) for k in range(3))
            rader = wrap(d, args.titel, f_titel, B - 140)[:2]
            for i, rad in enumerate(rader):
                text_center(d, 120 + i * 96, rad, f_titel, col)
            if args.undertitel:
                text_center(d, 130 + len(rader) * 96, args.undertitel, f_sub, col)
            for i, (im, (x, y, cw, ch)) in enumerate(zip(plagg, rutor)):
                start = 0.9 + i * steg
                p = ease_out((t - start) / 0.55)
                if p <= 0:
                    continue
                cx = x + (cw - im.width) / 2
                cy = y + (ch - im.height) / 2 + (1 - p) * 140
                lager = im
                if p < 1:
                    alpha = lager.getchannel("A").point(lambda v, p=p: int(v * p))
                    lager = lager.copy()
                    lager.putalpha(alpha)
                skugga = Image.new("RGBA", lager.size, (0, 0, 0, 0))
                skugga.putalpha(lager.getchannel("A").point(lambda v: int(v * 0.18)))
                ram.alpha_composite(skugga, (int(cx + 8), int(cy + 12)))
                ram.alpha_composite(lager, (int(cx), int(cy)))
            slut = 0.9 + n * steg
            if args.pris and t > slut:
                p = ease_out((t - slut) / 0.5)
                tag = f"{args.pris}"
                w = d.textlength(tag, font=f_pris) + 60
                x0, y0 = B - w - 60, 1730 + (1 - p) * 40
                d.polygon([(x0, y0 + 40), (x0 + 22, y0), (x0 + w, y0), (x0 + w, y0 + 80),
                           (x0 + 22, y0 + 80)], fill=BLACK)
                d.text((x0 + 40, y0 + 14), tag, font=f_pris, fill=(255, 255, 255))
            d.text((60, H - 70), "The Fashion Stylist", font=f_small, fill=(95, 90, 87))
            ram.convert("RGB").save(os.path.join(tmp, f"f{f + 1:05d}.png"), compress_level=1)
        koda(tmp, antal, args.ut, args.musik, sekunder)
    print(json.dumps({"ut": args.ut, "sekunder": sekunder, "plagg": n}))


def plagg_klipp(args):
    sekunder = args.sekunder or 8.0
    antal = int(sekunder * FPS)
    im = Image.open(args.bild).convert("RGB")
    f_titel, f_sub, f_pris, f_small = font(SERIF_I, 74), font(SANS, 38), font(SANS, 52), font(SANS, 28)
    yta_w, yta_h = B - 120, 1250
    bas = im.copy()
    bas.thumbnail((int(yta_w * 1.12), int(yta_h * 1.12)), Image.LANCZOS)
    with tempfile.TemporaryDirectory() as tmp:
        for f in range(antal):
            t = f / FPS
            ram = Image.new("RGB", (B, H), (244, 242, 239))
            z = 1.0 + 0.08 * (t / sekunder)
            w, h = int(bas.width * z / 1.12), int(bas.height * z / 1.12)
            bild = bas.resize((w, h), Image.LANCZOS)
            ram.paste(bild, ((B - w) // 2, 170 + (yta_h - h) // 2))
            d = ImageDraw.Draw(ram)
            p = ease_out((t - 0.6) / 0.7)
            if p > 0:
                y = 1480 + (1 - p) * 40
                rader = wrap(d, args.titel, f_titel, B - 140)[:2]
                for i, rad in enumerate(rader):
                    text_center(d, y + i * 84, rad, f_titel, BLACK)
                if args.undertitel:
                    text_center(d, y + len(rader) * 84 + 6, args.undertitel, f_sub, (95, 90, 87))
            if args.pris and t > 1.4:
                p = ease_out((t - 1.4) / 0.5)
                tag = args.pris
                w2 = d.textlength(tag, font=f_pris) + 64
                x0, y0 = B - w2 - 60, 90 + (1 - p) * 30
                d.polygon([(x0, y0 + 44), (x0 + 24, y0), (x0 + w2, y0), (x0 + w2, y0 + 88),
                           (x0 + 24, y0 + 88)], fill=ROUGE if args.rea else BLACK)
                d.text((x0 + 42, y0 + 14), tag, font=f_pris, fill=(255, 255, 255))
            d.text((60, H - 70), "The Fashion Stylist", font=f_small, fill=(95, 90, 87))
            ram.save(os.path.join(tmp, f"f{f + 1:05d}.png"), compress_level=1)
        koda(tmp, antal, args.ut, args.musik, sekunder)
    print(json.dumps({"ut": args.ut, "sekunder": sekunder}))


# ---------- FASHN ----------
API = "https://api.fashn.ai"


def fashn_req(method, path, body=None, timeout=120):
    key = os.environ.get("FASHN_API_KEY")
    if not key:
        sys.exit("FASHN_API_KEY saknas. Lägg in nyckeln som miljövariabel i molnmiljöns inställningar.")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode()), r.headers.get("x-fashn-credits-used")
    except urllib.error.HTTPError as e:
        sys.exit(f"FASHN {path} gav HTTP {e.code}: {e.read().decode()[:500]}")
    except urllib.error.URLError as e:
        sys.exit(f"FASHN gick inte att nå ({e.reason}). Är api.fashn.ai tillåten i nätverksinställningarna?")


def data_uri(path, maxsida=1400):
    im = Image.open(path)
    im.thumbnail((maxsida, maxsida), Image.LANCZOS)
    fmt = "PNG" if im.mode in ("RGBA", "LA", "P") else "JPEG"
    if fmt == "JPEG":
        im = im.convert("RGB")
    import io
    buf = io.BytesIO()
    im.save(buf, fmt, quality=90)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


def ladda_ner(url, ut):
    if url.startswith("data:"):
        with open(ut, "wb") as f:
            f.write(base64.b64decode(url.split(",", 1)[1]))
        return
    with urllib.request.urlopen(url, timeout=300) as r, open(ut, "wb") as f:
        f.write(r.read())


def fashn(args):
    bilder = args.bilder[:6]
    vem = args.modell or "en vuxen modell"
    beskr = "; ".join(f"bild {i + 1}: {b}" for i, b in enumerate(args.beskrivning or [])) or ""
    prompt = (f"Fotorealistisk helkroppsbild av {vem} som bär exakt plaggen på bilderna, "
              f"tillsammans som en outfit, med oförändrade färger, mönster och detaljer. {beskr} "
              f"Ljus, lugn studiomiljö i varm off-white, mjukt dagsljus, redaktionell modebild. "
              f"Inga logotyper, ingen text, ingen känd person.")
    if args.extra:
        prompt += " " + args.extra
    res, _ = fashn_req("POST", "/v1/agent/images", {
        "prompt": prompt, "images": [data_uri(p) for p in bilder],
        "aspect_ratio": "9:16", "resolution": "1k"}, timeout=1900)
    kr = sum(p.get("credits_used") or 0 for p in res.get("predictions", []))
    url = next((r for p in res.get("predictions", []) if p.get("status") == "completed"
                and p.get("tool") == "generate-image" for r in p.get("results", [])), None)
    if not url:
        sys.exit("FASHN gav ingen bild: " + json.dumps(res)[:800])
    still = os.path.splitext(args.ut)[0] + "-still.png"
    ladda_ner(url, still)
    if args.bara_bild:
        print(json.dumps({"still": still, "krediter": kr}))
        return
    job, _ = fashn_req("POST", "/v1/run", {"model_name": "image-to-video", "inputs": {
        "image": data_uri(still, 1600), "duration": args.langd, "resolution": args.upplosning,
        "prompt": args.rorelse or ""}})
    jid = job.get("id")
    if not jid:
        sys.exit("FASHN startade ingen video: " + json.dumps(job)[:500])
    for _ in range(180):
        time.sleep(5)
        st, used = fashn_req("GET", f"/v1/status/{jid}")
        if st.get("status") == "completed":
            break
        if st.get("status") == "failed":
            sys.exit("FASHN-videon misslyckades: " + json.dumps(st.get("error")))
    else:
        sys.exit("FASHN-videon blev inte klar inom 15 minuter")
    rå = os.path.splitext(args.ut)[0] + "-raw.mp4"
    ladda_ner(st["output"][0], rå)
    # skala till 1080x1920 med bitrate-tak och liten AI-etikett (EU AI Act art. 50)
    filt = (f"scale={B}:{H}:force_original_aspect_ratio=decrease,pad={B}:{H}:(ow-iw)/2:(oh-ih)/2:color=0xefe9e2,"
            f"drawtext=fontfile='{SANS}':text='{AI_ETIKETT}':fontsize=30:fontcolor=white@0.85:"
            f"box=1:boxcolor=black@0.35:boxborderw=10:x=40:y=40")
    tmp_ut = os.path.splitext(args.ut)[0] + "-v.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", rå, "-vf", filt, "-an",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "4M",
                    "-bufsize", "8M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_ut], check=True)
    if args.musik:
        lagg_musik(tmp_ut, args.musik, args.ut)
        os.remove(tmp_ut)
    else:
        os.replace(tmp_ut, args.ut)
    os.remove(rå)
    print(json.dumps({"ut": args.ut, "still": still, "krediter_bild": kr, "krediter_video": used}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="lage", required=True)

    a = sub.add_parser("flatlay", help="Gratis outfitklipp av frilagda plagg")
    a.add_argument("--bilder", nargs="+", required=True, help="Frilagda PNG:er, överdel först")
    a.add_argument("--titel", required=True)
    a.add_argument("--undertitel", default="")
    a.add_argument("--pris", default="", help="t.ex. '7 100 kr'")
    a.add_argument("--musik")
    a.add_argument("--bpm", type=float, default=0)
    a.add_argument("--sekunder", type=float)
    a.add_argument("--ut", required=True)
    a.set_defaults(fn=flatlay)

    p = sub.add_parser("plagg", help="Gratis klipp av ett plagg")
    p.add_argument("--bild", required=True, help="Produktbild (packshot)")
    p.add_argument("--titel", required=True)
    p.add_argument("--undertitel", default="")
    p.add_argument("--pris", default="")
    p.add_argument("--rea", action="store_true")
    p.add_argument("--musik")
    p.add_argument("--sekunder", type=float)
    p.add_argument("--ut", required=True)
    p.set_defaults(fn=plagg_klipp)

    f = sub.add_parser("fashn", help="Betalt: outfit på AI-modell + 5 s video (FASHN)")
    f.add_argument("--bilder", nargs="+", required=True, help="Produktbilder/frilagda, högst 6")
    f.add_argument("--beskrivning", nargs="*", help="Kort beskrivning per bild, i samma ordning")
    f.add_argument("--modell", help="t.ex. 'en man i 45-årsåldern, 190 cm'")
    f.add_argument("--extra", help="Extra instruktion till bilden")
    f.add_argument("--rorelse", help="Kort rörelse för videon, gärna tomt")
    f.add_argument("--langd", type=int, choices=[5, 10], default=5)
    f.add_argument("--upplosning", choices=["480p", "720p", "1080p"], default="720p")
    f.add_argument("--bara-bild", action="store_true")
    f.add_argument("--musik")
    f.add_argument("--ut", required=True)
    f.set_defaults(fn=fashn)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
