"""Formacoes rochosas grandes: encaixam umas nas outras para fazer paredoes, gargantas e passagens."""
# IDEIA     a serra como coroa quebrada: colunas que subiram juntas e pararam em alturas diferentes
# SILHUETA  A paredao em degraus; B torre com topo em balanco; C arco natural; D cunha de transicao para o terreno
# CORES     60 lavanda | 30 violeta-escuro nas reentrancias | 10 musgo nos patamares
# ESCALA    x1 a x2 no jogo: modulos de 20 a 60 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Penhascos", 32)
P = tinta("pedra", LAV, musgo=.38, cor2=MUSGO, rachaduras=.55, escala=1.8); Q = tinta("pedra", "#9a94a6", musgo=.5, cor2="#76904e", rachaduras=.4, escala=1.8); E = tinta("pedra", "#6f6a82", musgo=.15, cor2=MUSGO, rachaduras=.6, escala=1.8)
T = (P, Q, E)

def bloco_(v, L):
    for i, (x, y, a, b, h, t, rz, inc) in enumerate(L): (coluna(f"{v}{i}", (x, y, 0), (a * 1.06, b * 1.06, h), 7 if a > 5 else 6, 4 if h > 12 else 3 if h > 6 else 2, 9 + rz % 13, (math.tan(math.radians(inc)) * .5, 0), T[t]) if h > 4.5 else pedra(f"{v}{i}", (a, b, h), pos=(x, y, 0), rot=(sorteio(-2, 2), inc, rz), cortes=12, quadrada=.5, bisel=.12, tinta=T[t]))

with variante("PenhascoA", -36, assenta=1.2) as v:
    bloco_(v, [(-8.2, .8, 6.6, 7.4, 17, 0, 6, 2), (-2.6, 1.6, 6.4, 7.0, 22.5, 1, -8, -2), (3.4, 1.0, 6.8, 7.6, 19.5, 0, 9, 3), (8.8, 1.4, 5.8, 6.8, 14.5, 1, -5, 4), (-5.6, -2.4, 4.8, 4.6, 10.5, 2, 20, -3), (.6, -2.5, 5.4, 4.4, 13.2, 2, -14, 2), (6.2, -2.7, 4.6, 4.2, 7.6, 1, 24, 4), (-9.6, -3.6, 3.6, 3.4, 4.6, 1, 40, 0), (-1.8, -5.0, 3.0, 2.6, 3.2, 0, 12, 0), (9.8, -3.4, 2.8, 2.4, 3.4, 2, 50, 0)])
with variante("PenhascoB", -12, assenta=1.2) as v:
    bloco_(v, [(0, 0, 7.4, 6.8, 13, 2, 10, 3), (-3.6, -1.6, 4.4, 4.2, 8.2, 0, 32, -4), (3.5, -1.2, 4.2, 4.6, 6.4, 1, -20, 5), (1.4, 3.2, 5.0, 4.0, 9.4, 0, 60, 2), (-1.2, -4.1, 2.8, 2.6, 2.9, 1, 14, 0)])
    pedra(v + "meio", (7.0, 6.2, 8.4), pos=(.7, .1, 10.2), rot=(-2, 5, -18), cortes=15, quadrada=.5, bisel=.16, tinta=P); pedra(v + "chapeu", (10.4, 8.0, 5.0), pos=(1.9, -.3, 17.2), rot=(3, -8, 12), cortes=16, quadrada=.45, bisel=.16, tinta=Q); pedra(v + "pico", (4.6, 3.8, 5.0), pos=(-.4, .5, 20.8), rot=(0, -9, 40), cortes=13, quadrada=.35, bisel=.14, tinta=P)
with variante("ArcoNatural", 14, assenta=1.2) as v:
    bloco_(v, [(-9.4, 0, 6.8, 6.6, 10.5, 0, 8, 7), (9.6, .2, 7.2, 6.8, 9.2, 1, -10, -6), (-11.4, -2.4, 4.2, 4.0, 5.2, 2, 30, 0), (11.6, -2.6, 4.4, 3.8, 4.4, 0, 16, 0), (7.0, -3.5, 2.4, 2.2, 2.2, 2, 44, 0)])
    for i, (x, z, a, b, h, ry, t) in enumerate(((-8.3, 8.4, 7.4, 6.4, 7.0, -34, 2), (-5.4, 11.8, 8.2, 6.2, 5.8, -30, 0), (-1.2, 13.9, 8.6, 5.8, 5.2, -12, 1), (3.0, 13.6, 8.2, 5.6, 5.2, 12, 0), (6.6, 11.2, 8.0, 6.2, 5.8, 32, 2), (8.9, 7.2, 7.0, 6.6, 7.4, 30, 1))): pedra(f"{v}v{i}", (a, b, h), pos=(x, sorteio(-.4, .4), z), rot=(sorteio(-3, 3), ry, sorteio(-6, 6)), cortes=15, quadrada=.6, bisel=.16, tinta=T[t])
    pedra(v + "topo", (3.0, 2.6, 2.4), pos=(-3.0, .4, 17.4), rot=(0, -10, 25), cortes=11, bisel=.12, tinta=P)
with variante("PenhascoD", 38, assenta=1.2) as v:
    bloco_(v, [(-5.6, 1.0, 6.6, 7.2, 13.5, 1, 7, -5), (-.8, .6, 6.0, 6.4, 9.6, 0, -9, -7), (3.8, .3, 5.2, 5.6, 6.2, 2, 14, -8), (7.4, 0, 4.2, 4.4, 3.6, 1, -18, -6), (-3.4, -3.0, 4.2, 3.6, 6.2, 2, 26, 0), (1.4, -3.3, 3.4, 3.0, 3.4, 1, 40, 0), (10.0, -.8, 2.4, 2.2, 1.9, 0, 30, 0)])
fecha(PASTA, foco=(-12, 0, 14, 18), dist=160)
