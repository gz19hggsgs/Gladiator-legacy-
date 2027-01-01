"""Arvores secas: cristas, clareiras queimadas e beira de caverna."""
# IDEIA     arvores que morreram gesticulando: uma aponta, uma se rende, uma segura a cabeca
# SILHUETA  A torre quebrada com lascas e oco; B mao aberta de garras; C tombando, barba de musgo so de um lado
# CORES     60 madeira cinza #7d716c | 30 oco escuro | 10 musgo #86ad8c e orelhas-de-pau #c58a5a
# ESCALA    x2.3 no jogo: 20 a 30 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("ArvoresSecas", 27)
K = tinta("madeira", "#7d716c", veio=1.8, escala=.8, cor2="#5a4f4d"); O = tinta("pele", "#b9855c", cor2="#ead2ae")

def garra(v, n, o, a, c, r, sobe=.7, filhos=2, sem=0):
    """Galho seco que se divide em pontas."""
    R = rnd(v, n, sem); o = Vector(o); P = [o]; d = graus(a, 1, sobe).normalized()
    for i in range(3): d = (d + Vector((R.uniform(-.42, .42), R.uniform(-.42, .42), R.uniform(-.22, .42)))).normalized(); P.append(P[-1] + d * c / 3)
    tubo(f"{v}{n}", P, [r, r * .7, r * .44, .03], n=6, lados=5 if r > .18 else 4, ponta="fina", tinta=K)
    for j in range(filhos):
        q = P[1].lerp(P[2], .25 + .6 * j / max(1, filhos)); garra(v, f"{n}{j}", q, a + R.choice((-1, 1)) * R.uniform(32, 62), c * R.uniform(.42, .58), r * .46, sobe * R.uniform(.5, 1.5), filhos - 2 if filhos > 2 else 0, j)

def orelhas_pau(v, alvo, L, centro=(0, 0)):
    for i, (a, z, e) in enumerate(L):
        p, n = superficie(alvo, graus(a, 6, z) + Vector((*centro, 0)), (*centro, z)); mover(torno(f"{v}orelha{i}", [(0, -.03), (.55, 0), (.70, .10), (.50, .24), (0, .30)], 8, bisel=0, tinta=O), esc=e, pos=p)

with variante("SecaA", -7.5) as v:
    e, r = [(0, 0, -.25), (.15, 0, 2.5), (-.2, 0, 5.2), (.1, 0, 7.6)], [1.25, .95, .85, .74]
    t = tubo(v + "tronco", e, r, n=10, lados=9, ponta="reta", tinta=K); escavar(t, "gota", (-.1, 3.6), (1.05, 2.1), fundo=.9, casca=.2, corte="#a08f80")
    for i, (a, h, w) in enumerate(((-100, 2.3, .62), (-30, 1.1, .55), (40, 1.7, .58), (110, .9, .5), (170, 2.9, .66), (225, 1.3, .52))):
        M = Maco(f"{v}lasca{i}", [("#7d716c", "#c2ad96")], "madeira"); M.folha(0, graus(a, .60, 7.0), graus(a + 20, .10, 1), graus(a), h + .5, w * 1.5, cair=-.04, vinco=.5, meio=.30); M.fim(.9)
    raizes(v, K, 1.2, (-125, -60, 5, 70, 140, 205), (1.1, 2.2), 1.3); garra(v, "ga", (.5, 0, 5.6), 10, 4.0, .34, .55, 2); garra(v, "gb", (-.6, 0, 4.4), 195, 2.4, .24, .9, 1); orelhas_pau(v, t, [(-60, 1.9, .9), (-38, 2.5, .68), (-75, 2.9, .5)])
with variante("SecaB", 1) as v:
    e, r = [(0, 0, -.25), (-.2, 0, 2.0), (.25, 0, 4.2), (.1, 0, 5.8)], [.95, .70, .62, .50]
    tubo(v + "tronco", e, r, n=9, lados=8, tinta=K); raizes(v, K, .9, (-100, -30, 50, 130, 205), (1.0, 2.0), 1.1)
    for i, (z, a, c, q, s, f) in enumerate(((5.4, 178, 6.0, .40, 1.1, 3), (5.6, 20, 6.6, .42, 1.5, 3), (5.5, 85, 5.0, .34, 1.8, 2), (5.3, -75, 4.8, .33, 1.3, 2), (3.6, 200, 3.0, .24, .6, 1))): garra(v, f"g{i}", (.1, 0, z), a, c, q, s, f)
with variante("SecaC", 10) as v:
    e, r = [(-1.6, 0, -.25), (-1.3, 0, 1.7), (-.3, 0, 4.0), (1.4, .1, 6.2), (3.5, .1, 7.9)], [1.0, .80, .66, .52, .32]
    t = tubo(v + "tronco", e, r, n=12, lados=8, tinta=K); raizes(v, K, .95, (-110, 100, 155, 190, 225), (1.2, 2.5), 1.3); mover([p for p in pecas() if p.name.startswith(v + "rz")], pos=(-1.6, 0, 0))
    garra(v, "g0", (3.3, .1, 7.8), 5, 3.6, .28, .5, 2); garra(v, "g1", (1.2, .1, 6.0), 170, 3.4, .28, 1.6, 2); garra(v, "g2", (2.4, .1, 7.0), -60, 2.6, .22, .8, 1)
    R = rnd("barba"); M = Maco(v + "barba", BREJO)
    for i in range(17):
        q, d, rr = trilho(e, .42 + .56 * i / 16, r); H = R.uniform(1.0, 2.5); o = Vector(q) + Vector((0, R.uniform(-.25, .25), -rr * .7))
        for s in range(2): M.folha(R.randrange(3), o + Vector((0, 0, -H * s * .42)), (R.uniform(-.12, .12), R.uniform(-.12, .12), -1), (0, -1, .1), H * .66, .50 - .14 * s, cair=0, vinco=.28, meio=.32)
    M.fim(.55); orelhas_pau(v, t, [(-85, 1.5, .9), (-60, 2.1, .7)], (-1.2, 0))
fecha(PASTA, foco=(-7.5, 0, 3.6, 5), dist=70)
