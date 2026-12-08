"""Beton architektoniczny zewnętrzny – alternatywa dla kostki (2 zdjęcia, płynny ruch)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benon_motion as bm
P = os.path.join(bm.REPO, "social", "2026-12-08_beton-architektoniczny")
M = lambda n: os.path.join(P, "materialy", n)
os.makedirs(bm.WORK, exist_ok=True)
bm.FPS = 60   # zdjęcia: płynny ruch w 60 kl./s
# (zdjęcie, czas, zoom od/do, środek kadru od/do) – kadr na nawierzchni
SHOTS = [("chodnik.jpg", 6.2, (1.00, 1.12), (0.47, 0.56), (0.47, 0.60)),
         ("taras.jpg",   6.6, (1.12, 1.00), (0.42, 0.62), (0.46, 0.58))]
tl = bm.Timeline([s[1] for s in SHOTS])
def base():
    parts = [bm.still_smooth(M(f), i, d, z=z, c0=c0, c1=c1) for i, (f, d, z, c0, c1) in enumerate(SHOTS)]
    bm.assemble(parts, tl, f"{bm.WORK}/base_beton_arch.mp4")
s0, s1 = tl.starts[0], tl.starts[1]
ITEMS = [
    lambda L, t: bm.caption(L, t, s0 + 0.2, s0 + 2.9, "ZAMIAST KOSTKI BETONOWEJ I GRANITOWEJ", ["Beton", "architektoniczny"], "nawierzchnie zewnętrzne", big=96),
    lambda L, t: bm.caption(L, t, s0 + 3.1, tl.E(0), "ZASTOSOWANIE", ["Chodniki", "i tarasy"], "wylewane na miejscu, w jednym kolorze"),
    lambda L, t: bm.caption(L, t, s1 + 0.2, s1 + 3.2, "WYGLĄD", ["Jednolita", "powierzchnia"], "bez setek fug między kostkami"),
    lambda L, t: bm.caption(L, t, s1 + 3.4, tl.E(1), "DETALE", ["Dylatacje", "i odwodnienie liniowe"], "zaplanowane razem z nawierzchnią", big=80),
]
END = ("", "")
if __name__ == "__main__":
    if "base" in sys.argv: base()
    b = f"{bm.WORK}/base_beton_arch.mp4"
    if "preview" in sys.argv: bm.preview(b, tl, ITEMS, *END, f"{bm.WORK}/pv_beton_arch.jpg", [1.8, 4.8, s1 + 2.0, s1 + 5.2, tl.total - 0.3])
    if "export" in sys.argv: bm.export(b, tl, ITEMS, *END, os.path.join(P, "benon_beton-architektoniczny.mp4"), "barch", grad_bottom=0.8)
