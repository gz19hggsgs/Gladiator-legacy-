"""Plantas de agua e de margem: lago, rios e vale umido."""
# IDEIA     a beira d'agua tem andares: fundo que danca, tampa que flutua, cerca que balanca e degrau de pedra
# SILHUETA  A vitoria-regia; B ninfeia com flor; C taboas; D juncos; E alga-fita; F alga-pluma cobre; G iris; H pedras de margem; I musgo flutuante
# CORES     60 verde-agua #52806a | 30 verde-amarelado | 10 flor creme e lilas, taboa cobre
# ESCALA    x1.3 a x2 no jogo; pivo das folhas flutuantes na linha d'agua
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("PlantasAquaticas", 43)
T = tinta("folha", "#4a7560")

def folha_boia(n, c, r, g, cor=("#48775f", "#9cc08a"), aba=.0, lados=12, fenda=20):
    """Folha redonda que boia, com fenda e borda virada."""
    R = rnd(n); bm = bmesh.new(); t, b = bm.verts.new((0, 0, .05)), bm.verts.new((0, 0, -.07)); A, B, D = [], [], []
    for i in range(lados + 1): a = fenda + (360 - 2 * fenda) * i / lados; q = r * R.uniform(.94, 1.05); A.append(bm.verts.new((*graus(a, q * (.90 if aba else 1))[:2], .03))); B.append(bm.verts.new((*graus(a, q)[:2], .03 + aba)) if aba else A[-1]); D.append(bm.verts.new((*graus(a, q * .90)[:2], -.05)) if aba else None)
    for i in range(lados):
        bm.faces.new((A[i], A[i + 1], t))
        if aba: bm.faces.new((A[i], B[i], B[i + 1], A[i + 1])); bm.faces.new((B[i + 1], B[i], D[i], D[i + 1])); bm.faces.new((D[i + 1], D[i], b))
        else: bm.faces.new((A[i + 1], A[i], b))
    for i, s in ((0, 1), (lados, -1)): L = [t, b] + ([D[i], B[i]] if aba else []) + [A[i]]; bm.faces.new(L if s < 0 else L[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mover(fechar(bm, n, tinta=tinta("folha", cor[0], cor2=cor[1], nervura=.5), alt=lambda c: min(1, Vector((c[0], c[1])).length / r), facetas=True), pos=c, rot=(0, 0, g))
def taco(n, p, d, c, r, cor=("#7d4c33", "#b9784c")): return apontar(torno(n, [(.02, -.02), (r, .04), (r, c * .92), (.03, c), (.02, c + .28), (0, c + .42)], 6, bisel=0, tinta=tinta("pele", cor[0], cor2=cor[1])), p, Vector(p) + Vector(d))
def laminas(M, v, n, h, abre, W, r0=.3, tons=3, seg=3, c=(0, 0, 0)):
    R = rnd(v, "lam")
    for i in range(n):
        a = i * 137.5 + R.uniform(-20, 20); H = h * R.uniform(.68, 1.1); t = (i + .5) / n; o = Vector(c) + graus(a, r0 * math.sqrt(t), -.12); d = graus(a, abre * (.3 + t)); M.lamina(R.randrange(tons), [o + d * (s / seg) ** 2 + Vector((0, 0, H * s / seg * (1 - .12 * s / seg))) for s in range(seg + 1)], W * R.uniform(.8, 1.1), graus(a + 90), perfil=(.7, 1, .75, 0))

with variante("VitoriaRegia", -20) as v:
    for i, (x, y, r, g, a) in enumerate(((-1.5, .3, 2.1, 30, .34), (1.9, -.6, 1.55, 200, .28), (.5, 2.0, 1.15, 100, .22), (-.3, -2.0, .75, 320, 0))): folha_boia(f"{v}f{i}", (x, y, .0), r, g, ("#4e7c5f", "#a9c583"), a, 14 if r > 1 else 9, 9)
    for i in range(2): x, y = ((.55, -1.1), (2.9, 1.0))[i]; e = (1.0, .65)[i]; M = Maco(f"{v}p{i}", [("#c48f9c", "#f6e3df"), ("#e0b9bb", "#fff4ea")], "petala"); [M.folha(j // 6, (x, y, .02), graus(j * 60 + 30 * (j // 6), 1, .45 + .9 * (j // 6)), graus(j * 60 + 30 * (j // 6), -.6, 1), (.85 - .18 * (j // 6)) * e, .44 * e, cair=-.05, vinco=.4) for j in range(12)]; M.fim(.5); torno(f"{v}mi{i}", [(.16 * e, .05), (.12 * e, .34 * e), (0, .42 * e)], 6, pos=(x, y, 0), bisel=0, tinta=tinta("pele", "#d09a4e", cor2="#f3d79a"))
with variante("Ninfeia", -13) as v:
    for i, (x, y, r, g) in enumerate(((0, 0, .95, 20), (1.35, .55, .7, 140), (-1.2, .7, .75, 250), (.9, -1.15, .6, 60), (-.75, -1.1, .68, 300), (.35, 1.45, .55, 180))): folha_boia(f"{v}f{i}", (x, y, .012 * i), r, g, lados=10)
    for i, (x, y, e, t) in enumerate(((.35, -.45, .72, ("#8577b0", "#e0d6f2")), (-1.2, .25, .5, ("#8577b0", "#e0d6f2")))): M = Maco(f"{v}p{i}", [t, (t[1], "#ffffff")], "petala"); [M.folha(j // 7, (x, y, .03), graus(j * 51.4 + 25 * (j // 7), 1, .4 + 1.0 * (j // 7)), graus(j * 51.4, -.6, 1), (1 - .2 * (j // 7)) * e, .42 * e, cair=-.05, vinco=.4) for j in range(13)]; M.fim(.5)
with variante("Taboa", -7.5) as v:
    M = Maco(v, BREJO); laminas(M, v, 13, 4.3, 1.1, .30, .5); M.fim(.5)
    for i, (x, y, h, k) in enumerate(((0, 0, 5.2, .2), (-.45, .2, 4.3, -.3), (.5, -.15, 4.6, .45), (.15, .5, 3.7, .1), (-.2, -.5, 3.4, -.15))): t = Vector((x + k, y, h)); tubo(f"{v}h{i}", [(x, y, -.12), (x + k * .3, y, h * .55), t], [.06, .05, .045], n=3, lados=3, tinta=T); taco(f"{v}t{i}", t, (k * .25, 0, 1), .95, .15)
with variante("Junco", -3) as v:
    R = rnd(v)
    for i in range(16): a = i * 137.5; q = .75 * math.sqrt(i / 16); h = R.uniform(2.3, 3.9) * (1 - .25 * q); p = graus(a, q * 1.7, h) + Vector((.25, 0, 0)); tubo(f"{v}h{i}", [graus(a, q, -.12), graus(a, q * 1.2, h * .55), p], [.07, .06, .012], n=3, lados=3, ponta="fina", tinta=tinta("folha", ("#5f8a62", "#759a64", "#4d7a66")[i % 3]))
    for i in range(4): a = i * 90 + 30; torno(f"{v}e{i}", [(0, 0), (.13, .08), (.09, .24), (0, .32)], 5, pos=graus(a, .78 + .1 * i, 2.1 + .3 * i) + Vector((.1, 0, 0)), rot=(20, 30, 0), bisel=0, tinta=tinta("pele", "#8a6546", cor2="#cfa679")) if False else None
with variante("AlgaFita", 1.5) as v:
    M = Maco(v, [("#3a6b58", "#6ea27c"), ("#4c7f5e", "#90b97b"), ("#6d8f55", "#c3cf86")]); R = rnd(v)
    for i in range(8): a = i * 137.5; q = .6 * math.sqrt(i / 8); h = R.uniform(3.6, 6.6); f = R.uniform(0, 6); o = graus(a, q, -.1); M.lamina(i, [o + Vector((.40 * math.sin(s * 1.15 + f) * (s / 7) ** .6, .16 * math.cos(s * .9 + f), h * s / 7)) for s in range(8)], R.uniform(.44, .62), (0, 1, .1), vinco=.14, perfil=(.45, .9, 1, .95, .8, 0))
    M.fim(.5); pedra(v + "pe", (1.5, 1.2, .55), pos=(0, 0, -.12), cortes=9, bisel=0, tinta=tinta("pedra", "#6c7385", musgo=.5, cor2="#5b8060"))
with variante("AlgaPluma", 6) as v:
    M = Maco(v, [("#7f4437", "#bb7a58"), ("#9a5a43", "#d79d6e"), ("#b57a55", "#efcf9f")]); R = rnd(v)
    for i in range(6): a = i * 137.5; h = R.uniform(2.0, 3.5); o = graus(a, .32 * math.sqrt(i / 7), -.1); d = graus(a, R.uniform(.5, 1.2)); fronde(M, i, [o + d * (s / 8) ** 1.6 + Vector((.14 * math.sin(s * 1.0 + i), 0, h * s / 8)) for s in range(9)], .70, graus(a + 90 + R.uniform(-40, 40)), dente=.20)
    M.fim(.5); pedra(v + "pe", (1.1, .9, .45), pos=(0, 0, -.1), cortes=9, bisel=0, tinta=tinta("pedra", "#6c7385", musgo=.5, cor2="#5b8060"))
with variante("IrisDeMargem", 10.5) as v:
    M = Maco(v, [("#4a7a63", "#86ad86"), ("#5e8d68", "#a5c48d"), ("#7ba275", "#cadba0")])
    for k, x in enumerate((-.45, .5)):
        for i in range(6): a = -62 + 25 * i; o = Vector((x, .1 * k, -.12)); d = Vector((math.sin(math.radians(a)) * .9, .15 * (i % 2) - .07, math.cos(math.radians(a * .7)))); M.lamina(i, [o, o + d * 1.1, o + d * 2.1, o + d * (2.9 - .25 * abs(i - 2.5)) + Vector((.2 * (1 if a > 0 else -1), 0, -.15))], .34, (0, -1, 0), vinco=.14, perfil=(.9, 1, .8, 0))
    M.fim(.5)
    for i, (x, h, k) in enumerate(((-.5, 3.7, -.2), (.55, 3.2, .3))):
        t = Vector((x + k, -.1, h)); tubo(f"{v}h{i}", [(x, 0, -.12), (x + k * .4, -.05, h * .6), t], [.065, .055, .05], n=3, lados=3, tinta=T); M = Maco(f"{v}p{i}", [("#6f6bb0", "#b9b3e6"), ("#9d90cf", "#efe8fb")], "petala")
        for j in range(3): M.folha(0, t, graus(j * 120 + 30, 1, .25), graus(j * 120 + 30, -.2, 1), .82, .52, cair=.55, vinco=.3, meio=.58); M.folha(1, t, graus(j * 120 + 90, .42, 1), graus(j * 120 + 90, -1, .2), .74, .40, cair=.12, vinco=.35, meio=.56)
        M.fim(.5)
with variante("PedrasDeMargem", 17, assenta=.45) as v:
    P = tinta("pedra", "#7f7d90", musgo=.55, cor2="#6b8f52", rachaduras=.3); Q = tinta("pedra", "#6a6c82", musgo=.3, cor2="#5b8060", rachaduras=.3)
    for i, (x, y, a, b, h, t) in enumerate(((-2.3, .5, 2.6, 2.2, 1.5, P), (-.2, .1, 2.2, 2.0, 1.1, Q), (1.6, .6, 2.9, 2.3, 1.7, P), (3.4, -.2, 1.6, 1.4, .9, Q), (.5, -1.5, 1.4, 1.2, .7, Q), (-1.6, -1.3, 1.2, 1.1, .6, P))): pedra(f"{v}{i}", (a, b, h), pos=(x, y, 0), rot=(sorteio(-4, 4), sorteio(-5, 5), i * 47), cortes=12 if a > 2 else 9, bisel=.05 if a > 2 else 0, tinta=t)
    M = Maco(v + "ca", BREJO); laminas(M, v, 8, 1.9, .9, .22, .25, c=(.5, 1.3, .1)); laminas(M, v + "b", 6, 1.3, .7, .20, .2, c=(-1.1, .9, .1)); M.fim(.5)
fecha(PASTA, textura=1024, foco=(-20, -.5, .5, 5), dist=40, agua=("VitoriaRegia", "Ninfeia", "Taboa", "Junco"), chao="#7c8560")
