"""Pinta as texturas sem emenda do solo do Gladiator Legacy (cor, relevo e aspereza), no lugar dos materiais padrao do Roblox.
uso: python pintar.py [nomes...]      saida: texturas/<nome>_cor.png, _normal.png, _aspero.png"""
import os, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf, zoom
N = 1024; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "texturas"); Y, X = np.mgrid[0:N, 0:N] / N
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
g = lambda a, s: gf(a, s, mode="wrap")
def suave(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def ruido(r, f, oit=4, ax=1., ay=1.):
    """Ruido periodico 0..1: soma de ondas aleatorias de frequencia perto de f (ciclos por ladrilho)."""
    F = np.fft.fftfreq(N, 1 / N); u, v = np.meshgrid(F * ax, F * ay); k = np.hypot(u, v); e = np.zeros((N, N))
    for o in range(oit): q = f * 2 ** o; e += np.exp(-((k - q) / (q * .45)) ** 2) / q * .62 ** o * f
    a = np.fft.ifft2(np.fft.fft2(r.normal(size=(N, N))) * e).real; a = (a - a.mean()) / a.std(); return np.clip(.5 + a * .22, 0, 1)
def celulas(r, n, dx=0, dy=0, ax=1., k=3, rel=6):
    """Voronoi periodico com pontos bem espalhados. ax > 1 achata as celulas. Devolve distancias e indices."""
    P = r.random((n, 2)) * [1, ax]
    for _ in range(rel):
        q = r.random((n * 12, 2)) * [1, ax]; i = cKDTree(P, boxsize=[1, ax]).query(q)[1]; d = (q - P[i] + [.5, ax / 2]) % [1, ax] - [.5, ax / 2]
        c = np.maximum(np.bincount(i, minlength=n), 1); P = (P + np.c_[np.bincount(i, d[:, 0], n), np.bincount(i, d[:, 1], n)] / c[:, None] * .7) % [1, ax]
    Q = np.c_[((X + dx) % 1).ravel(), (((Y + dy) % 1) * ax % ax).ravel()]; d, i = cKDTree(P, boxsize=[1, ax]).query(Q, k=k); return d.reshape(N, N, k), i.reshape(N, N, k), P, Q.reshape(N, N, 2)
def planos(r, n, forca, dx=0, dy=0, ax=1.):
    """Pedra talhada: cada celula e um plano com inclinacao propria. Altura, borda 0..1 e indice."""
    d, i, P, Q = celulas(r, n, dx, dy, ax); v = (Q - P[i[..., 0]] + [.5, ax / 2]) % [1, ax] - [.5, ax / 2]; T = r.normal(size=(n, 2)) * forca; b = r.random(n)
    return b[i[..., 0]] * .55 + (v * T[i[..., 0]]).sum(-1) * np.sqrt(n), (d[..., 1] - d[..., 0]) * np.sqrt(n), i[..., 0]
def pinceladas(cor, r, n, warp=.006):
    """Achata a cor em toques de pincel, para parecer pintado a mao."""
    d, i, P, _ = celulas(r, n, (ruido(r, 9, 2) - .5) * warp * 4, (ruido(r, 9, 2) - .5) * warp * 4, 1.6, 1, 1); p = (P * [N, N / 1.6]).astype(int) % N; return cor[p[:, 1], p[:, 0]][i[..., 0]]
def mapa(c, *pares):
    """Rampa de cor: c em 0..1, pares (posicao, cor)."""
    xs = [p for p, _ in pares]; cs = np.array([rgb(h) for _, h in pares]); return np.stack([np.interp(c, xs, cs[:, k]) for k in range(3)], -1)
def mix(a, b, m): return a + (b - a) * np.clip(m, 0, 1)[..., None]
def riscos(r, n, cores, comp, larg, ang, esp, pts=4, S=2, base=None, curva=.5):
    """Desenha n laminas curvas (relva, folhas) da mais funda para a mais clara. Devolve cor RGBA e altura."""
    im = Image.new("RGBA", (N * S, N * S), (0, 0, 0, 0)); al = Image.new("L", (N * S, N * S), 0); d, e = ImageDraw.Draw(im), ImageDraw.Draw(al); M = N * S
    for k in range(n):
        t = k / n; c = cores[min(len(cores) - 1, int(len(cores) * np.clip(t + r.normal() * .13, 0, .999)))]; c = np.clip(rgb(c) * r.uniform(.93, 1.07), 0, 1); a = np.radians(ang + r.normal() * esp); L = comp * r.uniform(.6, 1.3) * M; W = larg * r.uniform(.7, 1.25) * M
        x, y = r.random(2) * M; w = r.normal() * curva; p = []
        for s in range(pts + 1): q = s / pts; aa = a + w * q; p.append((x + np.cos(aa) * L * q, y + np.sin(aa) * L * q, W * np.sin(np.pi * min(1, .18 + q * .82)) ** .8))
        ld = [(px - np.sin(a) * w_, py + np.cos(a) * w_) for px, py, w_ in p] + [(px + np.sin(a) * w_, py - np.cos(a) * w_) for px, py, w_ in p[::-1]]; cor = tuple(int(v * 255) for v in c) + (255,)
        for ox in (-M, 0, M):
            for oy in (-M, 0, M):
                if -L * 1.2 < x + ox < M + L * 1.2 and -L * 1.2 < y + oy < M + L * 1.2:
                    d.polygon([(a_ + ox, b_ + oy) for a_, b_ in ld], fill=cor); e.polygon([(a_ + ox, b_ + oy) for a_, b_ in ld], fill=int(70 + 185 * t))
    return np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255, np.asarray(al.resize((N, N), Image.LANCZOS), float) / 255
def salva(nome, cor, h, forca=6., asp=.9, asp_var=.08, a=None):
    cor = np.clip(cor, 0, 1); gx, gy = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * forca, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * forca; n = np.stack([-gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    q = lambda v: (np.clip(v, 0, 1) * 255 + .5).astype("u1"); im = q(cor) if a is None else np.dstack([q(cor), q(a)]); Image.fromarray(im).save(f"{D}/{nome}_cor.png"); Image.fromarray(q(n * .5 + .5)).save(f"{D}/{nome}_normal.png"); Image.fromarray(q(asp + (.5 - h) * asp_var * 2)).save(f"{D}/{nome}_aspero.png")
norm = lambda h: (h - h.min()) / (h.max() - h.min() + 1e-9)

def relva(nome="relva", fundo=("#47653f", "#557546"), cores=("#47643f", "#4f6f43", "#587a48", "#63864e", "#6f9255", "#7f9f5e"), n=3400, sem=1, extra=None):
    r = np.random.default_rng(sem); m = ruido(r, 3, 3); base = mapa(m, (.25, fundo[0]), (.75, fundo[1])); c, al = riscos(r, n, cores, .068, .0060, -90, 46); cor = base * (1 - c[..., 3:]) + c[..., :3] * c[..., 3:]; h = g(al, .8)
    so = norm(h - g(h, 9)); cor *= (.84 + .22 * suave(.15, .8, so))[..., None]; cor = mix(cor, np.stack([g(cor[..., k], 5) for k in range(3)], -1), np.full((N, N), .28)); cor *= (.90 + .20 * m)[..., None]; cor = mix(cor, cor * rgb("#fff3cc") * 1.06, suave(.55, .9, ruido(r, 2, 2)) * .35)
    if extra: cor, h = extra(r, cor, h)
    salva(nome, cor, h, 2.2, .96)
def folhas():
    def ex(r, cor, h):
        c, al = riscos(r, 330, ("#5a5436", "#6a6238", "#7f6a3e", "#8f6e42", "#6f7f47", "#64794a"), .034, .0100, 0, 180, 5, curva=.9); so = g(c[..., 3], 3); cor = cor * (1 - .45 * np.roll(so, 4, 0))[..., None]; a = c[..., 3:]; return cor * (1 - a) + c[..., :3] * a, np.maximum(h * .6, al * c[..., 3])
    relva("folhas", ("#3f5938", "#4c693f"), ("#3f5838", "#48643d", "#517043", "#5c7c49", "#688950"), 3000, 2, ex)
def musgo():
    r = np.random.default_rng(3); d, i, P, Q = celulas(r, 420, (ruido(r, 6) - .5) * .05, (ruido(r, 6) - .5) * .05); b = np.sqrt(np.clip(1 - (d[..., 0] * np.sqrt(420) * 1.25) ** 2, 0, 1)); f = ruido(r, 60, 2); h = norm(b * .7 + f * .35 + ruido(r, 4) * .5); t = r.random(420)[i[..., 0]]
    cor = mapa(np.clip(h * .8 + t * .2, 0, 1), (.15, "#33482c"), (.45, "#4f6d38"), (.7, "#6f9146"), (.95, "#a3bd62")); salva("musgo", mix(cor, pinceladas(cor, r, 14000), .6), g(h, 1), 5, .96)
def terra():
    r = np.random.default_rng(4); m, f = ruido(r, 4, 5), ruido(r, 40, 2); h = m * .7 + f * .15; cor = mapa(m, (.2, "#5f4a39"), (.5, "#7c6049"), (.8, "#8f7256")); cor = mix(cor, pinceladas(cor, r, 7000), .75)
    d, i, P, Q = celulas(r, 260, (ruido(r, 14, 2) - .5) * .02, (ruido(r, 14, 2) - .5) * .02, rel=1); s = r.random(260) ** 2.2 * .55 + .18; s[r.random(260) < .72] = 0; e = d[..., 0] * np.sqrt(260) / np.maximum(s[i[..., 0]], 1e-3); pe = np.sqrt(np.clip(1 - e ** 2, 0, 1)); on = e < 1; t = r.random(260)[i[..., 0]]
    so = g(on.astype(float), 4); cor *= (1 - .38 * np.roll(so, 5, 0) * ~on)[..., None]; pc = mapa(np.clip(pe * .75 + t * .3, 0, 1), (.1, "#5a4f50"), (.6, "#84786f"), (1, "#a79a8c")); cor = np.where(on[..., None], pc, cor); h = norm(h + pe * .45 * on); cor = mix(cor, cor * .8, suave(.62, .72, 1 - ruido(r, 9, 3)) * .6); salva("terra", cor, g(h, .8), 7, .93)
def lama():
    r = np.random.default_rng(5); m = ruido(r, 5, 4); h = norm(m + ruido(r, 22, 2) * .25); cor = mapa(h, (.15, "#3a322c"), (.5, "#544639"), (.85, "#75614c")); salva("lama", mix(cor, pinceladas(cor, r, 5000), .7), g(h, 1.5), 7, .62, .25)
def pedra(nome, sem, tons, n1, n2, ax, estrato=0., rach=.5, musgo_=0., forca=8.):
    """Pedra talhada a mao: planos grandes, lascas pequenas, quina clara e fresta escura."""
    r = np.random.default_rng(sem); wx, wy = (ruido(r, 4, 2) - .5) * .085, (ruido(r, 4, 2) - .5) * .065; h1, b1, i1 = planos(r, n1, .55, wx, wy, ax); h2, b2, i2 = planos(r, n2, .5, wx * .6, wy * .6, ax * .9); gr = ruido(r, 30, 3)
    est = ruido(r, 9, 3, 1., .16) if estrato else 0; h = h1 * .9 + h2 * .22 + gr * .05 + est * estrato; h = norm(g(h, .9)); tom = norm(h1 * .55 + h2 * .22 + ruido(r, 3) * .5 + (est * estrato * .9)); cor = mapa(tom, *[(.08 + .84 * k / (len(tons) - 1), t) for k, t in enumerate(tons)]); cor = mix(cor, pinceladas(cor, r, 5200), .8)
    fm = suave(.38, .62, ruido(r, 4, 2)); fres, lasc = (1 - suave(.0, .15, b1)) * (.25 + .75 * fm), (1 - suave(0, .09, b2)) * (1 - .6 * fm); luz = np.clip((g(h, 1) - g(np.roll(h, (-5, -5), (0, 1)), 2)) * 5, -1, 1); cor *= (1 + .24 * luz)[..., None]; cor = mix(cor, cor * .42, fres * rach * 1.15); cor = mix(cor, cor * .74, lasc * rach * .6)
    br = suave(.14, .22, b1) * (1 - suave(.22, .42, b1)) * suave(.0, .5, luz + .3); cor = mix(cor, np.clip(cor * 1.28 + .05, 0, 1), br * .55); cor = mix(cor, rgb("#8f8a78") * (.7 + .5 * tom)[..., None], suave(.66, .8, ruido(r, 6, 3)) * (.35 if musgo_ else 0))
    if musgo_: k = suave(.60, .74, ruido(r, 5, 4) + gr * .18 - .08 + fres * .1) * musgo_; cor = mix(cor, mapa(gr, (.3, "#4a6137"), (.7, "#7b9650")), k)
    salva(nome, cor, h - fres * .22 * rach, forca, .88)
def rocha(): pedra("rocha", 6, ("#55506a", "#6f6a80", "#8b8698", "#a9a3ae", "#c6bfc2"), 12, 70, 1.15, 0, .50, .60)
def penhasco(): pedra("penhasco", 7, ("#47435a", "#615c74", "#7d778c", "#9a939f", "#b9afb4"), 13, 70, 1.7, .40, .55, .22, 8.)
def estrato(): pedra("estrato", 21, ("#3d3a50", "#544f68", "#6b667f", "#858093", "#a49da8"), 11, 60, .62, .0, .60, .12, 8.)
def pico(): pedra("pico", 8, ("#8d90a8", "#a9aec2", "#c6ccda", "#e0e5ec", "#f6f8f9"), 18, 90, 1.3, 0, .25, 0, 4.5)
def areia():
    r = np.random.default_rng(9); m = ruido(r, 3, 4); o = .5 + .5 * np.sin(2 * np.pi * (Y * 13 + (ruido(r, 3, 2) - .5) * 1.5)); h = m * .6 + o * .22; cor = mapa(norm(h), (.1, "#9c8b70"), (.5, "#b5a486"), (.9, "#cdbf9f")); cor = mix(cor, pinceladas(cor, r, 6000), .6)
    d, i, P, Q = celulas(r, 300, (ruido(r, 14, 2) - .5) * .03, (ruido(r, 14, 2) - .5) * .03, rel=0); s = np.where(r.random(300) < .10, .12 + .25 * r.random(300), 0); e = d[..., 0] * np.sqrt(300) / np.maximum(s[i[..., 0]], 1e-3); on = e < 1; pc = mapa(np.sqrt(np.clip(1 - e ** 2, 0, 1)), (0, "#92836b"), (1, "#bfae91")); cor = np.where(on[..., None], pc, cor); salva("areia", cor, g(norm(h + on * .3), 1), 4, .9)
def seixo():
    r = np.random.default_rng(10); wx, wy = (ruido(r, 10, 2) - .5) * .018, (ruido(r, 10, 2) - .5) * .018; n = 230; d, i, P, Q = celulas(r, n, wx, wy, rel=3); b = (d[..., 1] - d[..., 0]) * np.sqrt(n); alt = suave(.05, .55, b); tx = r.random(n)[i[..., 0]]; ma = ruido(r, 24, 3)
    cor = mapa(tx * .75 + ma * .25, (.1, "#6a6577"), (.35, "#8a8492"), (.6, "#a79f9d"), (.8, "#b9a78c"), (.95, "#cfc6bd")); luz = (g(alt, 2) - np.roll(g(alt, 2), (-7, -7), (0, 1))) * 1.3; cor *= (.62 + .42 * alt + luz * .5)[..., None]; cor = np.where((alt < .08)[..., None], mapa(ma, (.3, "#3e3a38"), (.7, "#5b5148")), cor); salva("seixo", mix(cor, pinceladas(cor, r, 12000), .35), norm(alt + tx * .2), 6, .75, .2)
TUDO = dict(relva=relva, folhas=folhas, musgo=musgo, terra=terra, lama=lama, rocha=rocha, penhasco=penhasco, estrato=estrato, pico=pico, areia=areia, seixo=seixo)
def margem():
    """Faixa da margem: V de cima para baixo = relva, franja caindo, barranco com raizes, seixos, areia molhada. U repete."""
    r = np.random.default_rng(11); A = lambda n: np.asarray(Image.open(f"{D}/{n}_cor.png").convert("RGB"), float) / 255; rel, ter, sei, are = A("relva"), A("terra"), A("seixo"), A("areia"); on = (ruido(r, 5, 3) - .5) * .10
    cor = mix(ter * .80, sei, suave(.50, .60, Y + on)); cor = mix(cor, are * rgb("#c9c4b4"), suave(.74, .84, Y + on * 1.3)); cor = mix(cor, are * rgb("#5f8f8c"), suave(.88, 1.0, Y + on * .6)); cor *= (1 - .50 * np.exp(-((Y - .25) / .09) ** 2))[..., None]; h = ruido(r, 20, 3) * .3
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(34):
        x, y, a = r.random() * N, r.uniform(.17, .26) * N, r.normal() * .5 + np.pi / 2; w = r.uniform(5, 13); c = tuple(int(v * 255) for v in rgb(r.choice(["#5e4838", "#6f5644", "#4d3b30"]))); p = [(x, y)]
        for s in range(14): a += r.normal() * .28; a += (np.pi / 2 - a) * .12; x += np.cos(a) * 17; y += np.sin(a) * 17; p.append((x, y))
        for s, (q0, q1) in enumerate(zip(p, p[1:])):
            for o in (-N, 0, N): ww = w * (1 - s / 15); d.line([(q0[0] + o, q0[1]), (q1[0] + o, q1[1])], fill=c + (255,), width=max(1, int(ww))); d.line([(q0[0] + o - ww * .25, q0[1]), (q1[0] + o - ww * .25, q1[1])], fill=tuple(min(255, int(v * 1.35)) for v in c) + (255,), width=max(1, int(ww * .3)))
    q = np.asarray(im, float) / 255; cor = cor * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]; h = h + q[..., 3] * .3
    topo = suave(.19, .15, Y) if False else 1 - suave(.13, .16, Y + on * .3); cor = mix(cor, rel, topo); im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); C = ("#47643f", "#4f6f43", "#587a48", "#63864e", "#6f9255", "#7f9f5e")
    for k in range(620):
        x, y0 = r.random() * N, r.uniform(.07, .155) * N; L, w, v = r.uniform(.07, .17) * N * (1.25 if k % 7 == 0 else 1), r.uniform(5, 9), r.normal() * 22; c = tuple(int(z * 255 * r.uniform(.92, 1.06)) for z in rgb(C[min(5, int(k / 620 * 6))])) + (255,)
        for o in (-N, 0, N): d.polygon([(x + o - w, y0), (x + o + v * .3 - w * .8, y0 + L * .5), (x + o + v, y0 + L), (x + o + v * .3 + w * .8, y0 + L * .5), (x + o + w, y0)], fill=c)
    q = np.asarray(im, float) / 255; so = g(q[..., 3], 7) * suave(.1, .2, Y); cor *= (1 - .35 * so * (1 - q[..., 3]))[..., None]; cor = cor * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]; salva("margem", cor, norm(h + q[..., 3] * .5), 4, .9)
def espuma():
    """Linha de espuma: V 0 = agua aberta, V 1 = terra. So a cor e o recorte; a malha acompanha a margem."""
    r = np.random.default_rng(12); a1, a2 = (ruido(r, 5, 2, 1., 2.) - .5) * .30, (ruido(r, 4, 2, 1., 2.) - .5) * .30; f = ruido(r, 9, 2); l1 = suave(.80, .84, Y + a1) * (1 - .8 * suave(.62, .66, f) * (1 - suave(.84, .88, Y))); l2 = np.exp(-((Y - .56 + a2) / .030) ** 2) * suave(.34, .46, f); l3 = np.exp(-((Y - .30 + a2 * .7) / .020) ** 2) * suave(.50, .60, f) * .7
    al = np.clip(np.maximum.reduce([l1 * .92, l2 * .60, l3 * .45]), 0, 1) * suave(0, .06, Y); cor = mapa(np.clip(al + (f - .5) * .3, 0, 1), (0, "#bfe3e0"), (.6, "#e6f5f2"), (1, "#ffffff")); salva("espuma", cor, al * .5, 1, .85, a=al * .86)
def correnteza():
    """Linhas de agua correndo, para as fitas dos rios: corre no sentido vertical da imagem."""
    r = np.random.default_rng(13); w = (ruido(r, 2, 2) - .5) * .12; q = ruido(r, 7, 2, 1., 5.) ; q2 = ruido(r, 13, 2, 1., 6.); X2 = (X + w) % 1; ix, iy = (X2 * N).astype(int) % N, (Y * N).astype(int); a = np.exp(-((q[iy, ix] - .5) / .018) ** 2) * suave(.40, .56, ruido(r, 4, 2)) * .95 + np.exp(-((q2[iy, ix] - .5) / .016) ** 2) * suave(.46, .6, ruido(r, 5, 2)) * .6
    a = np.clip(g(a, 1.2), 0, 1) * .42 * suave(.50, .66, ruido(r, 2, 2)) * suave(0, .14, X) * suave(0, .14, 1 - X); salva("correnteza", mapa(a, (0, "#9fd6d3"), (1, "#f2fbfa")), a, 1, .6, a=a)
def redemoinho():
    """Aneis de agua parada que giram devagar nos lagos."""
    r = np.random.default_rng(14); x, y = X - .5, Y - .5; R_, T = np.hypot(x, y * 1.0), np.arctan2(y, x); a = np.zeros((N, N))
    for k, (q, f, e) in enumerate(((.44, .8, .006), (.36, 2.1, .008), (.27, 3.9, .007), (.18, 5.2, .009), (.10, .4, .008))): rr = q + .018 * np.sin(T * 2 + f) + .010 * np.sin(T * 5 + f * 3) + .020 * ((T + f) % (2 * np.pi)) / 6.28; a = np.maximum(a, np.exp(-((R_ - rr) / e) ** 2) * suave(.12, .45, .5 + .5 * np.sin(T * (1 if k % 2 else 2) + f * 1.7)))
    a = g(np.clip(a, 0, 1), 1) * (1 - suave(.44, .5, R_)); salva("redemoinho", mapa(a, (0, "#a9dad6"), (1, "#eefaf8")), a, 1, .6, a=a)
def franja():
    """Relva caindo da beira dos paredoes: V 0 = encosta na borda, V 1 = pontas. Recorte por transparencia."""
    r = np.random.default_rng(15); S = 2; M = N * S; im = Image.new("RGBA", (M, M), (0, 0, 0, 0)); d = ImageDraw.Draw(im); C = ("#3c5537", "#47643f", "#4f6f43", "#587a48", "#63864e", "#6f9255", "#7f9f5e")
    for k in range(560):
        t = k / 560; x, y0 = r.random() * M, r.uniform(-.06, .30) * M * (1 - .5 * t); L, w, v = r.uniform(.30, .62) * M * (1.2 if k % 9 == 0 else 1) * (1 - .25 * t), r.uniform(.011, .020) * M, r.normal() * .05 * M; c = rgb(C[min(6, int(np.clip(t + r.normal() * .12, 0, .999) * 7))]); c = tuple(int(z * 255 * r.uniform(.93, 1.06)) for z in c) + (255,)
        for o in (-M, 0, M): d.polygon([(x + o - w, y0), (x + o + v * .25 - w * .9, y0 + L * .5), (x + o + v, y0 + L), (x + o + v * .25 + w * .9, y0 + L * .5), (x + o + w, y0)], fill=c)
    q = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255; a = np.maximum(q[..., 3], (Y < .18).astype(float)); cor = np.where(q[..., 3:] > .02, q[..., :3] / np.maximum(q[..., 3:], .02), rgb("#4b6a3c")); cor *= (.90 - .34 * suave(.20, 1, Y))[..., None]; salva("franja", cor, a * .5, 1.5, .95, a=suave(.35, .65, a))
DEPOIS = dict(franja=franja, margem=margem, espuma=espuma, correnteza=correnteza, redemoinho=redemoinho)
def faz(n): (TUDO.get(n) or DEPOIS[n])(); return n
if __name__ == "__main__":
    os.makedirs(D, exist_ok=True); L = sys.argv[1:] or [*TUDO, *DEPOIS]; A = [n for n in L if n in TUDO]; B = [n for n in L if n in DEPOIS]
    with ProcessPoolExecutor(4) as e: print("pintadas:", *list(e.map(faz, A)), *list(e.map(faz, B)))
