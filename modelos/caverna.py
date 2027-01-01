"""Formacoes de caverna: teto, chao e veios de cristal."""
# IDEIA     a caverna mastiga devagar: dentes que crescem dos dois lados ate fechar a boca, com luz presa na gengiva
# SILHUETA  estalactites em feixe, solitaria e em cortina; estalagmites em familia e em pagode; coluna fechada; cristais em leque e em ninho; raiz pendurada
# CORES     60 violeta-escuro #6f6a82 | 30 calcita clara #b3a9b0 | 10 cristal ciano #7fe6e0 e lilas
# ESCALA    x1 a x3 no jogo; pecas de teto tem o pivo no alto
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Cavernas", 44)
P = tinta("pedra", "#736d86", rachaduras=.35, cor2="#9a8f9c"); Q = tinta("pedra", "#8d8495", rachaduras=.25); R_ = tinta("pedra", "#5d5870", rachaduras=.5); CI = tinta("cristal", "#57bdbb", cor2="#2c6b7c", aceso=.35, fraturas=.5); CL = tinta("cristal", "#9a86d6", cor2="#54468a", aceso=.35, fraturas=.5)

def dente(n, p, c, r, baixo=True, lados=7, aneis=5, t=P, torto=.12):
    """Dente de calcita: aneis tortos que afinam, com gomos onde a agua parou."""
    R = rnd(n); s = -1 if baixo else 1; A = []; W = [(j + R.uniform(-.2, .2)) * 360 / lados for j in range(lados)]; q0 = [R.uniform(.84, 1.12) for _ in W]; x = y = 0
    for k in range(aneis + 1):
        u = k / aneis; rr = r * ((1 - u) ** .80 * .90 + .10) * (1.0 if k == 0 else R.uniform(.86, 1.16)); x += R.uniform(-torto, torto) * r; y += R.uniform(-torto, torto) * r; A.append([(p[0] + x + math.cos(math.radians(w)) * rr * m, p[1] + y + math.sin(math.radians(w)) * rr * m, p[2] + s * c * u ** .92) for w, m in zip(W, q0)])
    return loft(n, A if not baixo else [a for a in A], bisel=.035 * min(1, r), tinta=t)
def laje(n, t, p, tt=P, rot=(0, 0, 0)): return pedra(n, t, pos=p, rot=rot, cortes=14, quadrada=.3, bisel=.08, base=False, tinta=tt)

with variante("EstalactiteA", -32, teto=8) as v:
    laje(v + "l", (6.2, 4.6, 1.5), (0, 0, 7.6), P)
    for i, (x, y, c, r, t) in enumerate(((0, 0, 6.0, .95, Q), (-1.6, -.5, 4.2, .68, P), (1.5, .5, 4.9, .72, P), (.7, -1.3, 3.1, .50, Q), (-.8, 1.2, 3.4, .55, R_), (2.3, -.6, 2.2, .40, Q), (-2.3, .6, 2.0, .38, P))): dente(f"{v}{i}", (x, y, 7.4), c, r, t=t, aneis=5 if c > 4 else 4)
with variante("EstalactiteB", -24, teto=10) as v:
    laje(v + "l", (4.8, 4.4, 1.6), (0, 0, 9.5), R_, (4, 3, 30)); dente(v + "a", (0, 0, 9.4), 9.0, 1.75, lados=9, aneis=7, t=P, torto=.09)
    for i, (x, y, z, c, r) in enumerate(((.95, -.8, 8.2, 3.2, .5), (-1.1, -.3, 8.6, 4.2, .62), (.3, 1.1, 8.6, 2.6, .46))): dente(f"{v}{i}", (x, y, z), c, r, t=Q, aneis=4)
with variante("CortinaDePedra", -15, teto=7) as v:
    laje(v + "l", (8.4, 3.0, 1.3), (0, 0, 6.6), P); R = rnd(v)
    for i in range(11): x = -3.6 + .72 * i; c = 3.0 + 1.7 * math.sin(i * .9 + .6) + R.uniform(-.3, .3); dente(f"{v}{i}", (x, .35 * math.sin(i * 1.3), 6.4), c, .58, lados=6, aneis=4, t=(Q, P, Q, R_)[i % 4], torto=.06)
with variante("EstalagmiteA", -5.5, assenta=.5) as v:
    for i, (x, y, c, r, t) in enumerate(((0, 0, 5.6, 1.25, P), (1.7, -.4, 3.7, .90, Q), (-1.6, -.5, 2.9, .85, P), (.3, -1.6, 1.9, .62, Q), (-.7, 1.4, 2.3, .66, R_), (2.6, .7, 1.5, .50, P))): dente(f"{v}{i}", (x, y, 0), c, r, False, 8 if r > 1 else 7, 5 if c > 3 else 4, t)
with variante("EstalagmiteB", 2.5, assenta=.4) as v:
    R = rnd(v); z = 0
    for i, (r, h) in enumerate(((2.1, .9), (1.65, .95), (1.28, 1.0), (.95, 1.05), (.62, 1.1))): mover(torno(f"{v}{i}", [(r * .80, 0), (r, h * .34), (r * .94, h * .62), (r * .62, h * 1.05), (0, h * 1.05)], 9, bisel=.05, gomos=6, fundo_gomo=.08, tinta=(P, Q)[i % 2]), pos=(R.uniform(-.10, .10), R.uniform(-.10, .10), z), rot=(0, R.uniform(-3, 3), i * 33)); z += h * .88
    dente(v + "p", (0, 0, z - .15), 1.9, .42, False, 7, 4, Q)
with variante("ColunaDeCaverna", 10.5, assenta=.5) as v:
    dente(v + "a", (0, 0, 0), 7.4, 2.1, False, 9, 5, P, .05); dente(v + "b", (.1, 0, 13.6), 8.2, 2.2, True, 9, 5, Q, .05); torno(v + "no", [(.62, -.9), (1.02, -.35), (.95, .3), (.60, .9)], 9, pos=(.05, 0, 6.3), bisel=.05, gomos=5, fundo_gomo=.12, tinta=R_); laje(v + "l", (5.4, 5.0, 1.3), (.1, 0, 13.6), P, (2, -2, 20))
    for i, (x, y, c, r, b) in enumerate(((1.7, -.9, 3.0, .7, 0), (-1.8, -.6, 2.1, .62, 0), (-1.5, .9, 4.0, .6, 1), (1.6, .6, 3.0, .5, 1), (.4, -1.9, 1.5, .5, 0))): dente(f"{v}d{i}", (x, y, 13.3 if b else 0), c, r, bool(b), 7, 4, (Q, P)[i % 2])
with variante("CristalCiano", 19, assenta=.35) as v:
    laje(v + "b1", (4.6, 3.6, 1.3), (0, 0, .3), R_); laje(v + "b2", (2.2, 2.0, 1.1), (-1.9, -.9, .2), P); R = rnd(v)
    for i, (a, t, h, r) in enumerate(((0, 4, 5.4, .72), (20, 26, 4.0, .56), (150, 24, 4.3, .60), (-95, 30, 3.0, .50), (-40, 38, 2.5, .40), (215, 42, 2.3, .40), (80, 34, 2.6, .44))): o = graus(a, .55 if i else 0, .5); cristal(f"{v}c{i}", h, r, 6, .30, pos=o, rot=(0, t, a), bisel=.02, tinta=CI if i != 2 else CL)
    for i, (a, q, h) in enumerate(((-70, 1.25, 1.1), (-25, 1.55, .8), (195, 1.5, .9), (-110, 1.5, .65))): cristal(f"{v}luz{i}", h, .17, 5, .4, pos=graus(a, q * .92, .35), rot=(0, 24, a), bisel=0, tinta=tinta("neon", "#7fe6e0"), grupo="luz")
with variante("CristalLilas", 26.5, assenta=.3) as v:
    R = rnd(v); laje(v + "g", (4.8, 4.2, 2.0), (0, 0, .35), P, (0, 0, 15))
    for i in range(13): a = i * 137.5; q = .35 + 1.45 * math.sqrt(i / 13); h = R.uniform(1.1, 2.3) * (1.15 - .3 * i / 13); cristal(f"{v}c{i}", h, R.uniform(.26, .42), 5, .34, pos=graus(a, q, 1.0 - .16 * q), rot=(0, 12 + 24 * q / 1.8, a), bisel=0, tinta=CL if i % 4 else CI)
    for i in range(4): a = i * 90 + 25; cristal(f"{v}luz{i}", R.uniform(.7, 1.1), .16, 5, .4, pos=graus(a, 1.15, .95), rot=(0, 32, a), bisel=0, tinta=tinta("neon", "#c3a8ff"), grupo="luz")
with variante("RaizPendente", 34, teto=7) as v:
    K = tinta("madeira", "#6a5a50", veio=1.3, escala=.7); R = rnd(v); laje(v + "l", (4.0, 2.8, 1.1), (0, 0, 6.6), tinta("terra", "#5f5048"))
    for i, (x, y, c, r) in enumerate(((-.9, .1, 5.6, .30), (.1, -.35, 6.3, .36), (1.0, .2, 4.9, .28), (.5, .6, 3.4, .20), (-.4, .6, 3.9, .20))):
        Z = [Vector((x + .30 * math.sin(k * 1.5 + i * 2) * (k / 6), y + .22 * math.cos(k * 1.2 + i) * (k / 6), 6.6 - c * k / 6)) for k in range(7)]; tubo(f"{v}r{i}", Z, [r, r * .86, r * .70, r * .55, r * .4, r * .25, .02], n=9, lados=5, ponta="fina", tinta=K)
        for j, k in enumerate((2, 3, 4)[: 3 if i < 3 else 1]): g = R.uniform(0, 360); o = Z[k]; tubo(f"{v}f{i}{j}", [o, o + graus(g, .35, -.3), o + graus(g + 25, .5, -1.1 - .3 * j)], [r * .42, r * .28, .015], n=4, lados=3, ponta="fina", tinta=K)
    manto(v + "mg", (-.3, -.3, 6.95), (3.4, 2.4, .6), cor=("#4f6f55", "#84a878"), franja=11, queda=.9)
fecha(PASTA, textura=1024, foco=(19, 0, 2.4, 5), dist=60, sem_chao=("EstalactiteA", "EstalactiteB", "CortinaDePedra", "RaizPendente"), escuro=True, clarao=.30, chao="#4f4b60")
