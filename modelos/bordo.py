"""Bordo de Cobre: pontos quentes de cor, usado com moderacao."""
# IDEIA     bordos que guardam o por do sol: patamares finos, um acima do outro, como brasas em prateleiras
# SILHUETA  A tronco em forquilha com patamares de bonsai; B alto e magro, patamares desencontrados; C arbustivo, tres hastes
# CORES     60 cobre #a8673f | 30 casca violeta-escura | 10 ponta dourada #e6bb88
# ESCALA    x2.1 no jogo: 16 a 32 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Bordos", 25)
K = tinta("madeira", "#55474b", veio=1.2, escala=.8); RUBRO = [("#7d4236", "#a8624a"), ("#9a5540", "#c98560"), ("#b87450", "#e5b488")]

def patamares(v, eixos, L, tons=COBRE):
    for i, (k, t, c, a, h, tri) in enumerate(L):
        e, r = eixos[k]; galho(v, i, e, r, t, (c[0], c[1], c[2] - h * .3), K, subir=.35, n=5)
        nuvem(f"{v}c{i}", c, (a, a * .88, h), tons=tons if i % 3 != 2 else RUBRO, lobulos=6, triangulos=tri, giro=29 * i, comp=1.0, larg=.86, dist=.56, erguer=26)

with variante("BordoA", -9) as v:
    a = ([(0, 0, -.2), (.2, 0, 1.6), (-.6, 0, 3.4), (-2.2, 0, 5.0), (-2.6, .1, 7.0)], [.85, .62, .48, .36, .2]); b = ([(.1, 0, 1.3), (.9, .1, 3.0), (2.3, .1, 4.4), (2.5, 0, 6.6), (1.7, 0, 8.8)], [.55, .46, .40, .32, .16])
    for i, (e, r) in enumerate((a, b)): tubo(f"{v}tronco{i}", e, r, n=10, lados=7, tinta=K)
    raizes(v, K, .82, (-100, -30, 60, 150, 210), (1.0, 1.9), .9)
    patamares(v, (a, b), [(0, .62, (-4.4, -.4, 5.2), 2.1, .72, 78), (0, .98, (-2.6, .2, 7.7), 2.5, .85, 90), (1, .60, (4.5, .1, 5.5), 2.2, .75, 78), (1, .97, (1.6, 0, 9.5), 2.9, 1.0, 105), (1, .75, (3.9, .6, 7.5), 1.7, .62, 60)])
with variante("BordoB", 1) as v:
    a = ([(0, 0, -.2), (-.3, 0, 3), (.4, 0, 6.4), (-.1, 0, 9.8), (.4, 0, 12.6)], [.70, .52, .42, .30, .12]); tubo(v + "tronco", *a, n=10, lados=7, tinta=K); raizes(v, K, .68, (-90, 0, 100, 190), (.8, 1.4), .8)
    patamares(v, (a,), [(0, .36, (-2.1, -.4, 5.7), 1.6, .6, 60), (0, .48, (2.4, .2, 7.0), 1.8, .65, 66), (0, .62, (-2.1, .3, 8.7), 1.95, .7, 70), (0, .78, (1.9, -.3, 10.5), 1.75, .65, 66), (0, .98, (.3, .1, 13.0), 1.9, .9, 76)])
with variante("BordoC", 9) as v:
    E = [([(0, 0, -.2), (-.5, 0, 1.6), (-1.6, -.2, 3.2), (-1.9, -.2, 4.6)], [.34, .28, .22, .12]), ([(.1, .1, -.2), (.3, .2, 2.0), (.1, .3, 4.0), (.4, .3, 5.8)], [.38, .30, .24, .12]), ([(.2, -.1, -.2), (.9, -.2, 1.3), (2.0, -.3, 2.4), (2.4, -.3, 3.7)], [.32, .26, .20, .11])]
    for i, (e, r) in enumerate(E): tubo(f"{v}tronco{i}", e, r, n=7, lados=6, tinta=K)
    raizes(v, K, .5, (-90, 30, 160), (.4, .8), .5)
    patamares(v, E, [(0, .97, (-2.1, -.3, 5.1), 1.75, .7, 74), (1, .98, (.4, .3, 6.5), 1.9, .8, 80), (2, .97, (2.6, -.3, 4.2), 1.6, .65, 70)])
fecha(PASTA, foco=(-9, 0, 5, 10), dist=70)
