"""Salgueiro das Brumas: margens do lago e do vale umido."""
# IDEIA     salgueiros que lavam o cabelo no lago: as franjas descem ate quase tocar a agua
# SILHUETA  A cascata redonda com fresta de porta na frente; B inclinado sobre a agua, franja so de um lado; C jovem, topete
# CORES     60 verde-amarelado #739460 | 30 casca cinza-oliva | 10 pontas claras #d0d693
# ESCALA    x2.4 no jogo: 20 a 34 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Salgueiros", 24)
K = tinta("madeira", "#6b6253", veio=1.5, escala=.8)

def franjas(v, L):
    """L = [(centro, raio, n, comprimento, (de, ate) em graus)]: fios de folhas que caem da borda da copa."""
    R = rnd(v, "fr"); M = Maco(v + "fios", SALGO)
    for c, a, n, h, (g0, g1) in L:
        for j in range(n):
            g = g0 + (g1 - g0) * (j + R.uniform(.2, .8)) / n; q = a * R.uniform(.78, 1.04); p = Vector(c) + graus(g, q); H = h * R.uniform(.62, 1.12); k = max(3, round(H / 1.05)); fora = graus(g + R.uniform(-25, 25)); tom = R.choice((0, 1, 1, 2))
            for s in range(k):
                t = s / k; o = p + fora * (.55 * math.sin(t * 2.2)) + Vector((0, 0, -H * t)); w = .78 * (1 - .40 * t)
                M.folha(min(2, tom + (1 if t > .62 else 0)), o, fora * (.34 * (1 - t) - .08) + Vector((R.uniform(-.1, .1), R.uniform(-.1, .1), -1)), fora, H / k * 1.9, w, cair=-.04, vinco=.30, meio=.34)
    M.fim(.55)

with variante("SalgueiroA", -11) as v:
    e, r = [(0, 0, -.2), (.25, 0, 2.2), (-.2, .1, 4.6), (.1, .1, 7.2)], [1.2, .90, .74, .48]
    tubo(v + "tronco", e, r, n=9, lados=8, tinta=K); raizes(v, K, 1.15, (-120, -50, 20, 90, 165, 215), (1.0, 2.0), 1.1)
    L = [(.66, (-3.0, -.4, 8.3), (2.6, 2.4, 1.2)), (.72, (3.0, .2, 8.0), (2.6, 2.3, 1.15)), (.98, (0, .3, 9.8), (3.2, 2.9, 1.5)), (.85, (.2, 2.9, 8.4), (2.3, 2.1, 1.1))]
    for i, (t, c, tam) in enumerate(L): galho(v, i, e, r, t, (c[0], c[1], c[2] - .4), K, n=4); nuvem(f"{v}c{i}", c, tam, tons=SALGO, lobulos=5, triangulos=84, giro=33 * i, comp=1.0, larg=.64, dist=.80)
    franjas(v, [((-3.0, -.4, 8.2), 2.5, 14, 5.6, (60, 285)), ((3.0, .2, 7.9), 2.5, 14, 5.4, (-120, 105)), ((.2, 2.9, 8.3), 2.2, 8, 5.6, (20, 160)), ((0, -.2, 9.0), 2.6, 6, 2.4, (-125, -55))])
with variante("SalgueiroB", 1) as v:
    e, r = [(-1.2, 0, -.25), (-.9, 0, 1.8), (.3, .1, 3.9), (2.4, 0, 5.6), (4.2, 0, 6.6)], [1.15, .90, .74, .58, .34]
    tubo(v + "tronco", e, r, n=11, lados=8, tinta=K); raizes(v, K, 1.0, (-110, 95, 150, 185, 220), (1.3, 2.5), 1.3); mover([p for p in pecas() if p.name.startswith(v + "rz")], pos=(-1.2, 0, 0))
    escavar(next(p for p in pecas() if p.name == v + "tronco"), "gota", (-.72, 2.2), (.8, 1.3), fundo=.45, casca=.14, corte="#8d8068")
    L = [(.60, (.6, -.5, 7.4), (2.3, 2.1, 1.15)), (.80, (3.4, .5, 8.0), (2.9, 2.5, 1.3)), (.98, (6.0, -.1, 7.0), (2.3, 2.0, 1.1))]
    for i, (t, c, tam) in enumerate(L): galho(v, i, e, r, t, (c[0], c[1], c[2] - .4), K, n=4); nuvem(f"{v}c{i}", c, tam, tons=SALGO, lobulos=5, triangulos=84, giro=33 * i, comp=1.0, larg=.64, dist=.80)
    franjas(v, [((3.4, .5, 7.8), 2.7, 20, 5.2, (-115, 130)), ((6.0, -.1, 6.8), 2.1, 16, 5.4, (-130, 130)), ((.6, -.5, 7.2), 2.2, 10, 3.0, (110, 290))])
with variante("SalgueiroC", 12) as v:
    e, r = [(0, 0, -.2), (-.2, 0, 1.8), (.1, 0, 3.8), (0, 0, 5.4)], [.55, .40, .32, .2]
    tubo(v + "tronco", e, r, n=7, lados=7, tinta=K); raizes(v, K, .52, (-90, 10, 130), (.5, 1.0), .6)
    nuvem(f"{v}c0", (0, 0, 6.3), (2.1, 1.95, 1.25), tons=SALGO, lobulos=6, triangulos=100, comp=.9, larg=.58, dist=.72); franjas(v, [((0, 0, 6.0), 1.95, 28, 3.7, (0, 360)), ((0, 0, 6.3), 1.2, 6, 1.6, (-150, 150))])
fecha(PASTA, foco=(-11, 0, 5, 9), dist=70)
