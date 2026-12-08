"""Magazyn wysokiego składowania – równość posadzki + ochrona regałów (3 zdjęcia, płynny ruch)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import benon_motion as bm
P = os.path.join(bm.REPO, "social", "2026-12-08_magazyn-wysokiego-skladowania")
M = lambda n: os.path.join(P, "materialy", n)
os.makedirs(bm.WORK, exist_ok=True)
bm.FPS = 60   # zdjęcia: płynny ruch w 60 kl./s
# (zdjęcie, czas, zoom od/do, środek kadru od/do)
SHOTS = [("hala_regaly.jpg",     7.0, (1.22, 1.28), (0.50, 0.70), (0.70, 0.70)),   # panorama: wózki → regały
         ("odbojnica.jpg",       4.8, (1.00, 1.08), (0.45, 0.55), (0.45, 0.58)),
         ("odbojnica_detal.jpg", 4.8, (1.10, 1.00), (0.50, 0.55), (0.50, 0.52))]
tl = bm.Timeline([s[1] for s in SHOTS])
def base():
    parts = [bm.still_smooth(M(f), i, d, z=z, c0=c0, c1=c1) for i, (f, d, z, c0, c1) in enumerate(SHOTS)]
    bm.assemble(parts, tl, f"{bm.WORK}/base_magazyn.mp4")
s0, s1, s2 = tl.starts[:3]
ITEMS = [
    lambda L, t: bm.caption(L, t, s0 + 0.2, s0 + 3.3, "MAGAZYN WYSOKIEGO SKŁADOWANIA", ["Posadzka pod", "regały i wózki"], None, big=92),
    lambda L, t: bm.caption(L, t, s0 + 3.5, tl.E(0), "RÓWNOŚĆ POSADZKI", ["Bardzo wysoka", "dokładność"], "dopasowana do wózków wysokiego składowania"),
    lambda L, t: bm.caption(L, t, s1 + 0.2, tl.E(1), "OCHRONA REGAŁÓW", ["Odbojnica", "z drewnianych belek"], "chroni regały przed uderzeniami wózków"),
    lambda L, t: bm.caption(L, t, s2 + 0.2, tl.E(2), "DETAL", ["Tanio", "i skutecznie"], "stalowe słupki kotwione do posadzki", big=96),
]
END = ("", "")
if __name__ == "__main__":
    if "base" in sys.argv: base()
    b = f"{bm.WORK}/base_magazyn.mp4"
    if "preview" in sys.argv: bm.preview(b, tl, ITEMS, *END, f"{bm.WORK}/pv_magazyn.jpg", [2.0, 5.5, s1 + 2.0, s2 + 2.0, tl.total - 0.3])
    if "export" in sys.argv: bm.export(b, tl, ITEMS, *END, os.path.join(P, "benon_magazyn.mp4"), "mag", grad_bottom=0.75)
