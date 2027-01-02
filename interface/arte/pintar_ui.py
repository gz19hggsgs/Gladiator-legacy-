"""Pinta as molduras da interface (pedra, bronze, pergaminho, cobre) numa folha de 1024, mais os ladrilhos de pedra e pergaminho.
uso: python pintar_ui.py      saida: ../imagens/molduras.png, pedra.png, pergaminho.png e recortes.json"""
import os, sys, json, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{A}/../../mundo/natureza"); SAI = f"{A}/../imagens"
import pintar as P
S = 3; rgb = P.rgb; ESC = rgb("#1c1629"); R = np.random.default_rng(7)
GR = P.ruido(R, 14, 4); FI = P.ruido(R, 60, 3, 1, .25)      # manchas largas e riscos finos
CEL = P.planos(np.random.default_rng(3), 90, .5)[0]; CEL = (CEL - CEL.mean()) / CEL.std()

class Tela:
    def __init__(s, w, h): s.w, s.h = w, h; s.c = np.zeros((h * S, w * S, 3)); s.a = np.zeros((h * S, w * S)); s.y, s.x = np.mgrid[0:h * S, 0:w * S] / S + .5 / S
    def poli(s, pts):
        im = Image.new("L", (s.w * S, s.h * S)); ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=255); return np.asarray(im) > 127
    def disco(s, cx, cy, r): return np.hypot(s.x - cx, s.y - cy) < r
    def rect(s, x0, y0, x1, y1, ch=0, arred=0):
        if arred: q = np.hypot(np.maximum(np.abs(s.x - (x0 + x1) / 2) - (x1 - x0) / 2 + arred, 0), np.maximum(np.abs(s.y - (y0 + y1) / 2) - (y1 - y0) / 2 + arred, 0)); return q < arred
        return s.poli([(x0 + ch, y0), (x1 - ch, y0), (x1, y0 + ch), (x1, y1 - ch), (x1 - ch, y1), (x0 + ch, y1), (x0, y1 - ch), (x0, y0 + ch)])
    def poe(s, m, cor, op=1.):
        m = (gf(m.astype(float), .9) if m.dtype == bool else m) * op; cor = np.asarray(cor, float); a = m + s.a * (1 - m); s.c = (cor * m[..., None] + s.c * (s.a * (1 - m))[..., None]) / np.maximum(a, 1e-5)[..., None]; s.a = a
    def fora(s, m, e): return edt(~m) / S < e
    def traco(s, m, e=2.4, cor=ESC): s.poe(s.fora(m, e), cor)
    def sombra(s, m, dx=3, dy=5, op=.45, e=2.4): s.poe(np.roll(s.fora(m, e), (int(dy * S), int(dx * S)), (0, 1)), ESC, op)
    def peso(s, borda):
        """1 nos cantos, 0 nas faixas que esticam: a pintura nao borra quando a moldura cresce."""
        b = borda if isinstance(borda, tuple) else (borda, borda); q = lambda v, t, e: P.suave(e * .98, e * .62, np.minimum(v, t - v)); return np.maximum(q(s.x, s.w, b[0]), q(s.y, s.h, b[1])) if borda else np.ones_like(s.x)
    def chapa(s, m, cor, bisel=4., forca=.5, mancha=.16, risco=.10, borda=0, luz=(-.55, -.83), topo=.10, celula=0.):
        """Material com quina talhada: luz no alto, sombra embaixo, manchas e riscos de uso, fio claro gasto na beira."""
        cor = rgb(cor) if isinstance(cor, str) else cor; d = edt(m) / S; h = np.minimum(d, bisel); gy, gx = np.gradient(gf(h, S * .5)); gx, gy = gx * S, gy * S; l = -(gx * -luz[0] + gy * -luz[1]) * -1; w = s.peso(borda) if borda else 1.
        H, W = m.shape; g1, g2, g3 = GR[:H, :W], FI[:H, :W], CEL[:H, :W]; v = 1 - forca * (-l) * 1.0 if False else 1 + forca * (gx * .55 + gy * .83); v = v + (g1 - .5) * mancha * 2 * w + (g2 - .5) * risco * 2 * w + g3 * celula * w + topo * (.5 - s.y / s.h) * 2
        c = cor * v[..., None]; c = c + np.clip(v - 1.08, 0, .6)[..., None] * np.array([.30, .24, .14]); c = np.where((v < .9)[..., None], c * (1 - (.9 - v)[..., None] * np.array([.25, .30, .05])), c); s.poe(m, np.clip(c, 0, 1))
    def rebite(s, x, y, r, cor="#e6b565"): m = s.disco(x, y, r); s.traco(m, 1.8); s.chapa(m, cor, r * .9, .55, 0, 0)
    def gema(s, x, y, rx, ry, cor):
        pts = [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.radians(np.arange(22.5, 382, 45))]; m = s.poli(pts); s.traco(m, 2); s.chapa(m, cor, min(rx, ry) * .55, .55, 0, 0); i = s.poli([(x + .5 * (a - x), y + .5 * (b - y)) for a, b in pts]); s.poe(i, np.clip(rgb(cor) * 1.35 + .10, 0, 1)); s.poe(s.disco(x - rx * .32, y - ry * .38, max(1.3, rx * .2)), [1, 1, 1], .9)
    def sai(s): q = np.dstack([s.c * s.a[..., None], s.a]); q = q.reshape(s.h, S, s.w, S, 4).mean((1, 3)); a = q[..., 3]; c = np.where(a[..., None] > .002, q[..., :3] / np.maximum(a, .002)[..., None], ESC); return np.dstack([c, a])
F = np.zeros((1024, 1024, 4)); F[..., :3] = ESC; REC = {}
def guarda(nome, x, y, t, corte=None): F[y:y + t.h, x:x + t.w] = t.sai(); REC[nome] = dict(r=[x, y, t.w, t.h], **({"c": list(corte)} if corte else {}))
BRO, BRO2, OURO, COB, PED, PED2, VIN = "#b07a45", "#8a5c36", "#e0ab55", "#a9592f", "#5a5575", "#3a3650", "#7c2e33"
espelha = lambda f, w, h: [f(a, b) for a in (0, 1) for b in (0, 1)]

def janela():
    t = Tela(256, 256); o = t.rect(7, 6, 246, 243, 20); i = t.rect(24, 23, 229, 226, 12); an = o & ~i; t.sombra(an, 4, 7, .5); t.traco(an, 3); t.chapa(an, BRO, 5, .46, .22, .22, 84)
    d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 15, 0, 1) ** 1.6 * .62, 0), ESC); t.poe(i & (d < 2.2), ESC)
    g = an & (np.abs(edt(o) / S - 8.5) < 1.1); t.poe(g, rgb("#5b3a2a"), .8); t.poe(np.roll(g, int(1.4 * S), 0) & an, rgb("#f2cf94"), .35)
    for sx in (0, 1):
        for sy in (0, 1):
            f = lambda x, y: (253 - x if sx else x, 249 - y if sy else y); L = [(5, 26), (26, 5), (70, 5), (78, 15), (70, 26), (42, 26), (36, 32), (36, 32), (27, 42), (27, 70), (16, 78), (5, 70)]; m = t.poli([f(*q) for q in L]); t.traco(m, 2.6); t.chapa(m, OURO, 4.5, .5, .22, .16); t.rebite(*f(23, 23), 7.5, "#f3cf86"); t.rebite(*f(60, 15.5), 3.4, "#c98c4a"); t.rebite(*f(15.5, 60), 3.4, "#c98c4a")
    return t
def painel():
    t = Tela(128, 128); o = t.rect(5, 4, 121, 119, 11); i = t.rect(12, 11, 114, 112, 7); t.sombra(o & ~i, 3, 5, .42); t.traco(o & ~i, 2.4); t.chapa(o & ~i, BRO, 3, .5, .2, .16, 42); d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 8, 0, 1) ** 1.5 * .5, 0), ESC); t.poe(i & (d < 1.6), ESC)
    for sx in (0, 1):
        for sy in (0, 1): f = lambda x, y: (126 - x if sx else x, 123 - y if sy else y); m = t.poli([f(*q) for q in ((4, 15), (15, 4), (30, 4), (26, 13), (18, 13), (13, 18), (13, 26), (4, 30))]); t.traco(m, 2); t.chapa(m, OURO, 3, .5, .15, .1)
    return t
def slot():
    t = Tela(128, 128); o = t.rect(5, 5, 122, 121, 14); t.traco(o, 2.6); t.chapa(o, "#6b6486", 5, .42, .14, .08, 0, celula=.03); i = t.rect(16, 16, 111, 110, 9); t.chapa(i, "#2b2740", 7, -.55, .12, .05, 0, topo=-.12, celula=.03); d = edt(i) / S; t.poe(i & (d < 1.5), ESC)
    for x, y in ((14, 14), (113, 14), (14, 112), (113, 112)): t.rebite(x, y, 4, "#a8793f")
    return t
def anel(n=256, grosso=17, cor=BRO, pregos=True):
    t = Tela(n, n); c = n / 2 - 1; r = n / 2 - 8; o, i = t.disco(c, c - 1, r), t.disco(c, c - 1, r - grosso); t.sombra(o & ~i, 2, 5, .42); t.traco(o & ~i, 2.6); t.chapa(o & ~i, cor, 5, .5, .22, .18); e = np.abs(np.hypot(t.x - c, t.y - c + 1) - r + grosso * .5) < .9; t.poe(e, rgb("#5b3a2a"), .75)
    d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 10, 0, 1) ** 1.6 * .5, 0), ESC)
    if pregos:
        for a in range(0, 360, 90):
            q = np.radians(a); ux, uy = math.sin(q), -math.cos(q); px, py = -uy, ux; C = lambda u, v: (c + ux * u + px * v, c - 1 + uy * u + py * v); m = t.poli([C(r + 5, 0), C(r - 1, 13), C(r - grosso - 1, 9), C(r - grosso - 8, 0), C(r - grosso - 1, -9), C(r - 1, -13)]); t.traco(m, 2.4); t.chapa(m, OURO, 4, .5, .15, .1)
        for a in range(45, 405, 90): t.rebite(c + math.sin(np.radians(a)) * (r - grosso / 2), c - 1 - math.cos(np.radians(a)) * (r - grosso / 2), 5)
    return t
def medalhao():
    t = Tela(192, 192); c = 94; o, i = t.disco(c, c, 84), t.disco(c, c, 69); t.sombra(o & ~i, 2, 6, .45); t.traco(o & ~i, 2.8); t.chapa(o & ~i, BRO, 5, .5, .2, .16); t.poe(np.abs(np.hypot(t.x - c, t.y - c) - 76.5) < .9, rgb("#5b3a2a"), .75); d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 9, 0, 1) ** 1.6 * .55, 0), ESC); t.poe(i & (d < 1.8), ESC)
    for a in (45, 135, 225, 315):
        q = np.radians(a); ux, uy = math.sin(q), -math.cos(q); C = lambda u, v: (c + ux * u - uy * v, c + uy * u + ux * v); m = t.poli([C(90, 0), C(84, 10), C(68, 7), C(62, 0), C(68, -7), C(84, -10)]); t.traco(m, 2.2); t.chapa(m, OURO, 3.5, .5, .1, .1)
    return t
def brilho_anel(): t = Tela(192, 192); d = np.abs(np.hypot(t.x - 94, t.y - 94) - 77); t.poe(np.clip(np.exp(-(d / 8) ** 2) * .9 + np.exp(-(d / 2.6) ** 2), 0, 1), [1, 1, 1]); return t
def brilho(): t = Tela(128, 128); d = np.hypot(t.x - 64, t.y - 64) / 62; t.poe(np.clip(1 - d, 0, 1) ** 1.7, [1, 1, 1]); return t

RAR = [("Comum", "#8f8a9e"), ("Incomum", "#5f9f4c"), ("Raro", "#3f7fc4"), ("Epico", "#8a50c8"), ("Lendario", "#dd9422"), ("Mitico", "#c93a3f"), ("Ancestral", "#1f9a92"), ("Divino", "#f0d98c")]
def cartao(k):
    """Cartao de pergaminho. O recorte da moldura fica mais rico a cada raridade, para nao depender so da cor."""
    n, cor = RAR[k]; t = Tela(128, 128); ch = (4, 12, 16, 16, 18, 18, 20, 20)[k]; o = t.rect(6, 5, 120, 118, ch); i = t.rect(14, 13, 112, 110, max(2, ch - 5)); t.sombra(o, 3, 5, .45); t.traco(o, 2.6); t.chapa(o, cor, 4, .5, .16, .12)
    d = edt(i) / S; cent = np.hypot((t.x - 63) / 52, (t.y - 56) / 52); base = P.mix(rgb("#f4ead2") * np.ones((*t.x.shape, 3)), rgb(cor) * .55 + rgb("#e9dcc0") * .45, P.suave(.35, 1.25, cent) * (.35 if k == 0 else .85)); base = base * (1 + (GR[:384, :384] - .5) * .16 + CEL[:384, :384] * .012)[..., None]; t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / 5, 0, 1) * .40, 0), ESC); t.poe(i & (d < 1.5), ESC)
    c4 = lambda f: [f(lambda x, y, sx=sx, sy=sy: (126 - x if sx else x, 123 - y if sy else y)) for sx in (0, 1) for sy in (0, 1)]; claro = np.clip(rgb(cor) * 1.35 + .06, 0, 1)
    def pl(pts, c=claro, b=3.):
        def g(f): m = t.poli([f(*q) for q in pts]); t.traco(m, 2); t.chapa(m, c, b, .5, .1, .08)
        return g
    if k == 2: c4(lambda f: t.rebite(*f(15, 15), 5, claro))
    if k == 3: c4(pl([(4, 20), (20, 4), (34, 9), (20, 20), (9, 34)]))
    if k == 4: c4(pl([(3, 18), (18, 3), (40, 3), (33, 13), (21, 13), (13, 21), (13, 33), (3, 40)], rgb("#ffd06a"))); c4(lambda f: t.rebite(*f(14, 14), 4.5, "#fff0c0"))
    if k == 5: c4(pl([(2, 20), (20, 2), (46, 5), (26, 15), (15, 26), (5, 46)], rgb("#f0786a"))); c4(lambda f: t.gema(*f(15, 15), 6, 6, "#ffb13d"))
    if k == 6: c4(pl([(3, 22), (22, 3), (38, 3), (38, 11), (25, 11), (25, 18), (18, 25), (11, 25), (11, 38), (3, 38)], rgb("#c9a15a"))); [t.gema(x, y, a, b, "#5ff0e0") for x, y, a, b in ((63, 9, 9, 5), (63, 114, 9, 5), (10, 61, 5, 9), (116, 61, 5, 9))]
    if k == 7: c4(pl([(1, 24), (10, 10), (24, 1), (48, 3), (30, 13), (22, 15), (15, 22), (13, 30), (3, 48)], rgb("#fff3c8"))); c4(lambda f: t.gema(*f(14, 14), 6, 6, "#67e6e6")); t.gema(63, 9, 11, 6.5, "#67e6e6")
    return t
def botao(cor, aperta=False):
    t = Tela(192, 80); y = 5 if aperta else 0; o = t.rect(5, 5 + y, 185, 71, 9); t.sombra(o, 0, 2 if aperta else 4, .5, 2.6); t.traco(o, 2.6); esc = rgb(cor) * .52; t.chapa(o, esc, 3, .3, .1, .1, (44, 36)); f = t.rect(5, 5 + y, 185, 66 if aperta else 61, 9); t.chapa(f, rgb(cor) * (.90 if aperta else 1.0), 4.5, .42, .18, .16, (44, 36), topo=.13)
    d = edt(f) / S; t.poe(f & (np.abs(d - 7) < .8), np.clip(rgb(cor) * .62, 0, 1), .75); t.poe(np.roll(f & (np.abs(d - 7) < .8), int(1.2 * S), 0) & f, np.clip(rgb(cor) * 1.5 + .1, 0, 1), .30)
    for x in (16, 174): t.rebite(x, (5 + y + (66 if aperta else 61)) / 2, 3.6, np.clip(rgb(cor) * 1.45 + .12, 0, 1))
    return t
def aba(liga):
    t = Tela(192, 80); cor = "#e6d5ae" if liga else "#565070"; o = t.poli([(8, 79), (8, 18), (18, 7), (172, 7), (182, 18), (182, 79)]); t.traco(o, 2.6); t.chapa(o, cor, 4, .34, .12, .08, (44, 36)); d = edt(np.pad(o, ((0, 90), (0, 0)), mode="edge"))[:o.shape[0]] / S
    t.poe(o & (d < 5) & (d > 0), rgb(OURO if liga else "#857ca4") , .95); t.poe(o & (np.abs(d - 5.6) < .8), ESC, .55); return t
def faixa():
    t = Tela(320, 96); m = t.poli([(6, 47), (26, 12), (294, 12), (314, 47), (294, 82), (26, 82)]); t.sombra(m, 2, 6, .5); t.traco(m, 3); t.chapa(m, OURO, 4.5, .5, .2, .14, (92, 46)); i = t.poli([(16, 47), (32, 20), (288, 20), (304, 47), (288, 74), (32, 74)]); t.chapa(i, VIN, 4, -.35, .16, .14, (92, 46), topo=.14); d = edt(i) / S; t.poe(i & (d < 1.5), ESC); t.poe(i & (np.abs(d - 5) < .8), rgb("#d99a5a"), .6)
    for x in (27, 293): q = t.poli([(x - 9, 47), (x, 36), (x + 9, 47), (x, 58)]); t.traco(q, 2); t.chapa(q, "#f3cf86", 4, .5, 0, 0)
    return t
def barra():
    t = Tela(256, 56); o = t.poli([(4, 26), (16, 5), (238, 5), (250, 26), (238, 47), (16, 47)]); i = t.poli([(13, 26), (21, 12), (233, 12), (241, 26), (233, 40), (21, 40)]); t.sombra(o & ~i, 2, 4, .45); t.traco(o & ~i, 2.4); t.chapa(o & ~i, BRO, 3, .5, .18, .14, (52, 27)); d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 5, 0, 1) * .5, 0), ESC); t.poe(i & (d < 1.5), ESC)
    for x in (13, 241): q = t.poli([(x - 9, 26), (x, 13), (x + 9, 26), (x, 39)]); t.traco(q, 2); t.chapa(q, OURO, 4, .5, .1, 0)
    return t
def enche():
    t = Tela(128, 40); v = t.y / 40; c = np.where(v < .36, 1.0, np.where(v < .72, .84, .66)); c = gf(c, (S * 1.2, 0)); c = c * (1 + (GR[:120, :384] - .5) * .10 * t.peso((40, 400)))[...]; t.poe(np.ones_like(v), np.clip(c, 0, 1)[..., None] * np.ones(3)); return t
def tecla():
    t = Tela(64, 64); o = t.rect(5, 4, 58, 56, arred=10); t.sombra(o, 0, 3, .5); t.traco(o, 2.4); t.chapa(o, "#6a4a33", 2, .2, 0, 0); f = t.rect(5, 4, 58, 50, arred=10); t.chapa(f, "#f0e2c0", 4, .30, .08, .05, 22); return t
def puxador(): t = Tela(64, 64); m = t.poli([(32 + 25 * math.cos(a), 30 + 25 * math.sin(a)) for a in np.radians(np.arange(22.5, 382, 45))]); t.sombra(m, 1, 4, .5); t.traco(m, 2.6); t.chapa(m, OURO, 7, .5, .12, .1); t.gema(32, 30, 9, 9, "#67dfe6"); return t
def chave(liga):
    t = Tela(112, 56); o = t.poli([(4, 26), (18, 5), (92, 5), (106, 26), (92, 47), (18, 47)]); t.sombra(o, 1, 4, .45); t.traco(o, 2.6); t.chapa(o, BRO if liga else "#6b6486", 4, .5, .14, .1); i = t.poli([(13, 26), (22, 12), (88, 12), (97, 26), (88, 40), (22, 40)]); t.chapa(i, "#2b8f93" if liga else "#2b2740", 5, -.5, .1, 0); d = edt(i) / S; t.poe(i & (d < 1.5), ESC)
    x = 82 if liga else 28; m = t.poli([(x - 19, 26), (x, 3), (x + 19, 26), (x, 49)]); t.traco(m, 2.4); t.chapa(m, OURO if liga else "#a39dbb", 7, .5, .1, .1); return t
def divisor(): t = Tela(256, 24); m = t.poli([(4, 12), (110, 9.5), (110, 14.5)]) | t.poli([(252, 12), (146, 9.5), (146, 14.5)]); t.poe(np.roll(m, 2 * S, 0), rgb("#7c7597"), .35); t.poe(m, ESC, .8); q = t.poli([(114, 12), (128, 3), (142, 12), (128, 21)]); t.traco(q, 1.8); t.chapa(q, OURO, 4, .5, 0, 0); return t
def seta(): t = Tela(64, 64); m = t.poli([(31, 5), (52, 53), (31, 41), (10, 53)]); t.sombra(m, 1, 3, .5); t.traco(m, 4); t.chapa(m, "#67dfe6", 8, .45, 0, 0); t.poe(t.poli([(31, 5), (31, 41), (10, 53)]) & (edt(m) / S > 2), [1, 1, 1], .35); return t
def marco(arena):
    t = Tela(64, 64); m = t.poli([(31, 60), (10, 36), (8, 14), (31, 4), (54, 14), (52, 36)]); t.sombra(m, 1, 2, .5); t.traco(m, 2.8); t.chapa(m, VIN if arena else "#4a6f9e", 5, .45, .1, .1); d = edt(m) / S; t.poe(m & (np.abs(d - 4.5) < 1.1), rgb(OURO))
    if arena: [t.chapa(t.poli([(31 + s * x, y) for x, y in ((-13, 17), (-9, 15), (12, 38), (8, 42))]), "#f2e6c8", 2, .4, 0, 0) for s in (1, -1)]
    else: t.chapa(t.poli([(18, 42), (18, 22), (23, 22), (23, 26), (28, 26), (28, 18), (34, 18), (34, 26), (39, 26), (39, 22), (44, 22), (44, 42), (35, 42), (35, 34), (27, 34), (27, 42)]), "#f2e6c8", 2, .4, 0, 0)
    return t
def ladrilhos():
    r = np.random.default_rng(12); g1, g2, g3 = P.ruido(r, 6, 4), P.ruido(r, 40, 3), P.ruido(r, 3, 2); h, b, _ = P.planos(r, 34, .34, (g1 - .5) * .05, (g2 - .5) * .01, 1.3); h = P.norm(P.g(h, 2)); c = .42 + (h - .5) * .48 + (g1 - .5) * .30 + (g2 - .5) * .10; f = P.suave(.05, .0, b) * P.suave(.40, .7, g3) * .34; cor = P.mapa(np.clip(c - f, 0, 1), (0, "#2a2640"), (.35, "#353150"), (.6, "#423d5e"), (1, "#58527a")); cor = P.pinceladas(cor, r, 5200, .01) * .55 + cor * .45
    Image.fromarray((np.clip(cor, 0, 1) * 255 + .5).astype("u1")).resize((512, 512), Image.LANCZOS).save(f"{SAI}/pedra.png", optimize=True)
    g1, g2, g3 = P.ruido(r, 4, 4), P.ruido(r, 70, 3, 1, .3), P.ruido(r, 9, 3); c = .60 + (g1 - .5) * .42 + (g2 - .5) * .12 + (g3 - .5) * .16; cor = P.mapa(np.clip(c, 0, 1), (0, "#cdb78c"), (.4, "#dfcda4"), (.7, "#ecdfc0"), (1, "#f6eed8")); cor = P.pinceladas(cor, r, 4200, .01) * .5 + cor * .5
    Image.fromarray((np.clip(cor, 0, 1) * 255 + .5).astype("u1")).resize((512, 512), Image.LANCZOS).save(f"{SAI}/pergaminho.png", optimize=True)
if __name__ == "__main__":
    os.makedirs(SAI, exist_ok=True); ladrilhos()
    guarda("janela", 0, 0, janela(), (84, 84, 172, 172)); guarda("anel", 256, 0, anel()); guarda("medalhao", 512, 0, medalhao()); guarda("brilhoAnel", 704, 0, brilho_anel()); guarda("painel", 896, 0, painel(), (44, 44, 84, 84)); guarda("slot", 896, 128, slot())
    for k, (n, _) in enumerate(RAR): guarda("cartao" + n, k * 128, 256, cartao(k))
    for k, (n, c) in enumerate((("Cobre", COB), ("Pedra", PED), ("Vinho", "#8c3236"), ("Verde", "#4a7a3c"))): guarda("botao" + n, k * 192, 384, botao(c), (48, 38, 144, 42)); guarda("botao" + n + "Baixo", k * 192, 464, botao(c, True), (48, 38, 144, 42))
    guarda("abaLiga", 768, 384, aba(True), (48, 38, 144, 42)); guarda("aba", 768, 464, aba(False), (48, 38, 144, 42)); guarda("faixa", 0, 544, faixa(), (96, 46, 224, 50)); guarda("barra", 320, 544, barra(), (56, 26, 200, 28)); guarda("enche", 576, 544, enche(), (42, 18, 86, 20)); guarda("tecla", 704, 544, tecla(), (24, 24, 40, 36)); guarda("puxador", 768, 544, puxador())
    guarda("chaveLiga", 832, 544, chave(True)); guarda("chave", 832, 600, chave(False)); guarda("seta", 704, 608, seta()); guarda("marcoCidade", 768, 608, marco(False)); guarda("marcoArena", 640, 608, marco(True)); guarda("brilho", 0, 640, brilho()); guarda("divisor", 128, 640, divisor(), (20, 4, 100, 20))
    Image.fromarray((np.clip(F, 0, 1) * 255 + .5).astype("u1")).save(f"{SAI}/molduras.png", optimize=True); json.dump(REC, open(f"{A}/recortes.json", "w"), indent=0); print(len(REC), "recortes")
