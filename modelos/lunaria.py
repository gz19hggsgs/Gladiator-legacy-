"""Lunaria: arvore luminosa dos vales de sombra. Rara no mapa."""
# IDEIA     duas mudas que se abracaram para guardar um pedaco da lua; a luz delas pinga em vagens
# SILHUETA  A dois troncos trancados e copa em cuia, vagens penduradas; B cajado de pastor com uma lanterna so; C muda de tres folhas-cuia
# CORES     60 azul-petroleo #3a6173 | 30 tronco violeta #5a4f66 | 10 ciano aceso #7fe6e0
# ESCALA    x2.2 no jogo: 12 a 32 studs; grupos Luz em neon
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Lunarias", 26)
K = tinta("madeira", "#5d5269", veio=1.3, escala=.8); N = tinta("neon", "#7fe6e0"); CAL = tinta("pele", "#3a6173", cor2="#8cc7c0")

def vagem(v, i, topo, fio, e):
    p = Vector(topo); q = p + Vector((0, 0, -fio)); tubo(f"{v}fio{i}", [p, p.lerp(q, .5) + Vector((.12 * e, 0, 0)), q], [.05, .05, .07], n=3, lados=3, tinta=K)
    mover([torno(f"{v}calice{i}", [(.07, .16), (.30, -.10), (.38, -.46), (.24, -.60)], 6, bisel=0, tinta=CAL), torno(f"{v}luz{i}", [(0, -.34), (.29, -.56), (.26, -.95), (0, -1.38)], 6, bisel=0, tinta=N, grupo="Luz")], esc=e, pos=q)

def cuia(v, i, c, tam, tri=90, dist=.66):
    return nuvem(f"{v}c{i}", c, tam, tons=LUAR, lobulos=6, triangulos=tri, giro=31 * i, comp=1.15, larg=.80, dist=dist, erguer=34)

with variante("LunariaA", -9) as v:
    P = [[], []]; H = 7.6
    for k in (0, 1):
        for i in range(9):
            t = i / 8; g = k * 180 + t * 400 + 20; q = .78 * (1 - .35 * t) + (.9 * max(0, t - .78) * 4); P[k].append(graus(g, q, -.25 + H * t))
        tubo(f"{v}tronco{k}", P[k], [.72, .60, .52, .48, .44, .40, .36, .32, .26], n=16, lados=6, tinta=K)
    raizes(v, K, .9, (-110, -40, 30, 100, 170, 230), (1.0, 2.1), .9)
    for i, (c, tam, tri) in enumerate([((-2.7, -.3, 8.7), (2.6, 2.3, 1.0), 84), ((2.7, .3, 9.2), (2.6, 2.4, 1.0), 84), ((.1, .2, 10.7), (3.0, 2.7, 1.3), 100), ((.2, 2.6, 8.3), (1.9, 1.7, .8), 60)]):
        tubo(f"{v}g{i}", [P[i % 2][7], (P[i % 2][8] + Vector(c)) / 2, Vector(c) - Vector((0, 0, .3))], [.30, .22, .12], n=4, lados=5, tinta=K); cuia(v, i, c, tam, tri)
    for i, (x, y, z, f, e) in enumerate([(-4.1, -.9, 8.3, 1.2, 1.0), (-2.4, -1.7, 8.2, 2.3, 1.2), (3.9, -.6, 8.8, 1.7, 1.15), (2.2, -1.4, 8.7, .9, .85), (4.3, 1.1, 8.8, 2.6, .9), (-3.4, 1.3, 8.2, 1.9, .9), (.4, 3.4, 7.9, 1.5, 1.0)]): vagem(v, i, (x, y, z), f, e)
with variante("LunariaB", 0) as v:
    e, r = [(0, 0, -.25), (-.35, 0, 2.4), (-.5, 0, 5.2), (.2, 0, 7.6), (1.7, 0, 8.6), (3.0, 0, 7.8), (3.1, 0, 6.6)], [.62, .44, .38, .33, .27, .19, .09]
    tubo(v + "tronco", e, r, n=16, lados=7, tinta=K); raizes(v, K, .6, (-90, 0, 90, 190), (.8, 1.5), .8); vagem(v, 0, (3.1, 0, 6.7), .35, 2.1)
    for i, (c, tam, tri) in enumerate([((.4, 0, 9.0), (2.2, 2.0, .95), 84), ((-1.6, .2, 6.6), (1.35, 1.2, .62), 54)]):
        galho(v, i, e, r, (.62, .46)[i], (c[0], c[1], c[2] - .2), K, n=4); cuia(v, i, c, tam, tri, .60)
    vagem(v, 1, (-2.3, -.3, 6.4), .9, .8); vagem(v, 2, (-.9, -1.1, 8.8), 1.3, .9)
with variante("LunariaC", 7.5) as v:
    for j, (a, h, c) in enumerate(((-150, 3.4, 1.3), (-20, 4.6, 1.5), (90, 2.6, 1.0))):
        p = [graus(a, .15, -.2), graus(a, .25, h * .5), graus(a, c * .6, h), graus(a, c * 1.05, h * .93)]; tubo(f"{v}tronco{j}", p, [.22, .17, .13, .07], n=8, lados=5, tinta=K)
        raizes(f"{v}{j}", K, .2, (a - 25, a + 40), (.35, .7), .45, lados=4, fundo=-.3) if j < 2 else None
        cuia(v, j, graus(a, c * .8, h + .25), (c * .92, c * .84, .48), 44, .50); vagem(v, j, graus(a, c * 1.2, h - .05), .35 + .2 * j, .72)
fecha(PASTA, foco=(-11, -1, 7, 5), dist=70)
