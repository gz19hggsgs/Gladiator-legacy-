"""Pedras de cachoeira: fazem o labio, a queda e a piscina em volta da agua do terreno."""
# IDEIA     a agua roeu a pedra como quem come pao: sobrou a casca de cima, e ela brilha de molhada
# SILHUETA  A labio em balanco; B escadaria; C parede lateral com samambaia; D anel de respingo; E pedra partida no meio da queda
# CORES     60 pedra molhada #5f6379 | 30 lavanda seca #8b869b | 10 musgo vivo
# ESCALA    x1 a x2.5 no jogo; a agua passa pelo vao do meio (eixo Y, caindo para -Y)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("PedrasDeCachoeira", 45)
W = tinta("pedra", "#5f6379", musgo=.30, cor2="#5f8f55", rachaduras=.4, rug=.34); S = tinta("pedra", LAV, musgo=.6, cor2=MUSGO, rachaduras=.4); E = tinta("pedra", "#4f5268", rachaduras=.5, rug=.30)
def ped(n, t, p, r=(0, 0, 0), c=14, q=.5, tt=S, b=.12): return pedra(n, t, pos=p, rot=r, cortes=c, quadrada=q, bisel=b, tinta=tt)
VIVO = [("#47705a", "#7fa46f"), ("#5a875c", "#9dbd7f"), ("#3c6350", "#6b936c")]
def pingos(v, x0, x1, z, n, c, sem=0): escorre(v, sem, x0, x1, z, n, c, VIVO)
def lajota(n, t, p, tt, lados=9, topo=2): return coluna(n, p, t, lados, 1, topo, tinta=tt, bisel=.14)

with variante("LabioDeQueda", -27, assenta=1.0) as v:
    for i, (x, a, h, t) in enumerate(((-6.2, 5.4, 12.6, S), (6.4, 5.6, 11.4, S))): coluna(f"{v}c{i}", (x, .8, 0), (a, 6.4, h), 7, 4, 10, tinta=t)
    coluna(v + "f1", (-2.3, 2.2, 0), (5.0, 4.6, 8.8), 7, 3, 4, tinta=E); coluna(v + "f2", (2.4, 2.4, 0), (5.2, 4.6, 8.6), 7, 3, 4, tinta=W); lajota(v + "lab", (10.2, 8.4, 1.5), (0, -.2, 8.3), W, 10); lajota(v + "lab2", (7.4, 7.6, 1.0), (.3, -1.0, 7.5), E, 9)
    ped(v + "o1", (3.0, 2.8, 2.2), (-4.6, -1.0, 9.0), (0, 6, 30)); ped(v + "o2", (2.6, 2.4, 1.8), (4.7, -1.2, 8.8), (0, -8, 12)); ped(v + "b1", (3.0, 2.6, 2.4), (-7.4, -3.2, 0), (0, 5, 20), tt=W); ped(v + "b2", (2.6, 2.3, 1.7), (7.6, -3.0, 0), (0, -5, 50), tt=W); pingos(v, -5.9, -3.6, 9.3, 6, 2.6, 1); pingos(v, 3.8, 5.8, 9.0, 5, 2.2, 2)
with variante("EscadariaDagua", -7, assenta=.8) as v:
    for i, (y, z, a, t) in enumerate(((3.6, 5.6, 8.4, W), (1.3, 3.9, 9.0, E), (-1.1, 2.2, 9.6, W), (-3.5, .5, 10.2, E))): lajota(f"{v}d{i}", (a * 1.08, 5.4, 1.25), (.5 * (-1) ** i, y, z + .5), t, 10, 1.5); lajota(f"{v}e{i}", (a * .96, 4.6, z + .7), (-.3 * (-1) ** i, y + .5, 0), E if t is W else W, 9, 0)
    for i, (x, y, a, b, h) in enumerate(((-5.0, 3.0, 3.6, 4.0, 9.0), (5.0, 2.6, 3.4, 3.8, 8.2), (-5.5, -.9, 3.2, 3.4, 5.4), (5.5, -1.1, 3.2, 3.4, 4.8))): coluna(f"{v}l{i}", (x, y, 0), (a, b, h), 6, 3, 14, tinta=S)
    ped(v + "s1", (2.4, 2.0, 1.7), (-5.6, -4.0, 0), (0, 4, 25)); ped(v + "s2", (2.0, 1.8, 1.3), (5.8, -4.2, 0), (0, -4, 60), tt=W); ped(v + "s3", (1.6, 1.3, 1.0), (2.2, -1.9, 3.75), (0, 0, 20), 10, .3, S, .06); pingos(v, -6.4, -4.4, 5.3, 5, 2.2, 1); pingos(v, 4.5, 6.3, 4.7, 4, 1.8, 2)
with variante("ParedeMolhada", 10.5, assenta=.9) as v:
    for i, (x, y, a, b, h, t) in enumerate(((-2.9, .6, 5.0, 4.6, 12.4, W), (1.6, .9, 5.4, 4.8, 14.6, S), (5.2, .3, 4.2, 4.0, 9.4, W), (-.6, -1.9, 3.6, 2.8, 6.4, E), (3.2, -2.1, 3.2, 2.6, 4.2, W))): coluna(f"{v}{i}", (x, y, 0), (a, b, h), 7, 4 if h > 9 else 3, 13, tinta=t)
    pingos(v, -4.6, -1.4, 12.0, 7, 3.4, 1); pingos(v, -1.9, .6, 6.2, 6, 2.4, 2); pingos(v, 3.9, 6.5, 9.1, 6, 2.8, 3); manto(v + "mg", (1.5, .7, 14.5), (4.0, 3.4, .7), (4, -5, 10), franja=12, queda=.9)
with variante("AnelDeRespingo", 26, assenta=.7) as v:
    for i in range(10):
        a = 158 + 224 * i / 9 + sorteio(-6, 6); q = 6.0 + sorteio(-.6, .6); e = sorteio(2.0, 3.4) * (1.15 if i in (0, 9) else 1); ped(f"{v}{i}", (e, e * .84, e * sorteio(.50, .78)), graus(a, q), (sorteio(-7, 7), sorteio(-8, 8), i * 61), 12, .3, (W, S, E)[i % 3], .07)
    for i, (x, y, e) in enumerate(((-1.6, -1.2, 1.9), (1.7, .4, 1.5), (.4, -2.9, 1.3), (-3.1, -.2, 1.1))): ped(f"{v}m{i}", (e, e * .85, e * .6), (x, y, 0), (0, sorteio(-6, 6), i * 47), 10, .25, E, .05)
with variante("PedraDaQueda", 38, assenta=.7) as v:
    coluna(v + "a", (-1.5, .4, 0), (3.4, 4.2, 8.6), 7, 4, 18, (-.03, 0), W); coluna(v + "b", (1.6, .1, 0), (3.2, 3.8, 6.8), 7, 3, 16, (.06, 0), E); ped(v + "c", (2.6, 2.2, 1.8), (-.4, -2.4, 0), (0, 6, 30), tt=W); ped(v + "d", (1.8, 1.6, 1.2), (2.8, -2.1, 0), (0, -5, 10), 11, tt=S); ped(v + "e", (1.9, 1.6, 1.0), (.2, .1, 5.5), (10, 14, 20), 10, .3, S, .06); manto(v + "mg", (-1.9, .5, 8.5), (2.5, 2.9, .6), (0, -14, 10), franja=10, queda=.9); pingos(v, -2.8, -.6, 7.9, 4, 2.2, 1)
fecha(PASTA, textura=1024, foco=(-27, -1, 9, 8), dist=90, chao="#4f8288")
