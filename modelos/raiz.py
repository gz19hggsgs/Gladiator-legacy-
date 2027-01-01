"""Raizes expostas: barrancos, trilhas e portais de floresta."""
# IDEIA     as arvores ancias andam de noite, e estas sao as pegadas: dedos, joelhos e arcos que ficaram para fora
# SILHUETA  A arco alto de passagem; B mao que agarra a pedra; C cobras rasteiras; D cortina de barranco; E trio de joelhos
# CORES     60 casca #6d5c52 | 30 musgo | 10 pedra lavanda e broto claro
# ESCALA    x1 a x2.5 no jogo; o arco passa um jogador por baixo ja em x1
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("RaizesExpostas", 46)
K = tinta("madeira", CASCA, veio=1.5, escala=.9); J = tinta("madeira", "#7b685c", veio=1.3, escala=.9); P = tinta("pedra", LAV, musgo=.4, cor2=MUSGO, rachaduras=.45)
def rz(n, pts, r0, r1=.06, g=1.0, lados=6, t=K, seg=None):
    m = len(pts) - 1; tubo(n, pts, [r0 + (r1 - r0) * (i / m) ** g for i in range(m + 1)], n=seg or m * 3, lados=lados, ponta="fina", tinta=t)
def brota(v, L, tons=SALVIA):
    M = Maco(v + "br", tons); R = rnd(v, "br")
    for p, n, c in L: [M.folha(j, p, graus(j * 360 / n + R.uniform(-20, 20), .8, R.uniform(.5, 1.1)), (0, 0, 1), c * R.uniform(.8, 1.2), c * .42, cair=.22, vinco=.4) for j in range(n)]
    M.fim(.5)

with variante("RaizArco", -22) as v:
    rz(v + "a", [(-5.6, .2, -.6), (-5.2, 0, 2.2), (-3.4, -.2, 5.2), (-.2, 0, 6.9), (3.0, .2, 6.1), (5.0, .1, 3.2), (5.9, 0, -.6)], 1.15, .55, .8, 8, seg=20); rz(v + "b", [(-4.6, 1.2, -.5), (-3.9, .9, 2.6), (-1.6, .7, 5.3), (1.6, -.5, 6.5), (4.2, -.9, 4.5), (5.3, -1.3, 1.6), (6.5, -1.6, -.5)], .66, .30, 1, 7, J, 20)
    for i, (x, y, z, a, c) in enumerate(((-5.3, -.1, 1.5, 215, 2.6), (-5.4, 0, 1.1, 130, 2.4), (-5.0, -.2, 1.7, -70, 2.3), (5.3, .1, 2.1, -35, 2.5), (5.4, .2, 1.6, 50, 2.2))): o = Vector((x, y, z)); rz(f"{v}p{i}", [o, o + graus(a, c * .4, -.25 * z), o + graus(a + 8, c * .75, -.75 * z), o + graus(a + 14, c, -z - .4)], .50, .08)
    manto(v + "m0", (-1.0, .1, 7.55), (4.4, 1.9, .7), (0, -9, 3), franja=14, queda=1.0); manto(v + "m1", (-4.5, -.1, 4.3), (1.9, 1.6, .6), (0, -58, 0), franja=8); R = rnd(v); M = Maco(v + "barba", BREJO)
    for i in range(12): p = Vector((-3.0 + .55 * i, R.uniform(-.3, .3), 5.9 - .055 * (i - 5) ** 2)); h = R.uniform(.9, 2.1); M.lamina(i, [p, p + Vector((.08, 0, -h * .5)), p + Vector((R.uniform(-.1, .2), 0, -h))], .30, (0, -1, 0), vinco=.2, perfil=(.7, 1, 0))
    M.fim(.5); brota(v, [((1.4, .1, 7.3), 6, 1.1), ((2.6, .2, 6.9), 5, .8)])
with variante("RaizGarra", -8, assenta=.5) as v:
    pedra(v + "p", (6.0, 5.4, 4.3), pos=(0, 0, 0), rot=(3, -5, 10), cortes=15, quadrada=.3, bisel=.1, tinta=P); pedra(v + "p2", (2.2, 1.9, 1.3), pos=(-3.4, -1.3, 0), rot=(0, 6, 30), cortes=11, tinta=P); rz(v + "t", [(.4, .6, 6.9), (.5, .5, 5.6), (.2, .2, 4.3), (0, 0, 3.4)], .88, .95, 1, 8); torno(v + "corte", [(0, -.1), (.80, -.1), (.74, .12), (0, .2)], 8, pos=(.4, .6, 6.92), rot=(-6, -4, 0), bisel=0, tinta=tinta("madeira", "#b89a78", veio=.8))
    for i, (a, q, r) in enumerate(((-95, 3.4, .50), (-50, 3.7, .56), (-8, 3.9, .50), (40, 3.5, .44), (95, 3.3, .48), (150, 3.7, .52), (205, 3.8, .56))): rz(f"{v}d{i}", [graus(a, .25, 4.5), graus(a + 4, 1.45, 4.25), graus(a + 9, 2.60, 3.1), graus(a + 6, 3.0, 1.4), graus(a + 12, q, -.35)], r, .12, 1.1, 6, (K, J)[i % 2], 11)
    manto(v + "m", (-1.7, .6, 4.2), (2.0, 1.8, .5), (4, 4, 0), franja=8); brota(v, [((.9, .2, 7.0), 6, 1.2), ((-.1, 1.0, 6.7), 5, .8)])
with variante("RaizRasteira", 5) as v:
    for i, (pts, r, t) in enumerate((([(-5.0, .6, -.3), (-3.6, .3, .5), (-1.8, -.5, .12), (.2, .1, .75), (2.2, .7, .05), (3.8, .1, .45), (5.2, -.6, -.3)], .48, K), ([(-4.2, -1.3, -.3), (-2.4, -1.0, .38), (-.6, -.1, .28), (1.0, -.9, .55), (2.9, -1.6, .2), (4.3, -1.8, -.3)], .36, J), ([(-3.2, 1.9, -.3), (-1.5, 1.2, .42), (.5, 1.3, .1), (2.2, 2.0, .36), (3.6, 2.2, -.3)], .30, K), ([(.2, .1, .6), (.9, 1.0, .5), (1.2, 2.2, .22), (1.0, 3.1, -.3)], .24, J))): rz(f"{v}{i}", pts, r, .10, 1.2, 6, t, len(pts) * 3 - 1)
    manto(v + "m", (.1, .05, .95), (1.7, .95, .36), (0, 0, 20), franja=8); brota(v, [((-3.4, .25, .62), 5, .7), ((3.6, .15, .5), 5, .6)])
with variante("RaizBarranco", 18, assenta=.4) as v:
    R = rnd(v); A, B = [], []
    for i in range(7):
        x = -4.3 + 8.6 * i / 6; e = .72 if i in (0, 6) else 1; q = [R.uniform(-.25, .25) for _ in range(8)]
        A.append([(x + q[0], -1.05 + q[0], -.2), (x, -.45 + q[1], 1.3 * e), (x + q[2], -.20 + q[2], 2.9 * e), (x, -.55 + q[3], 4.2 * e), (x, .9, 4.55 * e + q[4]), (x, 3.0 + q[5], 4.3 * e), (x, 3.3, -.2)])
        B.append([(x * 1.04, -.85 + q[3], 4.10 * e), (x * 1.04, -1.05 + q[3], 4.45 * e), (x * 1.03, -.35 + q[6], 4.95 * e), (x * 1.02, 1.3, 5.05 * e + q[7] * .6), (x * 1.03, 3.2 + q[5], 4.75 * e), (x * 1.03, 3.1 + q[5], 4.15 * e)])
    loft(v + "b1", A, bisel=.10, tinta=tinta("terra", "#6b584c")); loft(v + "b2", B, bisel=.08, tinta=tinta("grama", "#657f48", cor2="#96ad62"))
    for i, x in enumerate((-3.3, -2.2, -1.2, -.1, 1.0, 2.0, 3.2)): r = (.26, .40, .22, .46, .28, .36, .24)[i]; s = R.uniform(-.6, .6); rz(f"{v}r{i}", [(x - s * .3, .6, 4.5), (x, -.55, 4.55), (x + s * .5, -1.0, 3.3), (x + s, -.55, 1.9), (x + s * 1.7, -1.2, .6), (x + s * 2.3, -2.1, -.3)], r, .05, 1.2, 6, (K, J)[i % 2], 13)
    for i, (x, e) in enumerate(((-3.6, 1.1), (3.5, 1.3), (.9, .8))): pedra(f"{v}s{i}", (e * 1.5, e * 1.2, e), pos=(x, -1.3, -.15), rot=(0, 0, i * 50), cortes=11, tinta=P)
    M = Maco(v + "ca", RELVA)
    for i in range(16): x = -4.1 + 8.2 * (i + R.uniform(.2, .8)) / 16; y = -.75 + R.uniform(-.1, .5); k = .78 if abs(x) > 3.4 else 1; M.lamina(i, [(x, y, 4.75 * k), (x + R.uniform(-.1, .1), y - .15, 5.5 * k), (x + R.uniform(-.4, .4), y - .6, 5.9 * k)], .30, (0, -1, .4), perfil=(.9, 1, 0))
    M.fim(.5)
with variante("RaizJoelho", 30) as v:
    for i, (x, y, h, r, g) in enumerate(((0, 0, 3.0, .50, 20), (-2.1, -.6, 1.9, .38, -40), (1.8, -1.1, 1.4, .32, 70))): d = graus(g, 1); o = Vector((x, y, 0)); rz(f"{v}{i}", [o - d * h * .62 + Vector((0, 0, -.35)), o - d * h * .46 + Vector((0, 0, h * .55)), o - d * h * .1 + Vector((0, 0, h)), o + d * h * .32 + Vector((0, 0, h * .72)), o + d * h * .60 + Vector((0, 0, -.35))], r, r * .55, 1, 7, (K, J, K)[i], 12)
    manto(v + "m", (-.3, -.1, 3.35), (1.4, 1.0, .42), (0, -6, 20), franja=7); brota(v, [((-2.3, -.4, 2.1), 5, .75)])
fecha(PASTA, textura=1024, foco=(-22, 0, 4, 9), dist=60)
