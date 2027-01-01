"""Previas do mundo sem abrir o editor: mapa visto de cima e horizonte em perspectiva."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from numba import njit
from config import *
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(AQUI, "..", "dados"); SAI = sys.argv[1]
d = np.load(os.path.join(D, "mundo.npz")); J = json.load(open(os.path.join(D, "mundo.json"))); h = d["h"]; M = d["M"]; sub = d["sub"]; ag = np.nan_to_num(d["agua"], nan=-999)
COR = np.array([(112, 138, 74), (96, 112, 62), (124, 98, 70), (84, 74, 58), (122, 118, 130), (98, 95, 110), (196, 182, 142), (86, 116, 66), (206, 206, 214), (140, 136, 138)], float)
gz, gx = np.gradient(h, CEL); n = np.dstack([-gx, np.ones_like(h), -gz]); n /= np.linalg.norm(n, axis=2)[..., None]
sol = np.array([-.55, .62, -.56]); sol /= np.linalg.norm(sol); luz = np.clip((n * sol).sum(2), 0, 1)
img = COR[M] * (.42 + .78 * luz)[..., None]; pr = np.clip((ag - h) / 14, 0, 1)[..., None]
img = np.where(sub[..., None], np.array([70, 142, 146]) * (1 - .55 * pr), img)
sup = np.where(sub, ag, h)
if "mapa" in sys.argv:
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im); f = lambda v: (v + LADO / 2) / CEL
    for k, r in J["reservas"].items():
        x, z, R = f(r["x"]), f(r["z"]), r["raio"] / CEL; dr.ellipse([x - R, z - R, x + R, z + R], outline=(255, 230, 120), width=2); dr.text((x - 22, z - 5), k.replace("Masmorra", "M"), fill=(255, 255, 255))
    for q in J["quedas"]: x, z = f(q["x"]), f(q["z"]); dr.ellipse([x - 4, z - 4, x + 4, z + 4], fill=(255, 80, 80)); dr.text((x + 6, z - 5), str(round(q["topo"] - q["base"])), fill=(255, 210, 210))
    im.save(os.path.join(SAI, "mapa.png"))

@njit
def voar(h, img, px, py, pz, yaw, W, H, hor, esc, fov):
    o = np.zeros((H, W, 3)); ceu1 = np.array([126., 164., 196.]); ceu2 = np.array([222., 222., 210.])
    for y in range(H): t = min(1., y / (hor + 30)); o[y] = ceu1 * (1 - t) + ceu2 * t
    n = h.shape[0]
    for x in range(W):
        a = yaw + np.arctan((x / W - .5) * 2 * np.tan(fov / 2)); cs = np.cos(a - yaw); sx, sz = np.sin(a), -np.cos(a); y0 = H; t = 5.
        while t < 3600:
            i, j = int((pz + sz * t + 2048) / 4), int((px + sx * t + 2048) / 4)
            if i < 0 or j < 0 or i >= n or j >= n: break
            y = int((py - h[i, j]) / (t * cs) * esc + hor)
            if y < y0:
                f = 1 - np.exp(-t / 2600.)
                for k in range(max(y, 0), y0): o[k, x] = img[i, j] * (1 - f) + np.array([196., 206., 208.]) * f
                y0 = max(y, 0)
                if y0 == 0: break
            t += max(1.5, t * .004)
    return o
VISTAS = {"arena_norte": (0, 60, 20, 0, 9), "lago": (-250, 1560, 30, -35, 20), "leste": (900, -60, 30, 75, 8), "alto": (-900, 1900, 420, 30, -60), "floresta": (-560, 300, 30, -75, 12), "serra": (200, -900, 40, -10, 30)}
fr = []
for k, (x, z, alt, yaw, hor) in VISTAS.items():
    g = sup[int((z + 2048) / 4), int((x + 2048) / 4)]
    fr.append(voar(sup.astype(np.float64), img.astype(np.float64), float(x), float(g + alt), float(z), np.radians(yaw), 800, 420, 200 + hor, 620., np.radians(66)))
if "vistas" in sys.argv: Image.fromarray(np.clip(np.vstack([np.hstack(fr[i:i + 2]) for i in range(0, 6, 2)]), 0, 255).astype(np.uint8)).save(os.path.join(SAI, "vistas.jpg"), quality=88)
