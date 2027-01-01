"""Rochas soltas das terras altas."""
# IDEIA     pedras que parecem ter parado no meio de um gesto: a que dorme, a que aponta, a que equilibra, a que se partiu
# SILHUETA  A lajes tombadas; B menir inclinado com capuz de musgo; C equilibrio impossivel; D bloco rachado ao meio; E ninho de pedras; F cascalho
# CORES     60 lavanda #8b869b | 30 musgo #6b8446 | 10 ferrugem e quartzo claro
# ESCALA    x1 a x3 no jogo
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Rochas", 31)
P = tinta("pedra", LAV, musgo=.5, cor2=MUSGO, rachaduras=.45); Q = tinta("pedra", "#9a94a6", musgo=.35, cor2="#76904e", rachaduras=.3); E = tinta("pedra", "#76718a", musgo=.2, cor2=MUSGO, rachaduras=.5); F = tinta("pedra", "#a08a84", rachaduras=.25)

with variante("RochaA", -17, assenta=.95) as v:
    pedra(v + "a", (7.6, 5.4, 2.6), pos=(0, 0, 0), rot=(4, -7, 8), cortes=14, quadrada=.45, tinta=P); pedra(v + "b", (6.2, 4.6, 2.2), pos=(.7, .2, 1.9), rot=(-4, -17, -10), cortes=14, quadrada=.5, tinta=Q)
    pedra(v + "c", (4.2, 3.4, 1.8), pos=(1.9, -.1, 3.5), rot=(5, -24, 16), cortes=13, quadrada=.45, tinta=P); pedra(v + "d", (2.4, 2.0, 1.5), pos=(-4.1, -1.7, 0), rot=(0, 12, 35), cortes=11, tinta=E)
with variante("RochaB", -8, assenta=.6) as v:
    pedra(v + "a", (3.5, 2.7, 9.2), pos=(0, 0, 0), rot=(4, 11, 12), cortes=17, quadrada=.4, tinta=P); pedra(v + "b", (2.6, 2.2, 3.4), pos=(-1.9, -.6, 0), rot=(0, -13, 30), cortes=13, quadrada=.3, tinta=Q)
    pedra(v + "c", (2.2, 1.9, 1.5), pos=(1.9, -1.3, 0), rot=(0, 8, 60), cortes=11, tinta=E)
with variante("RochaC", 0, assenta=.75) as v:
    pedra(v + "a", (4.6, 4.0, 2.7), pos=(0, 0, 0), rot=(2, 4, 10), cortes=14, quadrada=.3, tinta=E); pedra(v + "b", (2.2, 1.9, 1.5), pos=(.25, 0, 2.45), rot=(0, 7, 50), cortes=11, quadrada=.3, tinta=F)
    pedra(v + "c", (5.6, 4.1, 2.5), pos=(-.35, .1, 3.7), rot=(3, -9, -14), cortes=15, quadrada=.25, tinta=P); pedra(v + "d", (1.5, 1.3, .9), pos=(-.9, 0, 6.0), rot=(0, 8, 20), cortes=10, tinta=Q)
with variante("RochaD", 9, assenta=1.05) as v:
    pedra(v + "a", (3.6, 5.0, 5.8), pos=(-1.75, 0, 0), rot=(2, -9, 5), cortes=16, quadrada=.55, tinta=P); pedra(v + "b", (3.2, 4.6, 4.8), pos=(2.0, .2, 0), rot=(-2, 15, -6), cortes=15, quadrada=.55, tinta=Q)
    pedra(v + "c", (1.2, 1.5, 1.6), pos=(.15, -1.4, .0), rot=(0, 14, 24), cortes=10, tinta=F); pedra(v + "e", (1.5, 1.2, .9), pos=(-3.4, -2.3, .1), rot=(0, 0, 33), cortes=10, tinta=E)
with variante("RochaE", 17.5, assenta=.35) as v:
    for i, (x, y, a, b, h, t) in enumerate(((0, .3, 3.4, 2.8, 2.5, P), (-2.3, -.3, 2.3, 2.0, 1.5, Q), (1.9, -.9, 2.1, 1.9, 1.3, E), (.1, -1.9, 1.3, 1.2, .8, F), (-1.4, 1.6, 1.8, 1.5, 1.2, E), (3.0, .9, 1.2, 1.0, .8, Q))): pedra(f"{v}{i}", (a, b, h), pos=(x, y, 0), rot=(sorteio(-6, 6), sorteio(-8, 8), i * 53), cortes=12 if a > 2 else 9, bisel=.05 if a > 1.5 else 0, tinta=t)
with variante("RochaF", 24.5, assenta=.16) as v:
    R = rnd(v)
    for i in range(12): a = R.uniform(.5, 1.35); q = math.sqrt((i + .5) / 12) * 2.5; pedra(f"{v}{i}", (a, a * .85, a * .58), pos=graus(i * 137.5, q), rot=(R.uniform(-8, 8), R.uniform(-8, 8), R.uniform(0, 180)), cortes=8, bisel=0, tinta=(P, Q, E, F)[i % 4])
fecha(PASTA, foco=(0, 0, 3.2, 7), dist=60)
