"""Carvalho das Terras Altas: a arvore mais comum do mapa."""
# IDEIA     carvalho que cresceu brigando com o vento: cada um venceu de um jeito
# SILHUETA  A largo e baixo, como guarda-chuva torto; B alto com coroa partida; C jovem de copa unica; D velho, tronco deitado que voltou a subir
# CORES     60 salvia | 30 casca #6d5c52 | 10 cobre em um galho so
# ESCALA    x2.2 no jogo: 30 a 42 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Carvalhos", 21)
K = tinta("madeira", CASCA, veio=1.5, escala=.8)

def copas(v, L, eixo, raios, tons=SALVIA):
    for i, (t, c, tam, cs, lob, tri, dist) in enumerate(L):
        galho(v, i, eixo, raios, t, (c[0], c[1], c[2] - tam[2] * .35), K)
        nuvem(f"{v}c{i}", c, tam, tons=cs or tons, lobulos=lob, triangulos=tri, giro=37 * i, comp=1.35, larg=.92, dist=dist)

with variante("CarvalhoA", -16) as v:
    e, r = [(0, 0, -.2), (.2, 0, 1.8), (-.15, .1, 3.6), (.5, .1, 5.4), (.3, .1, 7.2)], [1.05, .78, .66, .58, .36]
    tubo(v + "tronco", e, r, n=9, lados=8, tinta=K); raizes(v, K, 1.0, (-95, -20, 50, 130, 205), (1.1, 2.0), 1.1)
    copas(v, [(.62, (-4.0, -.4, 8.1), (3.4, 2.9, 1.5), None, 6, 120, .74), (.70, (4.1, -.6, 7.3), (3.2, 2.7, 1.35), None, 5, 110, .74), (.9, (.3, .3, 9.9), (4.0, 3.4, 1.9), None, 6, 140, .74), (.8, (1.2, 3.4, 8.3), (2.6, 2.3, 1.25), None, 5, 90, .76), (.55, (-1.6, -3.1, 6.6), (1.9, 1.6, .76), COBRE, 4, 70, .74)], e, r)
with variante("CarvalhoB", -3) as v:
    e, r = [(0, 0, -.2), (-.25, .1, 2.6), (.2, 0, 5.4), (-.1, .1, 8.0), (.5, .1, 10.6)], [1.0, .74, .62, .52, .30]
    tubo(v + "tronco", e, r, n=10, lados=8, tinta=K); raizes(v, K, .95, (-110, -35, 40, 110, 190), (.9, 1.7), 1.2)
    escavar(pecas()[-6], "gota", (-.12, 3.5), (.62, 1.15), fundo=.38, casca=.12, corte="#8d7866")
    copas(v, [(.55, (-2.9, -.5, 8.0), (2.3, 2.1, 1.25), None, 5, 90, .74), (.66, (2.9, -.3, 9.1), (2.5, 2.1, 1.3), None, 5, 90, .74), (.82, (-2.0, .7, 11.0), (2.7, 2.4, 1.5), None, 5, 105, .74), (.96, (1.3, .2, 13.0), (2.9, 2.6, 1.8), None, 6, 120, .74), (.72, (.5, 2.5, 10.1), (2.0, 1.9, 1.2), None, 4, 75, .76)], e, r)
with variante("CarvalhoC", 6.5) as v:
    e, r = [(0, 0, -.2), (.25, 0, 1.5), (.05, 0, 3.2), (.35, 0, 4.8)], [.52, .38, .32, .2]
    tubo(v + "tronco", e, r, n=7, lados=7, tinta=K); raizes(v, K, .5, (-90, 20, 140), (.5, .76), .6)
    copas(v, [(.95, (.4, 0, 6.3), (2.5, 2.3, 1.9), None, 6, 120, .68), (.6, (-1.5, -.7, 4.7), (1.4, 1.2, .74), None, 4, 60, .68), (.72, (1.9, .5, 5.0), (1.3, 1.2, .8), None, 4, 60, .68)], e, r)
with variante("CarvalhoD", 17) as v:
    e, r = [(-2.6, 0, -.25), (-1.9, 0, 1.3), (-.2, .1, 2.5), (1.9, 0, 3.1), (3.3, 0, 4.7), (3.1, .1, 7.0)], [1.15, .92, .80, .74, .62, .36]
    tubo(v + "tronco", e, r, n=12, lados=8, tinta=K)
    for o in (raizes,): o(v, K, 1.1, (-100, 100, 170, 215, 140), (1.2, 2.3), 1.3)
    mover([p for p in pecas() if p.name.startswith(v + "rz")], pos=(-2.6, 0, 0))
    tubo(v + "escora", [(1.7, 0, 3.0), (1.5, -.5, 1.4), (1.9, -.9, -.3)], [.42, .30, .16], n=5, lados=6, ponta="fina", tinta=K)
    copas(v, [(.96, (3.1, .1, 8.9), (3.5, 3.0, 1.8), None, 6, 130, .74), (.78, (6.1, -.5, 6.5), (2.5, 2.2, 1.25), None, 5, 90, .74), (.62, (.3, .6, 6.0), (2.6, 2.3, 1.3), None, 5, 90, .74), (.30, (-3.6, -.6, 4.6), (1.7, 1.5, .76), COBRE, 4, 65, .72)], e, r)
fecha(PASTA, foco=(-16, 0, 5, 12), dist=70)
