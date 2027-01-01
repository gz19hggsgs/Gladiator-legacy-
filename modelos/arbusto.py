"""Arbustos: enchem o chao entre as arvores."""
# IDEIA     vizinhos de temperamentos diferentes: o gordo, o que da fruta, a que se enfeita e o que espeta
# SILHUETA  A almofada dupla; B hastes com frutas saindo do topo; C pompons de flor; D estrela baixa de pontas; E sebe comprida
# CORES     60 salvia | 30 verde-escuro | 10 fruta cobre, flor lilas
# ESCALA    x1.6 no jogo: 4 a 9 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Arbustos", 28)
K = tinta("madeira", CASCA, veio=1, escala=.8)

def moita(v, i, c, t, tons=SALVIA, tri=64, dist=.36, lob=5, **k): return nuvem(f"{v}c{i}", c, t, tons=tons, lobulos=lob, triangulos=tri, giro=47 * i, comp=k.pop("comp", .80), larg=k.pop("larg", .56), dist=dist, erguer=28, baixo=-.4, **k)[0]

with variante("ArbustoA", -8.5, assenta=.28) as v: moita(v, 0, (-.3, 0, 1.0), (1.7, 1.5, 1.25), tri=90); moita(v, 1, (1.25, -.5, .6), (1.05, 1.0, .8), tri=54)
with variante("ArbustoB", -4.2, assenta=.28) as v:
    c = moita(v, 0, (0, 0, .95), (1.45, 1.35, 1.0), BREJO, 80); R = rnd(v)
    for i, a in enumerate((-120, -70, -15, 45, 110, 170, 220)):
        q = .55 + .55 * R.random(); z = 1.9 + R.random() * .8; p = graus(a, q * 1.25, z); tubo(f"{v}h{i}", [graus(a, q * .5, 1.2), graus(a, q, z - .1), p], [.05, .045, .035], n=3, lados=3, tinta=K)
        for j, (dx, dz, e) in enumerate(((0, .02, .19), (.16, -.14, .15), (-.13, -.18, .14))): torno(f"{v}fruta{i}{j}", [(0, -e), (e * .95, -e * .3), (e * .8, e * .55), (0, e)], 5, pos=p + Vector((dx, dx * .6, dz)), bisel=0, tinta=tinta("pele", "#b4593c", cor2="#eab07c"))
with variante("ArbustoC", 0, assenta=.28) as v:
    moita(v, 0, (0, 0, .85), (1.5, 1.4, .95), SALVIA, 76); R = rnd(v)
    for i, (x, y, z, e) in enumerate(((-.9, -.7, 1.55, .62), (.35, -.95, 1.5, .70), (1.0, .1, 1.38, .58), (-.35, .45, 2.05, .66), (.45, .85, 1.35, .56), (-1.15, .55, 1.4, .46))):
        b = torno(f"{v}pom{i}", [(0, -e * .5), (e * .78, -e * .2), (e * .74, e * .42), (0, e * .72)], 7, pos=(x, y, z), bisel=0, tinta=tinta("petala", "#7b6fa3", cor2="#a99ac8")); M = Maco(f"{v}pet{i}", LILAS, "petala")
        for j in range(15):
            g, h = j * 137.5, math.acos(1 - 1.35 * (j + .5) / 15); n = Vector((math.cos(math.radians(g)) * math.sin(h), math.sin(math.radians(g)) * math.sin(h), math.cos(h))); t = n.cross(Vector((.3, .2, 1))).normalized()
            M.folha(min(2, int(n.z * 1.6 + 1.1 + R.uniform(-.5, .6))), Vector((x, y, z)) + n * e * .74 - t * e * .28, t + n * .25, n, e * .62, e * .50, cair=.25, vinco=.3)
        M.fim(.5)
with variante("ArbustoD", 4.2, assenta=.28) as v:
    R = rnd(v); M = Maco(v + "pontas", PINHO)
    for fila, (n, c, s) in enumerate(((11, 1.9, .18), (9, 1.55, .62), (6, 1.15, 1.5))):
        for j in range(n): a = j * 360 / n + fila * 19 + R.uniform(-8, 8); M.folha(min(2, fila + (R.random() > .6)), graus(a, .12, .10 + .10 * fila), graus(a, 1, s), graus(a, -.4, 1), c * R.uniform(.85, 1.15), .58, cair=.12, vinco=.5, meio=.50)
    M.fim(.6)
with variante("ArbustoE", 10, assenta=.28) as v:
    for i, (x, y, a, h) in enumerate(((-2.3, .1, 1.2, .95), (-.6, -.15, 1.4, 1.25), (1.2, .15, 1.3, 1.05), (2.7, -.1, 1.0, .78))): moita(v, i, (x, y, h * .78), (a, a * .82, h), SALVIA if i != 2 else BREJO, 54, .38)
fecha(PASTA, foco=(0, 0, 1.2, 3.6), dist=40)
