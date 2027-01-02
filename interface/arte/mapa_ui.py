"""Desenha o mapa do minimapa visto de cima com os dados reais (relevo, agua, material do solo e plantas).    saida: ../imagens/mapa.png (1024 = 4096 studs, norte para cima)"""
import os, json, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, zoom, distance_transform_edt as edt
import pintar_ui as U; P = U.P; rgb = P.rgb; B = os.path.join(U.A, "..", "..", "mundo")
Z = np.load(f"{B}/natureza/saida/voxel.npz"); h, ag, M = Z["h"].astype(float), Z["agua"], Z["M"]; D = np.load(f"{B}/natureza/saida/plantas.npz", allow_pickle=True); nomes, D = D["nomes"], D["D"]; E = 2; N = 1024 * E; zo = lambda a, o=1: zoom(a, E, order=o)
COR = ["#8fb267", "#7d9a58", "#a88a68", "#7f6c5c", "#8c869c", "#77718c", "#d8c79a", "#7f9f62", "#e6e9f2", "#9d95a6"]; c = np.stack([rgb(q) for q in COR])[M]; c = np.stack([gf(zo(c[..., k]), 1.6) for k in range(3)], -1)
H = gf(zo(h), 1.2); gy, gx = np.gradient(H, 4 / E); n = np.stack([-gx, -gy, np.ones_like(H) * 1.1], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); luz = (n * np.array([-.55, -.60, .58])).sum(-1); luz = np.clip(luz / .58, .25, 1.55); passo = np.round(luz * 5) / 5; luz = luz * .5 + passo * .5      # luz em degraus, como desenho
alto = np.clip((H - 40) / 330, 0, 1); c = c * (.62 + .44 * luz)[..., None]; c = P.mix(c, rgb("#dfe3f0") * np.ones(3), np.clip((H - 330) / 130, 0, .75) * (luz > .8)); c = c * (.90 + .16 * alto)[..., None]
cont = np.abs(((H / 40) % 1) - .5) * 40 / np.maximum(np.hypot(gx, gy), .03) < 1.3; c = np.where((cont & (np.hypot(gx, gy) < 1.2))[..., None], c * .90, c)
# copas: bolinhas com sombra, na cor da especie
im = np.zeros((N, N)); tom = np.zeros((N, N, 3)); som = np.zeros((N, N)); arv = [str(q) for q in nomes]; r = np.random.default_rng(4); print(len(arv), arv[:96])
def raio(nm):
    s = nm.lower()
    if any(k in s for k in ("pinh", "carv", "salg", "betul", "bord", "arvore", "ancest", "cipreste", "abeto", "olmo", "freixo")): return 15 if "ancest" in s else 9
    return 0
T = {"pinh": "#4f7f68", "abeto": "#4a7a70", "salg": "#8fae5a", "betul": "#c9a94e", "bord": "#c9694a", "ancest": "#5f9a5c"}
ordem = np.argsort(D[:, 3]); yy, xx = np.mgrid[-24:25, -24:25]
for k in ordem:
    i, x, y, z, a, e, _ = D[k]; nm = arv[int(i)]; R_ = raio(nm) * e / 4 * E * 1.15
    if R_ < 1: continue
    u, v = (x + 2048) / 4 * E, (z + 2048) / 4 * E; iu, iv = int(u), int(v)
    if not (26 < iu < N - 26 and 26 < iv < N - 26): continue
    q = rgb(next((w for t_, w in T.items() if t_ in nm.lower()), "#6a9a55")) * r.uniform(.90, 1.08); d = np.hypot(xx - (u - iu), yy - (v - iv)); ds = np.hypot(xx - (u - iu) - R_ * .35, yy - (v - iv) - R_ * .5); F = (slice(iv - 24, iv + 25), slice(iu - 24, iu + 25)); c[F] *= (1 - .34 * np.clip(R_ + .5 - ds, 0, 1))[..., None]; m = np.clip(R_ + .5 - d, 0, 1)[..., None]; L = (.80 + .42 * np.clip(-(xx + yy * 1.2) / (R_ * 2.2) + .25, -.4, .8))[..., None]; c[F] = c[F] * (1 - m) + q * L * m * np.where(d > R_ - .9, .74, 1)[..., None] + 0
# agua com beira clara e traco escuro
A = np.isfinite(ag) & (np.nan_to_num(ag, nan=-9e9) > h); w = gf(zo(A.astype(float)), 1.3); Wm = w > .5; d = edt(Wm); df = edt(~Wm); agua = P.mapa(np.clip(d / 26, 0, 1), (0, "#a6dfe0"), (.14, "#5fb9c4"), (.5, "#3f95aa"), (1, "#2f7590")); onda = np.sin(d * .55 + 2 * np.sin(np.mgrid[0:N, 0:N][1] / 37)) > .93; agua = np.where((onda & (d > 6) & (d < 40))[..., None], agua * 1.12, agua)
c = np.where(((df > 0) & (df < 2.6))[..., None], rgb("#3a3346"), c); k = np.clip((w - .44) / .12, 0, 1)[..., None]; c = c * (1 - k) + agua * k
# praca clara onde cada cidade vai ficar e anel da arena
for nm, s in json.load(open(f"{B}/dados/mundo.json"))["reservas"].items():
    x, z, R_ = s["x"], s["z"], s["raio"]; g = np.hypot(np.mgrid[0:N, 0:N][1] - (x + 2048) / 4 * E, np.mgrid[0:N, 0:N][0] - (z + 2048) / 4 * E) * 4 / E; masm = nm.startswith("Masmorra")
    if masm: continue
    c = np.where((g < R_ * .62)[..., None], c * .55 + rgb("#cbb389") * .45, c); c = np.where((np.abs(g - R_ * .62) < 5)[..., None], rgb("#4a3b3a") * .8 + c * .2, c)
    if nm == "Arena": c = np.where((np.abs(g - R_ * .42) < 9)[..., None], rgb("#a86a4a"), c); c = np.where((g < R_ * .36)[..., None], rgb("#dcc596") * (.96 + .04 * luz[..., None]), c)
c = np.clip(c, 0, 1); y = c.mean(-1, keepdims=True); c = np.clip(y + (c - y) * .84, 0, 1); c = c * np.array([1.04, .99, .93]); q = (np.clip(c, 0, 1) * 255 + .5).astype("u1"); Image.fromarray(q).resize((1024, 1024), Image.LANCZOS).save(f"{U.SAI}/mapa.png", optimize=True)
