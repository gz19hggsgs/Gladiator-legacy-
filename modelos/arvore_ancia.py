"""Arvore ancia das terras altas: marco do mapa, usada em poucas copias."""
# IDEIA     a semente caiu na fenda de um rochedo; cresceu, partiu a pedra em duas e hoje segura as metades com as raizes
# SILHUETA  tronco em S inclinado, copa em patamares como nuvens, um arco de raiz por onde o jogador passa
# EXAGERO   as raizes: mais grossas que os galhos, ocupam metade da largura da copa
# GRANDE    rochedo partido, tronco, patamares de copa
# MEDIO     oito raizes, galhos, galho morto, arco
# PEQUENO   folhas soltas, cipos, orelhas-de-pau, samambaias no pe
# CORES     60 salvia #6c8c6a | 30 casca #6d5c52, pedra lavanda #8b869b | 10 cobre #b97a4c
# MEDIDAS   22 unidades (no jogo x3.4 = 75 studs); um grupo so; pivo no chao
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forja import *
from natureza import *
novo("ArvoreAncia", "fantasia", 11)
CASCA = tinta("madeira", "#6d5c52", veio=1.5, escala=.7)
PEDRA = tinta("pedra", "#8b869b", musgo=.55, cor2="#6b8446", rachaduras=.35)

# rochedo partido: duas metades afastadas, inclinadas para fora
r1 = pedra("metade_e", (5.6, 7.0, 4.0), pos=(-3.1, .3, -.4), rot=(4, -13, 8), cortes=20, tinta=PEDRA)
r2 = pedra("metade_d", (5.0, 6.2, 3.2), pos=(3.2, .6, -.4), rot=(-5, 15, -12), cortes=18, tinta=PEDRA)
pedra("lasca", (2.4, 2.0, 1.5), pos=(-5.6, -3.4, -.2), rot=(0, 8, 30), cortes=13, tinta=PEDRA)
pedra("lasca2", (1.6, 1.4, 1.0), pos=(5.2, -2.6, -.15), rot=(0, 0, 60), cortes=11, tinta=PEDRA)

eixo = [(0, 0, .2), (.15, -.1, 3.2), (.85, -.05, 6.2), (.55, .1, 9.0), (-.25, .1, 11.4), (-.1, .2, 13.6)]
tronco = organico("tronco", [cadeia(eixo, [1.75, 1.55, 1.25, 1.12, 1.15, .7]), bola((-.55, -.55, 4.3), (.95, .8, 1.3)), bola((1.35, .4, 7.3), (.7, .7, .9)), bola((-.2, .2, 11.2), (1.35, 1.2, .9))],
                  mistura=.55, triangulos=900, tinta=CASCA)
escavar(tronco, "circulo", (.42, 6.0), (1.0, 1.7), fundo=.6, casca=.2, corte="#8d7866")

# raizes: saem do tronco acima da pedra, abracam as metades e entram no chao
def sobre(rocha, x, y):
    p, _ = superficie(rocha, (x, y, 9), (x, y, -1)); return p
R = [("a", [(-.7, -.5, 4.6), sobre(r1, -2.2, -1.2) + Vector((0, 0, .32)), sobre(r1, -3.7, -2.0) + Vector((0, 0, .22)), (-5.3, -4.0, .5), (-6.4, -4.9, -.3)], [.95, .74, .60, .44, .16]),
     ("b", [(-.9, .3, 4.9), sobre(r1, -2.6, .6) + Vector((0, 0, .34)), sobre(r1, -4.6, 1.0) + Vector((0, 0, .24)), (-6.9, 1.5, .8), (-8.0, 1.8, -.3)], [1.0, .78, .62, .46, .15]),
     ("c", [(-.3, .9, 4.2), sobre(r1, -1.9, 2.7) + Vector((0, 0, .25)), (-3.4, 5.1, 1.0), (-4.2, 6.2, -.3)], [.85, .62, .44, .14]),
     ("d", [(1.0, .4, 4.3), sobre(r2, 2.5, 1.0) + Vector((0, 0, .30)), sobre(r2, 4.1, 1.5) + Vector((0, 0, .22)), (5.9, 2.4, .6), (7.0, 3.0, -.3)], [.95, .72, .56, .40, .14]),
     ("e", [(.7, .9, 3.7), (1.5, 3.2, 2.9), (2.0, 5.0, 1.2), (2.3, 6.3, -.3)], [.8, .62, .44, .14]),
     ("f", [(.0, -1.0, 3.2), (-.5, -2.6, 2.1), (-1.1, -4.1, .8), (-1.5, -5.5, -.3)], [.95, .74, .52, .15]),
     ("arco", [(.8, -.7, 5.1), (2.6, -2.2, 5.5), (4.9, -3.6, 4.7), (6.6, -4.4, 2.6), (7.4, -4.8, -.3)], [.95, .68, .56, .50, .34])]
for n_, p_, r_ in R: tubo(f"raiz_{n_}", p_, r_, n=9, lados=6, achatar=.92, ponta="fina", tinta=CASCA)
tubo("raiz_arco2", [(5.3, -3.7, 4.3), (4.9, -4.9, 2.6), (4.7, -5.6, -.3)], [.36, .30, .12], n=7, lados=6, ponta="fina", tinta=CASCA)

# galhos e patamares de copa: nuvens de lobulos recortados, com folhas grandes em telha; um galho inteiro em cobre
G = [("A", [(-.3, .1, 10.4), (-3.0, .2, 11.6), (-5.8, .5, 12.4)], .80, (-6.6, .5, 13.3), (4.6, 3.7, 1.7), SALVIA, 38),
     ("B", [(.3, 0, 9.4), (3.2, -.4, 10.2), (6.2, -.8, 10.9)], .78, (7.1, -.8, 11.7), (4.3, 3.5, 1.55), SALVIA, 36),
     ("C", [(0, .5, 11.6), (1.5, 2.9, 13.2), (2.6, 4.6, 14.1)], .62, (3.0, 4.7, 15.0), (3.9, 3.2, 1.6), SALVIA, 28),
     ("D", [(.1, -.4, 12.0), (1.5, -2.5, 13.6), (2.6, -3.8, 14.5)], .56, (3.0, -3.7, 15.3), (3.7, 3.0, 1.5), SALVIA, 30),
     ("E", [(-.1, .2, 12.8), (-.7, .2, 15.4), (-1.3, .3, 17.2)], .70, (-1.4, .3, 18.6), (5.0, 4.2, 2.1), SALVIA, 46),
     ("F", [(-3.2, .2, 11.6), (-4.8, -2.4, 10.9), (-5.9, -4.0, 10.5)], .42, (-6.3, -4.4, 11.0), (2.9, 2.5, 1.2), COBRE, 22),
     ("H", [(-.9, .8, 11.0), (-3.0, 3.2, 13.6), (-4.0, 4.5, 15.0)], .54, (-4.3, 4.7, 15.8), (3.4, 2.9, 1.4), SALVIA, 24)]
for k, (n_, p_, r_, c_, t_, cs, q_) in enumerate(G):
    tubo(f"galho_{n_}", p_, [r_, r_ * .72, r_ * .42], n=6, lados=6, tinta=CASCA)
    nuvem(f"copa_{n_}", c_, t_, tons=cs, giro=23 * k, comp=1.55, larg=1.0, dist=.74)

# galho morto e cipos
tubo("morto", [(-.1, -.7, 8.6), (-1.6, -2.3, 9.6), (-3.1, -3.3, 9.3), (-3.8, -4.3, 10.3)], [.48, .32, .20, .05], n=10, lados=6, ponta="fina", tinta=CASCA)
tubo("morto2", [(-2.6, -3.0, 9.45), (-3.6, -2.9, 8.7), (-4.4, -3.1, 8.9)], [.17, .11, .03], n=5, lados=5, ponta="fina", tinta=CASCA)
for i, (x, y, z, c) in enumerate([(5.2, -1.6, 10.9, 3.6), (8.6, -.4, 11.0, 2.7), (-6.2, 1.8, 12.5, 3.6), (-8.4, .2, 12.6, 2.6)]):
    ramo(f"cipo{i}", [(x, y, z), (x + .1, y - .1, z - c * .5), (x - .05, y + .05, z - c)], .045, folhas=5, comp=.42, larg=.55, tinta=CASCA, tinta_folha=tinta("folha", "#86a062"))
for i, (a, z, e) in enumerate([(-150, 3.9, .95), (-128, 4.7, .7), (-165, 5.5, .6)]):
    p, n = superficie(tronco, (6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a)), z), (.3, 0, z))
    mover(torno(f"orelha{i}", [(0, -.03), (.55, 0), (.70, .10), (.52, .24), (0, .32)], 10, tinta=tinta("pele", "#c58a5a", manchas=[mancha((0, 0, 0), (1, 1, .08), "#ead2ae")])), esc=e, pos=p)
finalizar(PASTA, textura=1024, foco=(0, -2, 4, 11), dist_jogo=40, solto_ok=("lasca2",), fbx=False)
