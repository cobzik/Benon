"""Benon – karuzele zdjęć 1080×1350 (Instagram / Facebook, zwykłe posty).

Użycie:  python3 karuzele.py [nazwa ...]   (bez argumentów: wszystkie)
Każda karuzela trafia do  <folder projektu>/karuzela/01.jpg, 02.jpg, ...
Styl jak w filmach: logo w lewym górnym rogu, żółty akcent, same fakty,
na końcu plansza z danymi firmy.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benon_motion as bm
from benon_motion import F, FB, FBo, FSB, FXB, YEL, WHITE, DARK

W, H = 1080, 1350
S = os.path.join(bm.REPO, "social")
WORK = bm.WORK; os.makedirs(WORK, exist_ok=True)

def frame(src, t):
    """Klatka z nagrania (dla realizacji, z których mamy tylko film)."""
    o = f"{WORK}/kar_{os.path.basename(src)}_{t}.png"
    bm.run("-ss", str(t), "-i", src, "-frames:v", "1", o); return o

def cover(src, z=1.0, c=(0.5, 0.5)):
    im = Image.open(src).convert("RGB")
    sc = max(W / im.width, H / im.height) * z
    if sc > 1.6: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS); sc /= 2   # słabe źródło: zapas
    w, h = im.width * sc, im.height * sc
    left = min(max(c[0] * w - W / 2, 0), w - W); top = min(max(c[1] * h - H / 2, 0), h - H)
    im = im.transform((W, H), Image.AFFINE, (1 / sc, 0, left / sc, 0, 1 / sc, top / sc), Image.BICUBIC)
    if sc > 1.4: im = im.filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = ImageEnhance.Contrast(im).enhance(1.05); return ImageEnhance.Color(im).enhance(1.08)

def vgrad(y0, y1, a0, a1):
    ys = np.arange(H); a = np.clip((ys - y0) / max(1, y1 - y0), 0, 1); a = a0 + (a1 - a0) * a ** 1.3
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = 8; g[..., 3] = (a * 255).astype(np.uint8)[:, None]
    return Image.fromarray(g, "RGBA")

_LG = {}
def logo(w):
    if w not in _LG: _LG[w] = bm.white_logo(w)
    return _LG[w]

def badge(d, k, n):
    s = f"{k} / {n}"; f = F(FSB, 30); tw = d.textlength(s, font=f)
    x1 = W - 56; x0 = x1 - tw - 40
    d.rounded_rectangle([x0, 58, x1, 108], radius=25, fill=(10, 12, 15, 120))
    d.text((x0 + 20, 83), s, font=f, fill=WHITE + (230,), anchor="lm")

def photo_slide(src, kicker, title, subs=(), z=1.0, c=(0.5, 0.5), first=False, k=1, n=1):
    im = cover(src, z, c).convert("RGBA")
    d0 = ImageDraw.Draw(im); x = 92; maxw = W - x - 80
    lines = title if isinstance(title, list) else [title]; subs = [subs] if isinstance(subs, str) else list(subs)
    big = 104 if first else 88
    size = min(big, *[bm.fit(d0, ln, FB, big, maxw).size for ln in lines]); tf = F(FB, size); lh = size * 1.08
    fs = min([42] + [bm.fit(d0, s_, FSB, 42, maxw).size for s_ in subs]); sf = F(FSB, fs)
    hb = 48 + len(lines) * lh + (16 + len(subs) * fs * 1.32 if subs else 0)
    y = H - 110 - hb
    im.alpha_composite(vgrad(y - 330, H, 0.0, 0.9)); im.alpha_composite(_topgrad())
    d = ImageDraw.Draw(im)
    lg = logo(220); im.alpha_composite(lg, (60, 62))
    badge(d, k, n)
    d.rectangle([x - 34, y + 4, x - 24, y + hb], fill=YEL + (255,))
    bm.text(d, (x, y), kicker, bm.fit(d, kicker, FBo, 30, maxw - 60), YEL, 1, spacing=4)
    yy = y + 48
    for ln in lines: bm.text(d, (x, yy), ln, tf, WHITE); yy += lh
    yy += 16
    for s_ in subs: bm.text(d, (x, yy), s_, sf, (235, 237, 240), 0.96); yy += fs * 1.32
    if first:   # strzałka: przesuń dalej
        cx, cy = W - 112, H - 130
        d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=YEL + (255,))
        d.line([(cx - 18, cy), (cx + 16, cy)], fill=DARK + (255,), width=7)
        d.line([(cx + 2, cy - 16), (cx + 18, cy), (cx + 2, cy + 16)], fill=DARK + (255,), width=7, joint="curve")
    return im.convert("RGB")

_TG = None
def _topgrad():
    global _TG
    if _TG is None: _TG = vgrad(0, 300, 0.5, 0.0)
    return _TG

def end_slide(k, n):
    ys = np.linspace(0, 1, H)[:, None]; xs = np.linspace(-1, 1, W)[None, :]
    r = np.sqrt(xs ** 2 + ((ys - 0.42) * 1.6) ** 2)
    base = np.clip(30 - 14 * r, 12, 30)
    arr = np.stack([base * 0.95, base, base * 1.12], -1).astype(np.uint8)
    im = Image.fromarray(arr, "RGB").convert("RGBA"); d = ImageDraw.Draw(im)
    lg = logo(760); im.alpha_composite(lg, ((W - lg.width) // 2, 340 - lg.height // 2))
    d.rectangle([(W - 480) // 2, 498, (W + 480) // 2, 504], fill=YEL + (255,))
    f = F(FSB, 46); items = ["Jesteśmy na rynku od 2000 roku", "Działamy na terenie całej Polski"]
    wmax = max(d.textlength(s_, font=f) for s_ in items); x0 = (W - (wmax + 64)) / 2
    for i, s_ in enumerate(items):
        y = 572 + 80 * i
        d.ellipse([x0, y + 4, x0 + 44, y + 48], fill=YEL + (255,))
        d.line([(x0 + 12, y + 27), (x0 + 19, y + 35), (x0 + 33, y + 18)], fill=DARK + (255,), width=5)
        bm.text(d, (x0 + 64, y + 2), s_, f, WHITE)
    fu = F(FB, 70); parts = [("www.", (150, 156, 168)), ("benon", YEL), (".com.pl", WHITE)]
    tw = sum(d.textlength(p_, font=fu) for p_, _ in parts); x = (W - tw) / 2; y = 800
    d.rounded_rectangle([x - 48, y - 26, x + tw + 48, y + 100], radius=63, fill=(28, 31, 37, 255), outline=YEL + (255,), width=4)
    for p_, c in parts: bm.text(d, (x, y), p_, fu, c); x += d.textlength(p_, font=fu)
    s_ = "tel. 781 555 519"; f2 = F(FXB, 56); w = d.textlength(s_, font=f2); bm.text(d, ((W - w) / 2, 972), s_, f2, WHITE)
    badge(d, k, n)
    return im.convert("RGB")

# ------------------------------------------------------------------ karuzele
def P(folder, *a): return os.path.join(S, folder, *a)
SOCH = "2026-11-20_sochaczew_plyta-400m2"; M45 = "2026-11-24_stp-mory_posadzki-45000m2"; M220 = "2026-11-24_stp-mory_hala-220m"
BARCH = "2026-12-08_beton-architektoniczny"; MAG = "2026-12-08_magazyn-wysokiego-skladowania"
POMPA = "2026-12-05_betonowanie-pompa-dylatacje"

def karuzele():
    mov = P(SOCH, "materialy", "nagranie_plac.mov")
    return {
    "stp-mory": (M45, [
        (P(M45, "materialy", "hala_01.jpg"), "METRO WARSZAWSKIE · STP MORY", ["45 000 m²", "posadzek"], ["hale obsługi taboru metra", "realizacja 2024–2026"], 1.0, (0.5, 0.62)),
        (P(M45, "materialy", "hala_07.jpg"), "TECHNOLOGIA", ["Posadzki DST"], ["beton utwardzany powierzchniowo", "system utwardzenia Bautech"], 1.0, (0.62, 0.5)),
        (P(M45, "materialy", "hala_05.jpg"), "BETON", ["C25/30", "z włóknami"], ["włókna kopolimerowe Bautech"], 1.0, (0.5, 0.62)),
        (P(M45, "materialy", "hala_03.jpg"), "ZAKRES", ["Projekt wykonawczy", "i wykonanie"], ["posadzki w halach obsługi taboru"], 1.0, (0.45, 0.5)),
        (P(M220, "materialy", "hala_220m_przed_betonowaniem.jpg"), "OBIEKT 220 m · PRZED BETONOWANIEM", ["12 godzin", "ciągłej pracy"], ["pompa i rurociąg z jednego ustawienia", "ok. 1 000 m² na długości 220 m"], 1.15, (0.5, 0.62)),
    ]),
    "sochaczew": (SOCH, [
        (frame(mov, 2.5), "PŁYTA FUNDAMENTOWA Z FUNKCJĄ POSADZKI", ["Hala 400 m²"], ["okolice Sochaczewa, listopad 2026"], 1.0, (0.62, 0.5)),
        (frame(mov, 7.5), "BETONOWANIE", ["2 godziny"], ["beton: Atrans"], 1.0, (0.5, 0.36)),
        (frame(mov, 25.0), "ZACIERANIE", ["15–20 godzin"], ["zacieraczki mechaniczne", "do uzyskania gładkiej powierzchni"], 1.0, (0.5, 0.45)),
    ]),
    "beton-architektoniczny": (BARCH, [
        (P(BARCH, "materialy", "chodnik.jpg"), "ZAMIAST KOSTKI BETONOWEJ I GRANITOWEJ", ["Beton", "architektoniczny"], ["chodniki i tarasy wylewane na miejscu"], 1.0, (0.5, 0.55)),
        (P(BARCH, "materialy", "taras.jpg"), "WYGLĄD", ["Jednolita", "powierzchnia"], ["bez fug między kostkami", "jeden kolor i jedna faktura"], 1.0, (0.5, 0.55)),
        (P(BARCH, "materialy", "taras.jpg"), "DETALE", ["Dylatacje", "i odwodnienie liniowe"], ["zaplanowane razem z nawierzchnią"], 1.35, (0.45, 0.6)),
    ]),
    "magazyn": (MAG, [
        (P(MAG, "materialy", "hala_regaly.jpg"), "MAGAZYN WYSOKIEGO SKŁADOWANIA", ["Posadzka pod", "regały i wózki"], ["realizacja Benon"], 1.0, (0.55, 0.62)),
        (P(MAG, "materialy", "hala_regaly.jpg"), "RÓWNOŚĆ POSADZKI", ["Bardzo wysoka", "dokładność"], ["dopasowana do wózków wysokiego składowania", "nierówności posadzki przenoszą się na maszt"], 1.25, (0.58, 0.66)),
        (P(MAG, "materialy", "odbojnica.jpg"), "OCHRONA REGAŁÓW", ["Odbojnica", "z drewnianych belek"], ["zabezpiecza regały przed uderzeniami wózków"], 1.0, (0.5, 0.5)),
        (P(MAG, "materialy", "odbojnica_detal.jpg"), "DETAL", ["Tanio", "i skutecznie"], ["belki osadzone w stalowych słupkach", "kotwionych do posadzki"], 1.0, (0.5, 0.5)),
    ]),
    "betonowanie-pompa": (POMPA, [
        (P(POMPA, "materialy", "pompa_folia.jpg"), "BETONOWANIE DUŻEJ POWIERZCHNI", ["Posadzka", "z pompy"], ["realizacja Benon"], 1.0, (0.45, 0.6)),
        (P(POMPA, "materialy", "hala_wysiegnik.jpg"), "POMPA DO BETONU", ["Wysięgnik", "nad całą halą"], ["beton trafia w każde miejsce", "bez wjeżdżania betonowozem na pole"], 1.0, (0.55, 0.5)),
        (P(POMPA, "materialy", "hala_wysiegnik.jpg"), "DYLATACJE · CZYM SĄ", ["Celowe przerwy", "w posadzce"], ["beton kurczy się i pracuje,", "dylatacja zapobiega przypadkowym pęknięciom"], 1.15, (0.32, 0.72)),
        (P(POMPA, "materialy", "hala_wysiegnik.jpg"), "PROFILE DYLATACYJNE CONECTO", ["Chronią", "krawędzie pól"], ["stalowe profile osadzone przed betonowaniem", "dyble przenoszą obciążenia między polami"], 1.35, (0.25, 0.78)),
        (P(POMPA, "materialy", "pompa_betonowoz.jpg"), "LOGISTYKA", ["Pompa", "i betonowozy"], ["beton dostarczany prosto do pompy"], 1.0, (0.55, 0.55)),
        (P(POMPA, "materialy", "hangar_zewnatrz.jpg"), "OBIEKT", ["Hala o dużej", "powierzchni"], ["posadzka wykonana przez Benon"], 1.0, (0.62, 0.55)),
    ]),
    }

def build(name, folder, slides):
    out = P(folder, "karuzela"); os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(os.path.join(out, f))
    n = len(slides) + 1
    for k, (src, kick, title, subs, z, c) in enumerate(slides, 1):
        photo_slide(src, kick, title, subs, z, c, first=(k == 1), k=k, n=n).save(f"{out}/{k:02d}.jpg", quality=93)
    end_slide(n, n).save(f"{out}/{n:02d}.jpg", quality=93)
    # podgląd dla Claude
    ims = [Image.open(f"{out}/{i:02d}.jpg").resize((270, 338)) for i in range(1, n + 1)]
    sh = Image.new("RGB", (270 * n, 338)); [sh.paste(im, (270 * i, 0)) for i, im in enumerate(ims)]
    sh.save(f"{WORK}/kar_{name}.jpg"); print("OK", name, n, "slajdów")

if __name__ == "__main__":
    K = karuzele()
    for name in (sys.argv[1:] or K):
        build(name, *K[name])
