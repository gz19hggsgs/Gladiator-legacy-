"""Pinheiro da Serra: encostas altas e borda do mapa."""
# IDEIA     pinheiros que usam capa: os ramos descem em ponta como franja encharcada de orvalho
# SILHUETA  A lanca estreita; B gordo de saia larga; C dobrado pelo vento, galhos so de um lado; D filhote
# CORES     60 verde-azulado #3d6a5f | 30 casca escura | 10 ponta clara #a3c29a
# ESCALA    x2.6 no jogo: 20 a 52 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Pinheiros", 22)
K = tinta("madeira", "#5d4c48", veio=1.4, escala=.8)

def andares(v, eixo, raios, L, lado=None):
    """L = [(t, raio, franjas, queda)] de baixo para cima. lado = angulo para onde o vento empurra."""
    R = rnd(v); M = Maco(v + "ramos", PINHO); m = len(L)
    for i, (t, a, n, q) in enumerate(L):
        p, _ = eixo_em(eixo, raios, t); f = R.uniform(0, 360); alto = .75 + a * .42
        cone = torno(f"{v}miolo{i}", [(a * .60 * (1 if lado is None else .62), -a * q * .55), (a * .42, a * .02), (.06, alto)], 7, rot=(0, 0, f), pos=p, bisel=0, tinta=tinta("pele", "#2b4a48", cor2="#3d6a5f"))
        for fila, (k, e, z, s) in enumerate(((n, 1.0, 0, 0), (max(4, n - 2), .66, alto * .36, .5))):
            for j in range(k):
                g = f + (j + s) * 360 / k + R.uniform(-9, 9); c = a * e * R.uniform(.84, 1.16)
                if lado is not None: c *= .52 + .62 * max(0, math.cos(math.radians(g - lado)))
                fora = graus(g); o = p + fora * c * .16 + Vector((0, 0, z + alto * .20)); d = fora + Vector((0, 0, -q * (1.05 if fila == 0 else 1.25) * R.uniform(.85, 1.15)))
                tom = min(2, int(i / m * 1.3 + fila * 1.15 + R.random() * .9)); M.folha(tom, o, d, Vector((0, 0, 1)) + fora * .5, c * 1.02, c * (.50 if fila == 0 else .56), cair=.10, vinco=.5, meio=.58)
    p, _ = eixo_em(eixo, raios, 1)
    for j in range(4): M.folha(2, p + Vector((0, 0, -.2)), graus(j * 90 + 20, .30, 1), graus(j * 90 + 20, 1, .2), .95, .34, cair=.0)
    M.fim(.62)

with variante("PinheiroA", -11) as v:
    e, r = [(0, 0, -.2), (.12, 0, 5), (-.05, 0, 11), (.05, 0, 18.6)], [.66, .46, .30, .06]
    tubo(v + "tronco", e, r, n=8, lados=7, tinta=K); raizes(v, K, .62, (-90, 0, 80, 180), (.6, 1.1), .8)
    andares(v, e, r, [(.24, 2.9, 9, .56), (.335, 2.45, 8, .64), (.43, 2.5, 8, .66), (.52, 1.95, 8, .74), (.61, 1.9, 7, .78), (.70, 1.4, 7, .84), (.78, 1.25, 6, .90), (.85, .95, 6, .96), (.92, .72, 5, 1.05), (.975, .42, 4, 1.1)])
    for i, (a, z) in enumerate(((-60, 1.9), (150, 2.4))): tubo(f"{v}seco{i}", [graus(a, .3, z), graus(a + 8, 1.0, z + .1), graus(a + 2, 1.6, z - .2)], [.13, .08, .02], n=4, lados=4, ponta="fina", tinta=K)
with variante("PinheiroB", -2) as v:
    e, r = [(0, 0, -.2), (-.1, 0, 4), (.1, 0, 8), (0, 0, 13.2)], [.84, .58, .36, .06]
    tubo(v + "tronco", e, r, n=8, lados=7, tinta=K); raizes(v, K, .8, (-70, 10, 95, 170, 235), (.7, 1.4), .9)
    andares(v, e, r, [(.235, 4.1, 11, .40), (.37, 3.3, 10, .48), (.50, 3.05, 9, .52), (.63, 2.1, 8, .62), (.75, 1.75, 7, .72), (.855, 1.05, 6, .86), (.93, .74, 5, .98), (.98, .42, 4, 1.1)])
with variante("PinheiroC", 7.5) as v:
    e, r = [(0, 0, -.2), (.1, 0, 3), (.9, 0, 7), (2.6, .1, 11), (4.5, .1, 13.6)], [.80, .60, .46, .30, .07]
    tubo(v + "tronco", e, r, n=10, lados=7, tinta=K); raizes(v, K, .78, (-120, 170, 120, 30), (.9, 1.7), 1.0)
    andares(v, e, r, [(.34, 3.4, 9, .34), (.50, 3.2, 9, .36), (.65, 2.8, 8, .40), (.79, 2.2, 7, .46), (.91, 1.4, 6, .55)], lado=0)
    for i, (t, a, c) in enumerate(((.20, 200, 1.7), (.30, 165, 1.3), (.44, 190, 1.5))):
        p, q = eixo_em(e, r, t); tubo(f"{v}seco{i}", [p, p + graus(a, c * .6, .25), p + graus(a + 12, c, .05)], [q * .36, q * .2, .03], n=4, lados=5, ponta="fina", tinta=K)
with variante("PinheiroD", 15) as v:
    e, r = [(0, 0, -.2), (.05, 0, 2), (.02, 0, 6.2)], [.30, .2, .04]
    tubo(v + "tronco", e, r, n=5, lados=6, tinta=K)
    andares(v, e, r, [(.20, 1.80, 8, .46), (.34, 1.45, 7, .56), (.48, 1.32, 7, .62), (.62, 1.0, 6, .74), (.75, .85, 5, .84), (.87, .58, 5, .95), (.96, .36, 4, 1.05)])
fecha(PASTA, foco=(-2, 0, 5, 9), dist=70)
