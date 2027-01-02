"""Pinta a folha "realeza": molduras de ouro sobre couro roxo, placa do titulo, flamulas, botoes, etiquetas, setas de girar e simbolos dos atributos.
uso: python pintar_realeza.py      saida: ../imagens/realeza.png, couro.png e recortes_realeza.json"""
import json, math, sys, numpy as np
from PIL import Image
import pintar_ui as U
from pintar_ui import Tela, P, rgb, edt, gf, ESC, S, A, SAI
esp = lambda a: np.tile(np.block([[a, a[:, ::-1]], [a[::-1], a[::-1, ::-1]]]), (2, 2)); U.GR, U.FI, U.CEL = esp(U.GR), esp(U.FI), esp(U.CEL)
OU, OU2, CLARO, NOITE, AMEIXA, UVA = "#c9964a", "#8a5f2c", "#ffe7ad", rgb("#150d1d"), "#2a1838", "#5a2b70"
REC, L = {}, []
def guarda(nome, t, corte=None): L.append((nome, t.sai(), corte))
def fio(t, m, e, cor=OU, b=1.6, forca=.55):      # contorno metalico de espessura e, por dentro da forma m
    d = edt(m) / S; a = m & (d < e); t.chapa(a, cor, b, forca, .18, .10, 0, topo=.16); return m & (d >= e)
def ouro(t, m, b=3., cor=OU, e=1.6): t.traco(m, e, NOITE); t.chapa(m, cor, b, .62, .16, .10, 0, topo=.22)
def corta(t, x0, y0, x1, y1, c, dente=0):      # retangulo de cantos cortados; dente = degrau no meio do corte, como na referencia
    if not dente: return t.rect(x0, y0, x1, y1, c)
    k, q = c, dente; Q = [(x0 + k, y0), (x0 + k - q, y0 + q * .35), (x0 + q * .35, y0 + k - q), (x0, y0 + k)]; W, H = x0 + x1, y0 + y1
    return t.poli([*Q[::-1], *[(W - x, y) for x, y in Q], *[(W - x, H - y) for x, y in Q[::-1]], *[(x, H - y) for x, y in Q]])
def folha(t, x, y, a, c, l, cor, e=1.2, forca=.6):      # uma folha de louro apontando para o angulo a (graus, 0 = cima)
    r = math.radians(a); u, v = (math.sin(r), -math.cos(r)), (math.cos(r), math.sin(r)); pt = [(0, 0), (.28, .5), (.55, .5), (.82, .24), (1, 0), (.82, -.24), (.55, -.5), (.28, -.5)]; m = t.poli([(x + u[0] * c * p + v[0] * l * q, y + u[1] * c * p + v[1] * l * q) for p, q in pt])
    if e: t.traco(m, e, NOITE)
    t.chapa(m, cor, l * .4, forca, 0, 0, 0, topo=.12)
def ramo(t, cx, cy, r, s, a0, a1, n, c, l, cor=OU, e=1.2, gr=1.5):      # meio louro; s = lado, angulos contados a partir de cima
    for i in range(40):
        a = math.radians(a0 + (a1 - a0) * i / 39); t.poe(t.disco(cx + s * math.sin(a) * r, cy - math.cos(a) * r, gr), rgb(cor) * .8)
    for i in range(n):
        g = a0 + (a1 - a0) * (i + .4) / n; a = math.radians(g); k = 1 - .35 * i / n
        for q in (1, -1): folha(t, cx + s * math.sin(a) * r, cy - math.cos(a) * r, s * (g - 90 + 38 * q), c * k, l * k, cor, e)
    a = math.radians(a1); folha(t, cx + s * math.sin(a) * r, cy - math.cos(a) * r, s * (a1 - 90), c * .7, l * .7, cor, e)
def losango(t, x, y, r, cor=OU, miolo=None, k=1.): m = t.poli([(x - r * k, y), (x, y - r), (x + r * k, y), (x, y + r)]); ouro(t, m, r * .4, cor); miolo and t.chapa(t.poli([(x - r * k * .5, y), (x, y - r * .5), (x + r * k * .5, y), (x, y + r * .5)]), miolo, r * .3, .5, 0, 0)

def quadro():
    t = Tela(256, 256); o = corta(t, 6, 6, 250, 250, 30, 13); i = o & (edt(o) / S > 4.6); t.sombra(o & ~i, 0, 3, .5, 2); t.traco(o, 2, NOITE); d = edt(i) / S; t.a[i] = 0; t.poe(np.where(i, np.clip(1 - d / 20, 0, 1) ** 1.5 * .55, 0), NOITE); ouro(t, o & ~i, 2.4)
    o2 = corta(t, 17, 17, 239, 239, 24, 10); l = o2 & (edt(o2) / S < 1.7); t.poe(np.roll(l, S, 0) & o2, NOITE, .7); t.poe(l, rgb("#b58443"))
    for sx in (0, 1):
        for sy in (0, 1): losango(t, 25 if not sx else 231, 25 if not sy else 231, 6.5, "#e2b566")
    return t
def painelzinho():
    t = Tela(128, 128); o = corta(t, 4, 4, 124, 124, 14); i = o & (edt(o) / S > 2.6); t.traco(o, 1.8, NOITE); t.a[i] = 0; d = edt(i) / S; t.poe(np.where(i, np.clip(1 - d / 12, 0, 1) ** 1.6 * .45, 0), NOITE); ouro(t, o & ~i, 1.4, "#a5763b"); return t
def celula(sel):
    t = Tela(160, 160); m = 10; o = corta(t, m, m, 160 - m, 160 - m, 15, 6); i = o & (edt(o) / S > (4.4 if sel else 2.2)); d = edt(i) / S; g = np.hypot(t.x - 80, t.y - 76) / 80; base = P.mix(rgb("#3b2350") * np.ones((*t.x.shape, 3)), rgb("#190f24"), P.suave(.15, 1.15, g)); base = base * (1 + U.CEL[:480, :480] * .035 + (U.GR[:480, :480] - .5) * .14)[..., None]
    if sel: t.poe(np.exp(-(np.where(o, 0, edt(~o)) / S / 4.6) ** 1.3) * .95, rgb("#ffb53d")); base = base * 1.18
    t.traco(o, 1.6, NOITE) if not sel else None; t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / (9 if sel else 7), 0, 1) ** 1.5 * (.75 if sel else .5), 0), rgb("#c97a1e") if sel else NOITE)
    if sel: ouro(t, o & ~i, 2.2, "#ffc34f", .1); q = corta(t, m + 9, m + 9, 151 - m, 151 - m, 12, 5); t.poe(q & (edt(q) / S < 1.2), rgb("#ffdf94"), .9)
    else: ouro(t, o & ~i, 1.2, "#7d5636", 1)
    return t
def placa():
    w, h = 900, 190; t = Tela(w, h); c = w / 2; base = [(150, 62), (172, 34), (194, 26), (c, 26), (w - 194, 26), (w - 172, 34), (w - 150, 62), (w - 150, 104), (w - 172, 132), (w - 194, 140), (c + 62, 142), (c + 34, 150), (c, 168), (c - 34, 150), (c - 62, 142), (194, 140), (172, 132), (150, 104)]; o = t.poli(base)
    for s in (1, -1):      # arabescos que saem da placa
        X = lambda x: c + s * (c - x)
        for p0, p1, p2, g in (((152, 78), (110, 74), (20, 84), 2.6), ((152, 90), (104, 104), (66, 82), 2.3), ((152, 66), (116, 54), (86, 30), 2.3)):
            for k in range(170): u = k / 169; x, y = ((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]); t.poe(t.disco(X(x), y, g * (1 - .62 * u)), rgb(OU) * (1.15 - .25 * u))
        for x, y, a, cc, l in ((126, 76, -62, 40, 15), (122, 80, -112, 38, 14), (102, 79, -66, 34, 12), (98, 82, -108, 33, 12), (80, 81, -72, 28, 10), (76, 84, -102, 27, 10), (58, 82, -88, 30, 9), (118, 55, -18, 30, 12), (112, 50, -70, 26, 11), (96, 38, -30, 26, 10), (94, 96, -128, 26, 10), (84, 92, -82, 22, 9)): folha(t, X(x), y, s * a, cc, l, "#d3a154", 1.3)
    t.sombra(o, 0, 6, .55, 3); t.traco(o, 3, NOITE); i = fio(t, o, 5.5, OU, 2.6, .62); d = edt(i) / S; g = np.hypot((t.x - c) / 330, (t.y - 76) / 80); base = P.mix(rgb("#43234f") * np.ones((*t.x.shape, 3)), rgb("#20112c"), P.suave(.1, 1.2, g)) * (1 + U.CEL[:h * S, :w * S] * .045 + (U.GR[:h * S, :w * S] - .5) * .2)[..., None]; t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / 13, 0, 1) ** 1.5 * .6, 0), NOITE); t.poe(i & (np.abs(d - 6) < .9), rgb("#b98a45"))
    losango(t, c, 158, 15, "#e2b566", "#7b3d9b", .92)
    for x in (170, w - 170): losango(t, x, 83, 8, "#e2b566")
    return t
def flamula():
    t = Tela(112, 208); m = t.poli([(12, 0), (100, 0), (100, 156), (56, 200), (12, 156)]); t.sombra(m, 3, 4, .5, 2); t.traco(m, 2.2, NOITE); i = fio(t, m, 5, OU, 2.2); d = edt(i) / S; base = rgb("#4f2263") * (1 + U.FI[:624, :336] * .10 + np.sin(t.x * .16) * .10 - (t.y / 208) * .18)[..., None]; t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / 9, 0, 1) ** 1.5 * .5, 0), NOITE); t.poe(i & (np.abs(d - 4) < .7), rgb("#b98a45"), .8)
    for k in range(30): u = k / 29; t.poe(t.disco(50 + 12 * u, 140 - 74 * u, 1.5), rgb(OU))
    for k in range(4):
        u = .12 + k * .24
        for q in (1, -1): folha(t, 50 + 12 * u, 140 - 74 * u, 9 + q * 42, 25 - 2.5 * k, 11 - k, "#d8a858", 1)
    folha(t, 62, 68, 9, 20, 9, "#d8a858", 1); return t
def botao(tipo, baixo=False):
    t = Tela(208, 88); y = 3 if baixo else 0; o = corta(t, 6, 5 + y, 202, 78 + y, 18, 8); cl = tipo == "ouro"
    if not baixo: t.sombra(o, 0, 4, .55, 2)
    t.traco(o, 2.2, NOITE); i = fio(t, o, 3.6, "#f0c26a" if cl else OU, 2, .6); d = edt(i) / S
    if cl: v = P.suave(0, 1, t.y / 84); br = .5 + .5 * np.cos((t.x - 104) / 104 * 2.2); base = P.mix(rgb("#c98a2e") * np.ones((*t.x.shape, 3)), rgb("#7d4d14"), v) * (.86 + .34 * br + (U.FI[:264, :624] - .5) * .16)[..., None]; base = base * (.86 if baixo else 1)
    else: base = P.mix(rgb("#3a214b") * np.ones((*t.x.shape, 3)), rgb("#1d1128"), P.suave(0, 1, t.y / 84)) * (1 + U.CEL[:264, :624] * .03)[..., None] * (.82 if baixo else 1)
    t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / 8, 0, 1) ** 1.6 * .45, 0), NOITE); q = i & (np.abs(d - 5.4) < .75); t.poe(q, rgb("#ffe3a0" if cl else "#8d6434"), .85 if cl else .8)
    if cl and not baixo: t.poe(np.where(i, np.exp(-((t.y - 14 - y) / 5) ** 2) * (.30 + .3 * br), 0), rgb("#fff0c0"))
    return t
def aba(liga):
    t = Tela(160, 64); o = corta(t, 5, 5, 155, 58, 11, 0); t.traco(o, 1.8, NOITE); i = fio(t, o, 2.6 if liga else 1.8, "#eebd63" if liga else "#76522f", 1.6); d = edt(i) / S; base = P.mix(rgb("#74398f" if liga else "#2b1939") * np.ones((*t.x.shape, 3)), rgb("#3c1b4f" if liga else "#1b1025"), P.suave(0, 1, t.y / 62)) * (1 + U.CEL[:192, :480] * .03)[..., None]; t.poe(i, np.clip(base, 0, 1)); t.poe(np.where(i, np.clip(1 - d / 7, 0, 1) ** 1.6 * .45, 0), NOITE)
    if liga: t.poe(i & (np.abs(d - 4) < .6), rgb("#d9a957"), .7)
    return t
def etiqueta(borda):
    t = Tela(256, 56); o = t.poli([(22, 28), (42, 6), (214, 6), (234, 28), (214, 50), (42, 50)])
    if not borda: d = edt(o) / S; c = np.clip(.60 + .40 * (1 - P.suave(0, 24, np.abs(t.y - 22))) - np.clip(1 - d / 7, 0, 1) * .32, 0, 1); t.poe(o & (d > 2), c[..., None] * np.ones(3)); return t
    i = o & (edt(o) / S > 3.4); t.traco(o, 2, NOITE); t.a[i] = 0; ouro(t, o & ~i, 1.7)
    for x in (22, 234): losango(t, x, 28, 7, "#e2b566")
    for s in (-1, 1): m = t.poli([(128 + s * 126, 28), (128 + s * 112, 26.6), (128 + s * 112, 29.4)]); t.poe(m, rgb(OU))
    return t
def caixa_atr():
    t = Tela(96, 96); o = corta(t, 6, 6, 90, 90, 22); t.traco(o, 2, NOITE); i = fio(t, o, 3.6, OU, 2); d = edt(i) / S; t.poe(i, rgb("#26162f") * (1.25 - .5 * t.y / 96)[..., None]); t.poe(np.where(i, np.clip(1 - d / 9, 0, 1) ** 1.5 * .5, 0), NOITE); t.poe(i & (np.abs(d - 3.6) < .6), rgb("#7d5a30"), .7); return t
def divisor():
    t = Tela(320, 28)
    for s in (1, -1): m = t.poli([(160 + s * 156, 14), (160 + s * 22, 12.6), (160 + s * 22, 15.4)]); t.poe(np.roll(m, S, 0), NOITE, .7); t.poe(m, rgb(OU))
    losango(t, 160, 14, 10, "#e2b566", "#3b2048", 1.25)
    for x in (141, 179): losango(t, x, 14, 3.6, "#c9964a")
    return t
def seta(s):
    t = Tela(128, 96); cx, cy, rx, ry = 64, 34, 50, 32; m = np.zeros_like(t.x, bool); X = (t.x - cx) * s; Y = t.y - cy; r = np.hypot(X / rx, Y / ry); a = np.degrees(np.arctan2(Y / ry, X / rx)); esp_ = .085 + .05 * P.suave(150, 20, a); m = (np.abs(r - .94) < esp_) & (a > -4) & (a < 158); p = t.poli([(cx + s * x, cy + y) for x, y in ((47, -32), (66, -2), (29, 3))]); m |= p; t.sombra(m, 0, 3, .5, 2); t.traco(m, 2.4, NOITE); t.chapa(m, "#e0b05c", 3, .6, .1, .08, 0, topo=.15); return t
def simbolo(n):
    t = Tela(80, 80); O = "#f2dfb4"; F = []; c = 40; gira = lambda pts, g, k=1.: [(c + (x * math.cos(math.radians(g)) - y * math.sin(math.radians(g))) * k, c + (x * math.sin(math.radians(g)) + y * math.cos(math.radians(g))) * k) for x, y in pts]
    if n == "dano": F = [t.poli(gira([(0, -34), (6, -25), (6, 9), (-6, 9), (-6, -25)], 45)), t.poli(gira([(-14, 10), (14, 10), (14, 16), (-14, 16)], 45)), t.poli(gira([(-3.5, 17), (3.5, 17), (3.5, 28), (-3.5, 28)], 45)), t.disco(*gira([(0, 31)], 45)[0], 5)]
    elif n == "alcance": r = np.hypot(t.x - c, t.y - c); F = [(np.abs(r - 22) < 3.2), r < 5] + [t.poli(gira([(-2.8, -35), (2.8, -35), (2.8, -14), (-2.8, -14)], g)) for g in (0, 90, 180, 270)]
    elif n == "velocidade": F = [t.poli([(x, 16), (x + 11, 16), (x + 27, 40), (x + 11, 64), (x, 64), (x + 15, 40)]) for x in (13, 37)]
    elif n == "defesa": F = [t.poli([(40, 8), (66, 17), (64, 42), (54, 60), (40, 72), (26, 60), (16, 42), (14, 17)])]
    elif n == "vida": x, y = (t.x - c) / 27, -(t.y - 42) / 27; F = [(x * x + y * y - 1) ** 3 - x * x * y ** 3 * 1.25 < 0]
    elif n == "estamina": F = [t.poli([(46, 6), (18, 44), (36, 44), (30, 74), (62, 32), (43, 32)])]
    elif n == "critico": F = [t.poli([p for k in range(8) for p in gira([(0, -35 if k % 2 == 0 else -23)], k * 45) + gira([(0, -9.5)], k * 45 + 22.5)])]
    for m in F: t.traco(m, 2.4, NOITE)
    for m in F: t.chapa(m, O, 4, .5, .06, 0, 0, topo=.14)
    if n == "defesa": m = F[0]; d = edt(m) / S; t.poe(m & (np.abs(d - 7) < 1.4), rgb("#8a6838")); t.poe(m & (d > 8) & (np.abs(t.x - 40) < 1.6), rgb("#8a6838"))
    return t
def louros():
    t = Tela(288, 256)
    for s in (1, -1): ramo(t, 144, 124, 108, s, 168, 30, 9, 36, 15, "#9a7bc0", 0, 2)
    return t
def aura(): t = Tela(128, 128); d = np.hypot(t.x - 64, t.y - 64) / 63; t.poe(np.clip(1 - d, 0, 1) ** 1.35, [1, 1, 1]); return t
def sombra(): t = Tela(128, 32); d = np.hypot((t.x - 64) / 62, (t.y - 16) / 15); t.poe(np.clip(1 - d, 0, 1) ** .9, [0, 0, 0]); return t
def cadeado():
    t = Tela(64, 64); a = (np.abs(np.hypot((t.x - 32) / 12, (t.y - 25) / 15) - 1) < .24) & (t.y < 32); b = t.rect(13, 29, 51, 57, 5); t.traco(a | b, 2.4, NOITE); t.chapa(a, "#b9a7cf", 3, .5, 0, 0); t.chapa(b, "#d8a858", 4, .5, .1, .05); t.poe(t.disco(32, 41, 4) | t.rect(30, 42, 34, 51), NOITE); return t
def couro():
    r = np.random.default_rng(21); h, b, _ = P.planos(r, 900, .5); h = (h - h.mean()) / h.std(); g1, g2 = P.ruido(r, 5, 4), P.ruido(r, 22, 3); k = np.clip(edt(~(b > .5)) if b.dtype == bool else b / (b.max() + 1e-6), 0, 1); c = .46 + np.clip(h, -2, 2) * .05 + (g1 - .5) * .5 + (g2 - .5) * .16 - P.suave(.16, 0, k) * .12; cor = P.mapa(np.clip(c, 0, 1), (0, "#120a17"), (.4, "#1f1228"), (.7, "#2a1935"), (1, "#3a2447")); Image.fromarray((np.clip(cor, 0, 1) * 255 + .5).astype("u1")).resize((512, 512), Image.LANCZOS).save(f"{SAI}/couro.png", optimize=True)
def junta():      # empacota por prateleiras
    F = np.zeros((1024, 1024, 4)); F[..., :3] = NOITE; x = y = alt = 0
    for n, q, c in sorted(L, key=lambda k: (-k[1].shape[0], -k[1].shape[1])):
        h, w = q.shape[:2]
        if x + w > 1024: x, y, alt = 0, y + alt + 2, 0
        assert y + h <= 1024, n; F[y:y + h, x:x + w] = q; REC[n] = dict(r=[x, y, w, h], **({"c": list(c)} if c else {})); x += w + 2; alt = max(alt, h)
    print("folha cheia ate", y + alt); Image.fromarray((np.clip(F, 0, 1) * 255 + .5).astype("u1")).save(f"{SAI}/realeza.png", optimize=True); json.dump(REC, open(f"{A}/recortes_realeza.json", "w"), indent=0)
if __name__ == "__main__":
    couro(); "so_couro" in sys.argv and sys.exit(); guarda("quadro", quadro(), (96, 96, 160, 160)); guarda("moldura", painelzinho(), (40, 40, 88, 88)); guarda("celula", celula(False)); guarda("celulaLuz", celula(True)); guarda("placa", placa()); guarda("flamula", flamula())
    for n, k in (("botaoOuro", "ouro"), ("botaoRoxo", "roxo")): guarda(n, botao(k), (56, 42, 152, 46)); guarda(n + "Baixo", botao(k, True), (56, 42, 152, 46))
    guarda("abaLiga", aba(True), (30, 28, 130, 36)); guarda("aba", aba(False), (30, 28, 130, 36)); guarda("etiqueta", etiqueta(True), (72, 26, 184, 30)); guarda("etiquetaMiolo", etiqueta(False), (72, 26, 184, 30)); guarda("caixa", caixa_atr()); guarda("divisor", divisor()); guarda("setaE", seta(-1)); guarda("setaD", seta(1)); guarda("louros", louros()); guarda("aura", aura()); guarda("sombra", sombra()); guarda("cadeado", cadeado())
    for n in ("dano", "alcance", "velocidade", "defesa", "vida", "estamina", "critico"): guarda(n, simbolo(n))
    junta(); print(len(REC), "recortes")
