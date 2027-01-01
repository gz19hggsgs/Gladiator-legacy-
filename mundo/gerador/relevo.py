"""Gera altura, agua, material e mascaras do mundo. Saida: mundo/dados/mundo.npz + cachoeiras/cavernas em json."""
import json, os, sys
import numpy as np
from numba import njit
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from config import *

AQUI = os.path.dirname(os.path.abspath(__file__)); DADOS = os.path.join(AQUI, "..", "dados")
c = (np.arange(N) + .5) * CEL - LADO / 2
X, Z = np.meshgrid(c, c)                       # [linha z, coluna x]


def suave(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


@njit(cache=True, parallel=False)
def _perlin(x, y, s):
    out = np.empty(x.shape, np.float32)
    def g(ix, iy, dx, dy):
        h = (ix * 374761393 + iy * 668265263 + s * 2147483647) & 0xFFFFFFFF
        h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
        a = ((h ^ (h >> 16)) & 1023) * 0.006135923151542565
        return np.cos(a) * dx + np.sin(a) * dy
    for i in range(x.size):
        px, py = x.flat[i], y.flat[i]
        ix, iy = int(np.floor(px)), int(np.floor(py)); fx, fy = px - ix, py - iy
        u = fx * fx * fx * (fx * (fx * 6 - 15) + 10); v = fy * fy * fy * (fy * (fy * 6 - 15) + 10)
        a = g(ix, iy, fx, fy) * (1 - u) + g(ix + 1, iy, fx - 1, fy) * u
        b = g(ix, iy + 1, fx, fy - 1) * (1 - u) + g(ix + 1, iy + 1, fx - 1, fy - 1) * u
        out.flat[i] = (a * (1 - v) + b * v) * 1.5
    return out


def fbm(x, z, esc, oit, s, g=.5):
    r, a, t = 0, 1, 0
    for o in range(oit):
        r = r + a * _perlin((x / esc * 2 ** o + o * 17.3).astype(np.float64), (z / esc * 2 ** o - o * 9.1).astype(np.float64), SEMENTE + s * 101 + o)
        t += a; a *= g
    return r / t


def crista(x, z, esc, oit, s):
    """Montanha com espinhaco: ruido dobrado, cada oitava pesada pela anterior."""
    r, a, t, w = 0, 1, 0, 1
    for o in range(oit):
        n = 1 - np.abs(_perlin((x / esc * 2.03 ** o + o * 31.7).astype(np.float64), (z / esc * 2.03 ** o + o * 7.7).astype(np.float64), SEMENTE + s * 131 + o)) * 1.25
        n = np.clip(n, 0, 1) ** 2 * w; w = np.clip(n * 1.7, 0, 1)
        r = r + n * a; t += a; a *= .5
    return r / t


def degraus(h, passo, dureza):
    k = np.floor(h / passo); f = h / passo - k
    return (k + np.clip((f - .5) * dureza + .5, 0, 1)) * passo


def macro():
    wx, wz = 130 * fbm(X, Z, 700, 3, 1), 130 * fbm(X, Z, 700, 3, 2)
    Xw, Zw = X + wx, Z + wz
    e = ((np.abs(X) / 2048) ** 5 + (np.abs(Z) / 2048) ** 5) ** .2 * 2048
    borda = suave(1330, 1990, e + 420 * fbm(X, Z, 820, 3, 3))
    norte = suave(-1020, -1760, Z + 260 * fbm(X, Z, 800, 3, 4))
    mont = np.clip(borda + .62 * norte, 0, 1.12)
    cr = crista(Xw, Zw, 640, 6, 5)
    h = 72 - 36 * (Z / 2048)
    h = h + 30 * fbm(X, Z, 520, 4, 6) + 7 * fbm(X, Z, 130, 3, 7)                                  # campos
    oeste = suave(-480, -1050, X + 120 * fbm(X, Z, 500, 2, 8)) * (1 - .6 * suave(700, 1200, Z))
    h += oeste * (16 + 52 * fbm(Xw, Zw, 320, 4, 9))                                                  # morros da floresta
    leste = suave(620, 1150, X + 150 * fbm(X, Z, 500, 2, 10)) * suave(700, 100, Z)
    h += leste * (10 + 62 * np.clip(crista(Xw, Zw, 420, 4, 11) - .22, 0, 1))                         # terras altas
    h += 26 * np.clip(fbm(Xw, Zw, 360, 4, 12) - .12, 0, 1) * suave(200, 800, Z)                      # colinas do sul
    h -= 20 * np.exp(-(((X + 480) / 560) ** 2 + ((Z - 1280) / 420) ** 2))                            # bacia do lago
    for cx, cz, a, b, g, alt in COLINAS:
        if alt == 0: continue
        co, se = np.cos(np.radians(g)), np.sin(np.radians(g)); ux, uz = (Xw - cx) * co + (Zw - cz) * se, -(Xw - cx) * se + (Zw - cz) * co
        f = np.clip(1 - np.hypot(ux / (a * 1.25), uz / (b * 1.5)), 0, 1)
        h += alt * f ** 1.15 * 1.35 * (.55 + .75 * crista(Xw, Zw, 300, 4, 15))                           # serras do interior
    h += mont ** 1.25 * (120 + 400 * cr) * (.82 + .3 * fbm(X, Z, 900, 2, 16))
    for px, pz, r, a in [(240, -1930, 430, 210), (-1000, -1900, 400, 150), (1950, -1300, 380, 130), (-1980, 1100, 360, 120), (1900, 1900, 420, 120)]:
        d = np.hypot(Xw - px, Zw - pz) / r; h += a * np.clip(1 - d, 0, 1) ** 1.35                     # picos-marco
    pen = suave(.06, .30, fbm(X, Z, 520, 3, 13)) * np.clip(suave(.05, .4, mont) + .75 * leste + .35 * oeste, 0, 1)
    h = h * (1 - .8 * pen) + degraus(h + 9 * fbm(X, Z, 90, 3, 14), 46, 3.4) * .8 * pen                # penhascos
    dt = np.hypot(Xw + 260, (Zw + 1600) * 1.1); pl = suave(330, 205, dt + 30 * fbm(X, Z, 80, 3, 17))    # patamar do lago alto
    h = h * (1 - pl) + np.maximum(276 + 6 * fbm(X, Z, 90, 3, 18), h * .25 + 276 * .75) * pl
    return h.astype(np.float32), mont.astype(np.float32)


@njit(cache=True)
def erodir(h, gotas, s):
    n = h.shape[0]; est = np.uint32(s)
    def rnd(e):
        e ^= (e << np.uint32(13)) & np.uint32(0xFFFFFFFF); e ^= e >> np.uint32(17); e ^= (e << np.uint32(5)) & np.uint32(0xFFFFFFFF); return e
    for _ in range(gotas):
        est = rnd(est); x = (est % 1000003) / 1000003 * (n - 3) + 1
        est = rnd(est); y = (est % 1000003) / 1000003 * (n - 3) + 1
        dx = dy = 0.0; v, ag, sed = 1.0, 1.0, 0.0
        for _p in range(64):
            ix, iy = int(x), int(y); fx, fy = x - ix, y - iy
            a, b, c_, d = h[iy, ix], h[iy, ix + 1], h[iy + 1, ix], h[iy + 1, ix + 1]
            gx = (b - a) * (1 - fy) + (d - c_) * fy; gy = (c_ - a) * (1 - fx) + (d - b) * fx
            h0 = a * (1 - fx) * (1 - fy) + b * fx * (1 - fy) + c_ * (1 - fx) * fy + d * fx * fy
            dx = dx * .35 - gx * .65; dy = dy * .35 - gy * .65; m = np.sqrt(dx * dx + dy * dy)
            if m < 1e-5: break
            dx /= m; dy /= m; nx, ny = x + dx, y + dy
            if nx < 1 or ny < 1 or nx >= n - 2 or ny >= n - 2: break
            jx, jy = int(nx), int(ny); ux, uy = nx - jx, ny - jy
            h1 = h[jy, jx] * (1 - ux) * (1 - uy) + h[jy, jx + 1] * ux * (1 - uy) + h[jy + 1, jx] * (1 - ux) * uy + h[jy + 1, jx + 1] * ux * uy
            dif = h1 - h0; cap = max(-dif, .02) * v * ag * 1.7
            if sed > cap or dif > 0:
                q = min(dif, sed) if dif > 0 else (sed - cap) * .25
                sed -= q
                h[iy, ix] += q * (1 - fx) * (1 - fy); h[iy, ix + 1] += q * fx * (1 - fy); h[iy + 1, ix] += q * (1 - fx) * fy; h[iy + 1, ix + 1] += q * fx * fy
            else:
                q = min((cap - sed) * .22, -dif * .8); sed += q
                for oy in range(-2, 4):
                    for ox in range(-2, 4):
                        r = max(0., 2.6 - np.sqrt((ox - fx) ** 2 + (oy - fy) ** 2)) / 20.2
                        yy, xx = iy + oy, ix + ox
                        if r > 0 and 0 <= yy < n and 0 <= xx < n: h[yy, xx] -= q * r
            v = min(np.sqrt(max(v * v - dif * .35, 0.01)), 4.0); ag *= .975; x, y = nx, ny
    return h


@njit(cache=True)
def talude(h, lim, voltas):
    """Derruba o que passa da inclinacao limite: cria encostas de detrito no lugar de ranhuras."""
    n = h.shape[0]
    for _ in range(voltas):
        for i in range(1, n - 1):
            for j in range(1, n - 1):
                for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    d = h[i, j] - h[i + a, j + b]
                    if d > lim: q = (d - lim) * .24; h[i, j] -= q; h[i + a, j + b] += q
    return h


def situar(h):
    """Leva cada entrada de masmorra ao pe de serra mais proximo: baixo, calmo e longe da arena."""
    m = nd.gaussian_filter(h, 9); sg = nd.generic_gradient_magnitude(h, nd.sobel) / 32; sg = nd.gaussian_filter(sg, 12)
    for k, (x, z, r) in MASMORRAS.items():
        d = np.hypot(X - x, Z - z); da = np.hypot(X, Z); ok = (d < 270) & (da > 1710) & (np.maximum(np.abs(X), np.abs(Z)) < 1880)
        for L in LAGOS.values(): ok &= np.hypot(X - L[0], Z - L[1]) > max(L[2], L[3]) + 150
        for R in RIOS.values(): ok &= cKDTree(curva(R["pontos"])).query(np.c_[X.ravel(), Z.ravel()])[0].reshape(N, N) > 150
        custo = np.where(ok, m + 130 * sg + .12 * d, 1e9); i = np.unravel_index(np.argmin(custo), custo.shape)
        RESERVAS[k] = (round(float(X[i])), round(float(Z[i])), r)


def curva(p, passo=3.0):
    """Catmull-Rom reamostrada por comprimento."""
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, 120, endpoint=False)[:, None]; a, b, c_, d = q[i - 1:i + 3]
        o.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t ** 2 + (3 * b - a - 3 * c_ + d) * t ** 3))
    o = np.vstack(o + [p[-1:]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]
    u = np.arange(0, s[-1], passo); return np.c_[np.interp(u, s, o[:, 0]), np.interp(u, s, o[:, 1])]


def amostra(h, p):
    return nd.map_coordinates(h, [(p[:, 1] + LADO / 2) / CEL - .5, (p[:, 0] + LADO / 2) / CEL - .5], order=1, mode="nearest")


def achatar(h):
    alvo = {}
    for nome, (x, z, r) in RESERVAS.items():
        d = np.hypot(X - x, Z - z); beira = d + 16 * fbm(X, Z, 90, 2, 20)
        y = float(np.median(h[d < r])) if nome in CIDADES else float(np.percentile(h[d < r], 30))
        sai = r * (.75 if nome in CIDADES else 1.1)
        leve = y + 1.3 * fbm(X, Z, 150, 2, 21)
        w = 1 - suave(r * 1.04, r * 1.04 + sai, beira)
        h = h * (1 - w) + leve * w; alvo[nome] = round(y, 1)
    return h, alvo


def rochedos(h):
    for x, z, r, a in ROCHEDOS:
        d = np.hypot(X - x + 9 * fbm(X, Z, 30, 2, 22), Z - z + 9 * fbm(X, Z, 30, 2, 23)) / r
        ang = (x * 7 + z * 13) % 6.28; inc = ((X - x) * np.cos(ang) + (Z - z) * np.sin(ang)) / r
        corpo = suave(1.0, .42, d) ** .8 * a * (.62 + .5 * np.clip(1 - d, 0, 1) + .26 * inc) * (1 + .3 * fbm(X, Z, 24, 3, 24))
        h = np.maximum(h, h + corpo)
    return h


def hidrografia(h):
    agua = np.full((N, N), np.nan, np.float32); pontos = []; quedas = []; rel = {}
    niv_lago = {}
    def lago(nome, h):
        x, z, rx, rz, L, prof = LAGOS[nome]
        d = np.hypot((X - x) / rx, (Z - z) / rz) + .17 * fbm(X, Z, 120, 3, 30) + .05 * fbm(X, Z, 34, 2, 31)
        if L is None: L = float(np.percentile(h[d < 1.05], 12)) - 3
        niv_lago[nome] = L
        fundo = L - prof * np.clip(1 - d ** 1.6, 0, 1) - .6
        praia = L + 1.6 + np.clip(d - 1, 0, 1) * 34
        w = suave(1.0, 1.62, d)
        h = np.where(d < 1, fundo, np.where(d < 1.62, praia * (1 - w) + np.maximum(h, L + 3) * w, h))
        agua[d < 1.10] = L
        return h
    for nome in LAGOS: h = lago(nome, h)
    feitos = {}
    for nome, r in RIOS.items():
        p = curva(r["pontos"]); n = len(p); u = np.linspace(0, 1, n)
        t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; nrm = np.c_[-t[:, 1], t[:, 0]]
        env = np.minimum(suave(0, .06, u), suave(1, .94, u))
        s_ = np.arange(n) * 3.0; k = list(RIOS).index(nome)
        desl = r["meandro"] * 1.9 * fbm(s_[None], np.full((1, n), k * 50.), 190, 2, 40)[0] * env
        p = p + nrm * desl[:, None]
        for (x, z, rr) in RESERVAS.values():                                                         # desvia das reservas
            v = p - (x, z); d = np.hypot(*v.T); m = rr + 46; f = d < m
            p[f] += (v[f] / d[f, None]) * (m - d[f])[:, None]
        p = np.c_[nd.gaussian_filter1d(p[:, 0], 5, mode="nearest"), nd.gaussian_filter1d(p[:, 1], 5, mode="nearest")]
        W = r["larg"][0] + (r["larg"][1] - r["larg"][0]) * u ** .7
        W = W * (1 + .22 * fbm(s_[None], np.full((1, n), k * 50. + 9), 80, 2, 41)[0])
        alvo = nd.gaussian_filter1d(nd.minimum_filter1d(amostra(h, p), 9), 8) - 5
        f = r["foz"]
        if f in LAGOS: L0 = niv_lago[f]
        elif f in RIOS: q, lv = feitos[f]; L0 = lv[np.argmin(np.hypot(*(q - p[-1]).T))] + .4
        else: L0 = f
        L = np.empty(n); L[-1] = L0; i = n - 2; lim = r["queda"]; cai = np.zeros(n, bool); desde = 999
        teto = np.inf
        if nome == "RioAurin": teto = niv_lago["LagoDaCoroa"]
        if nome in ("RiachoDaBruma",): teto = niv_lago["LagoaDosJuncos"]
        if nome in ("RiachoVelho",): teto = niv_lago["LagoaVelha"]
        if nome == "RioAurinSul": teto = niv_lago["LagoEspelho"] - .3
        while i >= 0:                                                                                # sobe da foz para a nascente
            L[i] = L[i + 1] + .018; desde += 3
            falta = min(alvo[i], teto) - L[i]
            gr = nome == 'RioAurin' and i < n * .17
            if falta > (r.get('maior', 0) * .8 if gr else lim) and desde > 130 and 24 < i < n - 24:
                alt = min(falta, r['maior'] if gr else lim * 2.2); nq = max(3, int(alt / 14)); base = L[i]
                for j in range(nq):
                    if i - j >= 0: L[i - j] = base + alt * (j + 1) / nq; cai[i - j] = True
                quedas.append(dict(rio=nome, x=float(p[i, 0]), z=float(p[i, 1]), topo=float(base + alt), base=float(base), meia=float(W[i]),
                                   dir=[float(t[i, 0]), float(t[i, 1])], lx=float(p[max(i - nq, 0), 0]), lz=float(p[max(i - nq, 0), 1])))
                i -= nq; desde = 0; continue
            i -= 1
        if np.isfinite(teto) and L[0] < teto - 1.5:                                                  # liga a saida do lago com corredeira
            m = 40; L[:m] = np.maximum(L[:m], np.linspace(teto, L[m], m))
        feitos[nome] = (p, L)
        pontos.append(np.c_[p, L, W, cai, np.full(n, k)])
        rel[nome] = dict(comprimento=round(n * 3.), nascente=round(float(L[0]), 1), foz=round(float(L[-1]), 1), desce=bool(np.all(np.diff(L) <= 1e-6)))
    A = np.vstack(pontos); arv = cKDTree(A[:, :2])
    d, idx = arv.query(np.c_[X.ravel(), Z.ravel()], distance_upper_bound=260); d = d.reshape(N, N); idx = idx.reshape(N, N)
    ok = np.isfinite(d); B = A[np.where(ok, idx, 0)]; L, W, cai = B[..., 2], B[..., 3], B[..., 4] > 0
    def macio(v, s):                                                                                 # tira o degrau onde o trecho de rio mais proximo muda
        m = nd.gaussian_filter(ok.astype(np.float32), s); return np.where(m > 1e-3, nd.gaussian_filter(np.where(ok, v, 0).astype(np.float32), s) / np.maximum(m, 1e-3), v)
    k1, k2 = suave(3, 26, d - W), suave(30, 90, d - W); k1 = np.nan_to_num(k1, nan=1, posinf=1); k2 = np.nan_to_num(k2, nan=1, posinf=1)
    Ls = macio(L, 4) * (1 - k2) + macio(L, 11) * k2; L = L * (1 - k1) + Ls * k1; W = W * (1 - k1) + macio(W, 8) * k1
    irr = 1 + .35 * fbm(X, Z, 36, 3, 42); rel_d = d / (W * irr)
    prof = np.clip(.36 * W, 3.2, 10)
    leito = L - prof * np.clip(1 - rel_d ** 2, 0, 1) ** .8 - .5
    corte = np.clip(h - L, 0, 105); V = 20 + 1.05 * corte + 30 * np.clip(fbm(X, Z, 260, 2, 43) + .3, 0, 1)
    tt = np.clip((d - W * irr) / V, 0, 1); w = tt ** 1.25 * (3 - 2 * tt ** 1.25) * np.clip(tt ** .25, 0, 1)
    w = suave(0, 1, tt) ** .8
    margem = L + 1.5 + np.clip(d - W * irr, 0, 60) * .10
    naolago = np.isnan(agua) | (agua < L - 2)
    novo = np.where(rel_d < 1, np.minimum(leito, h), margem * (1 - w) + h * w)
    usa = ok & (tt < 1)
    h = np.where(usa & naolago, novo, np.where(usa & (rel_d < 1), np.minimum(h, leito), h))
    molha = ok & (d < W * irr + 7) & naolago & ~cai
    agua = np.where(molha, L, agua)
    for q in quedas:                                                                                 # poco ao pe da queda
        r = q["meia"] * 1.75 + .09 * (q["topo"] - q["base"]); px, pz = q["x"] + q["dir"][0] * r * .55, q["z"] + q["dir"][1] * r * .55
        dd = np.hypot(X - px, Z - pz) / (r * (1 + .25 * fbm(X, Z, 30, 2, 44)))
        f = (dd < 1) & (h < q["base"] + 14); pf = 5 + .08 * (q["topo"] - q["base"])
        h = np.where(f, np.minimum(h, q["base"] - pf * np.clip(1 - dd ** 2, 0, 1) - .5), h)
        agua = np.where((dd < 1.12) & (np.isnan(agua) | (agua < q["topo"] - 2)) & (h < q["base"] + 6), q["base"], agua)
    return h.astype(np.float32), agua.astype(np.float32), quedas, rel, niv_lago, d, A


MAT = ["relva", "folhas", "terra", "lama", "rocha", "penhasco", "areia", "musgo", "pico", "seixo"]


def materiais(h, agua, mont):
    gx, gz = np.gradient(nd.gaussian_filter(h, .8), CEL)[::-1]; inc = np.degrees(np.arctan(np.hypot(gx, gz)))
    tem = ~np.isnan(agua); nivel = np.where(tem, agua, 0); sub = tem & (h < nivel)
    dist = nd.distance_transform_edt(~sub) * CEL
    alt_ag = nd.grey_dilation(np.where(sub, nivel, -999), size=(13, 13)); perto = (alt_ag > -900)
    r1, r2, r3 = fbm(X, Z, 70, 3, 50), fbm(X, Z, 210, 3, 51), fbm(X, Z, 26, 2, 52)
    flor = np.clip(suave(-430, -820, X + 190 * r2) * suave(1250, 850, Z) + suave(650, 1000, X + 190 * r1) * suave(150, 520, Z) * suave(1750, 1450, Z) * .8
                   + .55 * suave(.1, .32, fbm(X, Z, 380, 3, 53)), 0, 1)
    M = np.zeros((N, N), np.uint8)
    M[(flor + .35 * r1) > .55] = 1
    M[(r2 + .5 * r1 > .56) & (flor < .5)] = 2
    M[(flor > .5) & (r1 + .4 * r3 > .36)] = 7
    jit = 5 * r1 + 4 * r3
    M[inc + jit > 31] = 2; M[(inc + jit > 31) & (flor > .45)] = 7
    M[inc + jit > 38] = 4; M[inc + jit > 52] = 5
    M[(h + 40 * r1 > 330) & (inc + jit > 24)] = 4; M[(h + 40 * r1 > 330) & (inc + jit > 44)] = 5
    M[(h + 50 * r2 + 20 * r3 > 455) & (inc + jit < 47)] = 8
    bx = perto & (h - alt_ag < 3.2 + 1.5 * r3) & (inc < 40)
    M[bx] = 6; M[bx & (flor > .45)] = 3; M[bx & (r1 > .12)] = 9
    M[sub] = 9; M[sub & (nivel - h > 5)] = 3; M[sub & (r2 > .05) & (nivel - h <= 9)] = 6
    return M, inc.astype(np.float32), dist.astype(np.float32), flor.astype(np.float32), sub


def cavernas(h, agua, quedas):
    """Cinco tuneis naturais: entram pela encosta e terminam num salao. Cada um e uma fila de esferas de ar."""
    gz, gx = np.gradient(nd.gaussian_filter(h, 3), CEL); g = np.hypot(gx, gz); rng = np.random.default_rng(SEMENTE); sai = []
    q = max(quedas, key=lambda q: q["topo"] - q["base"]); pos = [("AtrasDaQueda", q["lx"], q["lz"], -q["dir"][0], -q["dir"][1], q["base"] + 1.5)]
    for nome, x0, z0 in [("GrutaDoVeu", -1150, -1150), ("GrutaEco", 1420, 60), ("GrutaDasRaizes", -1330, 1180), ("GrutaFria", 1180, -1060)]:
        d = np.hypot(X - x0, Z - z0); ok = (d < 330) & (g > .55)
        for (x, z, rr) in RESERVAS.values(): ok &= np.hypot(X - x, Z - z) > rr + 60
        ux, uz = gx / np.maximum(g, 1e-6), gz / np.maximum(g, 1e-6)
        def em(dist): return nd.map_coordinates(h, [(Z + uz * dist + 2048) / CEL - .5, (X + ux * dist + 2048) / CEL - .5], order=1, mode="nearest")
        ganho = np.minimum(em(55), em(110)) - h; ok &= (em(-22) < h - 3) & np.isnan(agua)
        i = np.unravel_index(np.argmax(np.where(ok, ganho - .02 * d, -1e9)), h.shape)
        pos.append((nome, float(X[i]), float(Z[i]), float(ux[i]), float(uz[i]), float(h[i]) + 1))
    for nome, x, z, dx, dz, y in pos:
        es = []; a = np.arctan2(dz, dx); L = 30 if nome == "AtrasDaQueda" else 34; px, pz = x - dx * 14, z - dz * 14; py = y; giro = 0
        for i in range(L):
            giro = giro * .8 + rng.normal(0, .05); a += giro * (i > 5); px += np.cos(a) * 4.5; pz += np.sin(a) * 4.5; py -= .32 * (i > 4)
            f = i / (L - 1); rr = 9.5 + 2.2 * np.sin(i * .9) + 15 * np.exp(-((f - .9) / .13) ** 2)
            es.append([round(float(v), 2) for v in (px, py, pz, rr)])
        sai.append(dict(nome=nome, entrada=[round(x, 1), round(y, 1), round(z, 1)], dir=[round(float(dx), 3), round(float(dz), 3)], esferas=es))
        print("caverna", nome, [round(v) for v in (x, y, z)], "teto livre", round(float(min(amostra(h, np.array([[e[0], e[2]]]))[0] - e[1] - e[3] * .8 for e in es[8:]))))
    return sai


def main():
    h, mont = macro(); print("macro", h.min(), h.max())
    h = erodir(h.astype(np.float64).copy(), 330_000, SEMENTE); h = talude(h, 7.2, 60).astype(np.float32)
    h = h * .55 + nd.gaussian_filter(h, 1.2) * .45; situar(h)
    h, alvo = achatar(h); h = rochedos(h)
    livre_roch = np.ones((N, N), bool)
    for x, z, rr, a in ROCHEDOS: livre_roch &= np.hypot(X - x, Z - z) > rr * 1.5
    h, agua, quedas, rel, lagos, drio, A = hidrografia(h)
    gx, gz = np.gradient(nd.gaussian_filter(h, 1.2), CEL)[::-1]; ing = suave(.5, 1.0, np.hypot(gx, gz))
    livre = np.ones((N, N), np.float32)
    for (x, z, rr) in RESERVAS.values(): livre *= suave(rr * 1.02, rr * 1.15, np.hypot(X - x, Z - z))
    livre *= suave(2, 14, nd.distance_transform_edt(~(~np.isnan(agua) & (h < np.nan_to_num(agua, nan=-99)))) * CEL)
    bruto = 9 * (crista(X, Z, 95, 4, 60) - .42) + 3.2 * fbm(X, Z, 24, 2, 61)
    h = h + bruto * ing * livre; h = np.maximum(h, Y_MIN + 10).astype(np.float32)
    seco = np.isnan(agua) & (nd.distance_transform_edt(np.isnan(agua)) > 3)
    for _ in range(3):                                                                               # preenche sulcos e pontas isoladas em chao calmo
        md = nd.median_filter(h, 11); gm = np.hypot(*np.gradient(nd.gaussian_filter(md, 2), CEL)); m = (np.abs(h - md) > 3) & (gm < .5) & seco & livre_roch
        w = nd.gaussian_filter(nd.binary_dilation(m, iterations=2).astype(np.float32), 1.2) * seco; h = (h * (1 - w) + md * w).astype(np.float32)
    cav = cavernas(h, agua, quedas)
    M, inc, dist, flor, sub = materiais(h, agua, mont)
    risco = (np.abs(h - nd.median_filter(h, 5)) > 7) & (nd.uniform_filter(inc, 9) < 24); rot, qtd = nd.label(nd.binary_dilation(risco, iterations=2))
    print("riscos em chao calmo:", qtd, [(round(float(X[0, int(c_[1])])), round(float(Z[int(c_[0]), 0]))) for c_ in nd.center_of_mass(risco, rot, range(1, min(qtd, 14) + 1))])
    os.makedirs(DADOS, exist_ok=True)
    np.savez_compressed(os.path.join(DADOS, "mundo.npz"), h=h, agua=agua, M=M, inc=inc, dist=dist, flor=flor, sub=sub, mont=mont, rios=A)
    json.dump(dict(cavernas=cav, quedas=quedas, rios=rel, lagos={k: round(v, 1) for k, v in lagos.items()}, reservas={k: dict(x=v[0], z=v[1], raio=v[2], y=alvo[k]) for k, v in RESERVAS.items()}),
              open(os.path.join(DADOS, "mundo.json"), "w"), indent=1, ensure_ascii=False)
    print("altura", round(float(h.min())), round(float(h.max())), "| agua %", round(float(sub.mean() * 100), 1))
    for k, v in rel.items(): print(" ", k, v)
    print("lagos", lagos); print("quedas", [(q["rio"], round(q["x"]), round(q["z"]), round(q["topo"] - q["base"])) for q in quedas])
    for k, (x, z, r) in RESERVAS.items():
        m = np.hypot(X - x, Z - z) < r
        print(f"  {k:12s} y={alvo[k]:6.1f} desnivel={h[m].max() - h[m].min():5.1f} agua={int(sub[m].sum())} dist_arena={np.hypot(x, z):.0f}")


if __name__ == "__main__": main()
