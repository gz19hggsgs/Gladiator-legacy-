"""Gramineas: repetidas aos milhares, por isso curtas em triangulos."""
# IDEIA     cada capim e um penteado do vento: crista, topete, chafariz, franja e moicano
# SILHUETA  A tufo curto; B chafariz; C capim alto com espigas; D penacho de palha; E faixa de relva; F trevo
# CORES     60 relva #87a05b | 30 palha #d3bd80 | 10 espiga cobre
# ESCALA    x1 a x1.6 no jogo: 1 a 6 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Relvas", 34)

def chafariz(M, v, n, h, abre, W, r0=.25, vento=0, seg=3, tons=3, q0=0):
    R = rnd(v, q0)
    for i in range(n):
        a = i * 137.5 + R.uniform(-20, 20); t = (i + .5) / n; H = h * R.uniform(.72, 1.12) * (1 - .25 * t); q = abre * (.25 + .9 * t); o = graus(a, r0 * math.sqrt(t), -.08); d = graus(a, q) + Vector((vento, 0, 0))
        M.lamina(R.randrange(tons), [o + d * (s / seg) ** 1.8 + Vector((0, 0, H * (s / seg) * (1 - .22 * t * (s / seg) ** 2))) for s in range(seg + 1)], W * R.uniform(.8, 1.15), graus(a + 90), perfil=(.7, 1, .7, 0))

def espiga(v, i, p, d, c, cor, r=.09): apontar(torno(f"{v}esp{i}", [(0, 0), (r, c * .2), (r * .85, c * .62), (0, c)], 5, bisel=0, tinta=tinta("pele", cor[0], cor2=cor[1])), p, p + d)

with variante("RelvaA", -8.5) as v: M = Maco(v, RELVA); chafariz(M, v, 15, 1.25, .75, .24, .4, .12, 2); M.fim(.7)
with variante("RelvaB", -5) as v: M = Maco(v, RELVA); chafariz(M, v, 17, 2.5, 1.55, .26, .35, 0, 3); M.fim(.6)
with variante("RelvaC", 0) as v:
    M = Maco(v, RELVA); chafariz(M, v, 10, 2.7, .8, .24, .4, .35, 3); M.fim(.6); R = rnd(v, "e")
    for i, (x, y, h) in enumerate(((.1, .1, 4.3), (-.35, .2, 3.7), (.4, -.3, 3.9), (-.1, -.4, 3.3), (.3, .35, 3.5))): p = Vector((x * 1.5 + .75, y * 1.6, h)); tubo(f"{v}h{i}", [(x * .5, y * .5, -.05), (x + .15, y, h * .6), tuple(p)], [.05, .045, .035], n=3, lados=3, tinta=tinta("folha", "#8a9a58")); espiga(v, i, p - Vector((.05, 0, .1)), Vector((.45, y * .2, 1)), .95, ("#a8673f", "#e3b27c"), .12)
with variante("RelvaD", 5) as v:
    M = Maco(v, PALHA); chafariz(M, v, 11, 2.2, 1.3, .22, .35, .3, 3); R = rnd(v, "p")
    for i in range(5):
        a = i * 72 + 10; h = 3.3 + .35 * (i % 3); t = graus(a, .7, h) + Vector((.5, 0, 0)); tubo(f"{v}h{i}", [graus(a, .12, -.05), graus(a, .3, h * .6), t], [.05, .045, .03], n=3, lados=3, tinta=tinta("folha", "#b39b5f"))
        for j in range(4): M.folha(2 if j < 2 else 1, t + Vector((.03 * j, 0, .16 * j - .15)), Vector((.55, R.uniform(-.5, .5), .8)) + graus(j * 72, .35), graus(j * 72), .85 - .07 * j, .26, cair=.25, vinco=.3)
    M.fim(.5)
with variante("RelvaE", 11.5) as v:
    M = Maco(v, RELVA); R = rnd(v)
    for i in range(30):
        x = -3.1 + 6.2 * (i // 3 + R.uniform(.35, .65)) / 10; y = .40 * math.sin(x * 1.1) + R.uniform(-.1, .1); h = R.uniform(.8, 2.0); g = i * 137 + R.uniform(-30, 30); d = graus(g, R.uniform(.3, .8)) + Vector((.2, 0, 0)); o = Vector((x, y, -.08)) + graus(g, .1); M.lamina(R.randrange(3), [o, o + d * .28 + Vector((0, 0, h * .58)), o + d + Vector((0, 0, h))], R.uniform(.20, .28), graus(g + 90), perfil=(.8, 1, 0))
    M.fim(.7)
with variante("TrevoA", 17.5) as v:
    M = Maco(v, BREJO); R = rnd(v)
    for i in range(10):
        o = graus(i * 137.5, math.sqrt((i + .5) / 10) * 1.1); h = R.uniform(.35, .75); tp = o * 1.12 + Vector((0, 0, h)); tubo(f"{v}h{i}", [o - Vector((0, 0, .05)), tp], [.035, .03], n=2, lados=3, tinta=tinta("folha", "#4c7a62")); g = R.uniform(0, 120)
        for j in range(3): M.folha((i + j) % 3, tp, graus(g + j * 120, 1, .12), (0, 0, 1), .52, .50, cair=.12, vinco=.22, meio=.62)
    M.fim(.5)
fecha(PASTA, textura=512, foco=(0, 0, 2, 3.6), dist=30)
