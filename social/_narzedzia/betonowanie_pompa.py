"""Betonowanie dużej powierzchni posadzki pompą; pola dylatacyjne z profili Conecto."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benon_motion as bm
P = os.path.join(bm.REPO, "social", "2026-12-05_betonowanie-pompa-dylatacje")
M = lambda n: os.path.join(P, "materialy", n)
os.makedirs(bm.WORK, exist_ok=True)
bm.FPS = 60
# zdjęcia: (plik, czas, zoom od/do, środek od/do); nagranie: ("VIDEO", czas, od, do)
SHOTS = [("hangar_zewnatrz.jpg", 4.2, (1.10, 1.02), (0.66, 0.60), (0.66, 0.58)),
         ("pompa_folia.jpg",     4.6, (1.12, 1.18), (0.42, 0.62), (0.56, 0.62)),
         ("VIDEO",               4.0, 1.5, 5.5),
         ("hala_wysiegnik.jpg",  5.0, (1.00, 1.07), (0.40, 0.60), (0.44, 0.62)),
         ("pompa_betonowoz.jpg", 4.6, (1.12, 1.18), (0.40, 0.60), (0.58, 0.58))]
tl = bm.Timeline([s[1] for s in SHOTS])
def base():
    parts = []
    for i, s in enumerate(SHOTS):
        if s[0] == "VIDEO":
            # poziome nagranie 848x478: pionowy wycinek z wolnym przesuwem, potem standardowy najazd
            vp = f"{bm.WORK}/pompa_pion.mp4"
            bm.run("-ss", str(s[2]), "-t", str(s[3] - s[2]), "-i", M("nagranie.mp4"), "-vf",
                   "crop=268:478:'190+70*t/4':0,hqdn3d=2:2:3:3,scale=1080:-2:flags=lanczos,unsharp=5:5:0.6",
                   "-an", "-c:v", "libx264", "-crf", "12", "-preset", "fast", vp)
            parts.append(bm.clip_video(vp, i, s[1], 0, s[1], 1.0, (1.0, 1.04), c0=(0.5, 0.5)))
        else:
            f, d, z, c0, c1 = s; parts.append(bm.still_smooth(M(f), i, d, z=z, c0=c0, c1=c1))
    bm.assemble(parts, tl, f"{bm.WORK}/base_pompa.mp4")
T, E = tl.T, tl.E
import numpy as np
from PIL import Image
_ys = np.arange(bm.H); _a = np.clip(1 - np.abs(_ys - 820) / 330, 0, 1) ** 0.8 * 0.62
_band = np.zeros((bm.H, bm.W, 4), np.uint8); _band[..., :3] = 8; _band[..., 3] = (_a * 255).astype(np.uint8)[:, None]
BAND = Image.fromarray(_band, "RGBA")
def band(L, t, t0, t1):
    """Przyciemnienie pod napisem umieszczonym wyżej (na jasnym tle okien)."""
    a = bm.fade_ab(t, t0 - 0.3, t1 + 0.3, 0.6, 0.6)
    if a > 0: L.alpha_composite(bm.with_alpha(BAND, a))
ITEMS = [
    lambda L, t: band(L, t, T(3), E(3)),
    lambda L, t: bm.caption(L, t, T(0), E(0), "REALIZACJA BENON", ["Betonowanie", "dużej posadzki"], "z użyciem pompy do betonu", big=88),
    lambda L, t: bm.caption(L, t, T(1), E(1), "POMPA DO BETONU", ["Wysięgnik", "nad całą halą"], "beton podawany bezpośrednio na pole"),
    lambda L, t: bm.caption(L, t, T(2), E(2), "NA BUDOWIE", ["Betonowanie", "w toku"], "beton podawany na wyznaczone pola"),
    lambda L, t: bm.caption(L, t, T(3), E(3), "PROFILE DYLATACYJNE CONECTO", ["Chronią krawędzie", "pól posadzki"], "dyble przenoszą obciążenia między polami", y=700, big=80),
    lambda L, t: bm.caption(L, t, T(4), E(4), "LOGISTYKA", ["Pompa", "i betonowozy"], "beton dostarczany prosto do pompy"),
]
END = ("", "")
if __name__ == "__main__":
    if "base" in sys.argv: base()
    b = f"{bm.WORK}/base_pompa.mp4"
    if "preview" in sys.argv: bm.preview(b, tl, ITEMS, *END, f"{bm.WORK}/pv_pompa.jpg", [T(0) + 1.5, T(1) + 1.8, T(2) + 1.5, T(3) + 2.0, T(4) + 2.0, tl.total - 0.3])
    if "export" in sys.argv: bm.export(b, tl, ITEMS, *END, os.path.join(P, "benon_betonowanie-pompa.mp4"), "pompa", grad_bottom=0.75)
