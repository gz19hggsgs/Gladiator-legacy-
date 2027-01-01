"""Betula de Prata: bosques claros do sudeste."""
# IDEIA     betulas que trocam de casca como cobra: o tronco claro descasca em tiras e mostra faixas escuras
# SILHUETA  A esguia com copa em chama; B trigemeas saindo do mesmo pe, cada uma para um lado; C curvada, topo pendendo como cana
# CORES     60 folha ouro-salvia #a3a768 | 30 casca #d9d2c6 com faixas #4b4550 | 10 tira de casca cobre
# ESCALA    x2.4 no jogo: 26 a 40 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Betulas", 23)
G = tinta("madeira", "#7d7270", veio=.8); OURO = [("#8f9a5c", "#b7b978"), ("#aeb26d", "#d8d193"), ("#cfc98a", "#f3eabb")]

def prata(v, eixo, raios, n=11):
    """Casca clara com riscos curtos deitados, como lenticelas de betula."""
    R = rnd(v, "prata"); M = []
    for i in range(n):
        p, q = eixo_em(eixo, raios, .03 + .90 * (i + R.uniform(-.3, .3)) / n); g = i * 137 - 90 + R.uniform(-30, 30); M.append(mancha(tuple(p + graus(g, q * .9)), (q * R.uniform(.7, 1.25), q * R.uniform(.7, 1.25), R.uniform(.06, .17)), "#4b4550", .9, .05))
    return tinta("pele", "#d2cabf", cor2="#a79fa0", manchas=M)

def tiras(v, eixo, raios, L):
    for i, (t, a, c) in enumerate(L):
        p, q = eixo_em(eixo, raios, t); M = Maco(f"{v}tira{i}", [("#b98461", "#ead6bd")]); M.folha(0, p + graus(a, q * .86), graus(a, .55, -1), graus(a), c, .34, cair=-.35, vinco=.25); M.fim(.5)

def copa(v, L):
    for i, (c, tam, lob, tri, dist) in enumerate(L): nuvem(f"{v}c{i}", c, tam, tons=OURO, lobulos=lob + 1, triangulos=tri, giro=41 * i, comp=.92, larg=.72, dist=dist * .76, erguer=30, baixo=-.75)

with variante("BetulaA", -8) as v:
    e, r = [(0, 0, -.2), (.15, 0, 4), (-.15, 0, 8), (.2, 0, 12), (.05, 0, 15.4)], [.52, .38, .32, .24, .10]
    tubo(v + "tronco", e, r, n=9, lados=7, tinta=prata(v, e, r)); raizes(v, G, .5, (-90, 10, 110, 200), (.4, .8), .5)
    L = [(.48, (-1.7, -.3, 8.9), (1.5, 1.3, 1.1)), (.56, (1.7, .2, 10.1), (1.6, 1.4, 1.15)), (.68, (-1.3, .4, 11.9), (1.5, 1.35, 1.15)), (.80, (1.1, -.3, 13.4), (1.35, 1.25, 1.1)), (.97, (0, 0, 15.9), (1.45, 1.35, 1.3))]
    for i, (t, c, tam) in enumerate(L): galho(v, i, e, r, t, (c[0], c[1], c[2] - .3), G, subir=.5, n=4)
    copa(v, [(c, tam, 4, 62, .56) for _, c, tam in L]); tiras(v, e, r, [(.16, -70, .9), (.30, -130, .7), (.38, 40, .8)])
with variante("BetulaB", 0) as v:
    for j, (top, k) in enumerate((((-2.6, -.2, 11.4), 1.0), ((1.1, .5, 13.6), 1.08), ((3.2, -.7, 9.2), .84))):
        x, y, h = top; o = graus(180 - j * 105, .42); e = [o + Vector((0, 0, -.2)), o + Vector((x * .10, y * .2, h * .3)), Vector((x * .45, y * .6, h * .64)), Vector(top)]; r = [.42 * k, .32 * k, .25 * k, .09]
        tubo(f"{v}tronco{j}", e, r, n=8, lados=6, tinta=prata(f"{v}{j}", e, r, 9))
        L = [((x - .9, y + .3, h * .76), (1.25, 1.1, .9)), ((x + .9, y - .2, h * .87), (1.3, 1.15, .95)), ((x, y, h + .5), (1.35, 1.25, 1.1))]
        for i, (c, tam) in enumerate(L[:2]): galho(v, j * 3 + i, e, r, .68 + .1 * i, (c[0], c[1], c[2] - .2), G, subir=.4, n=4)
        for i, (c, tam) in enumerate(L): nuvem(f"{v}c{j}{i}", c, tam, tons=OURO, lobulos=4, triangulos=48, giro=41 * i + j * 70, comp=.90, larg=.70, dist=.50, erguer=30, baixo=-.75)
        tiras(f"{v}{j}", e, r, [(.24, -80 + 50 * j, .7)])
    raizes(v, G, .8, (-100, -10, 70, 160, 215), (.4, .9), .6)
with variante("BetulaC", 8.5) as v:
    e, r = [(0, 0, -.2), (-.1, 0, 3.4), (.5, 0, 7.0), (2.1, 0, 9.8), (4.0, 0, 10.7), (5.3, 0, 9.9)], [.50, .38, .30, .24, .16, .06]
    tubo(v + "tronco", e, r, n=11, lados=7, tinta=prata(v, e, r, 12)); raizes(v, G, .48, (-100, 180, 100, 20), (.5, 1.0), .6)
    L = [(.60, (.4, -.3, 9.0), (1.3, 1.2, .95)), (.70, (2.4, .5, 11.2), (1.7, 1.4, 1.05)), (.85, (4.4, -.3, 11.5), (1.6, 1.35, 1.0)), (.97, (5.7, 0, 9.8), (1.15, 1.05, 1.1)), (.78, (3.2, -.6, 9.0), (1.1, 1.0, .85))]
    for i, (t, c, tam) in enumerate(L[:3] + L[4:]): galho(v, i, e, r, t, (c[0], c[1], c[2] - .2), G, subir=.3, n=4)
    copa(v, [(c, tam, 4, 60, .56) for _, c, tam in L]); tiras(v, e, r, [(.18, -60, .9), (.34, -120, .8)])
fecha(PASTA, foco=(0, 0, 4, 9), dist=70)
