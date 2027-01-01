"""Flores silvestres dos Campos Altos."""
# IDEIA     cada flor tem uma profissao: a que vigia, a que toca sino, a que acende vela, a que reza, a que abre o palco e a que forra a sala
# SILHUETA  A margaridas em alturas diferentes; B torres de tremoco; C arcos de sino; D calices; E lirio-estrela solitario; F tapete
# CORES     60 talo verde #5f8a66 | 30 lilas e creme | 10 cobre
# ESCALA    x1 a x1.5 no jogo: 1 a 5 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Flores", 35)
T = tinta("folha", "#557f5f"); NEVE = ("#d9cdbf", "#fbf3e2"); ROXA = ("#7d6fa8", "#c3b3e0"); ROSA = ("#b0707c", "#ecc0ba")

def talo(v, i, pts, r=.05, n=3): tubo(f"{v}t{i}", pts, [r, r * .8, r * .7], n=n, lados=3, tinta=T)
def base(v, n, c, W=.34, sobe=.55, tons=RELVA, r=.1, M=None):
    f = M is None; M = M or Maco(v + "fo", tons); R = rnd(v, "base")
    for i in range(n): a = i * 360 / n + R.uniform(-14, 14); M.folha(i % 3, graus(a, r, -.05), graus(a, 1, sobe * R.uniform(.7, 1.3)), graus(a, -.5, 1), c * R.uniform(.8, 1.2), W, cair=.28, vinco=.35)
    return M.fim(.5) if f else M

with variante("FlorA", -9) as v:
    base(v, 7, 1.25, .36)
    for i, (a, q, h, r) in enumerate(((-70, .75, 2.9, .62), (30, .55, 3.7, .68), (150, .85, 2.3, .54), (215, .45, 3.2, .50))): p = graus(a, q, h); talo(v, i, [graus(a, .06, -.05), graus(a, q * .4, h * .55), p]); corola(f"{v}f{i}", 8, r, .55, .10, .2, NEVE, "#c98a4b", p, graus(a, .45, 1), i * 20)
with variante("FlorB", -5) as v:
    base(v, 6, 1.1, .30)
    for i, (a, q, h) in enumerate(((-90, .18, 4.3), (30, .5, 3.4), (170, .55, 2.9))):
        p = graus(a, q, h); talo(v, i, [graus(a, .06, -.05), graus(a, q * .7, h * .5), p], .055); M = Maco(f"{v}s{i}", [("#6f6299", "#a292cc"), ("#8677b3", "#c6b7e6"), ("#a79ad0", "#f0e8fb")], "petala")
        for k in range(6):
            z = h * (.46 + .092 * k); c = .52 - .055 * k
            for j in range(4 if k < 5 else 3): g = j * 90 + k * 47; M.folha(k // 2, graus(a, q * (.5 + .09 * k), z), graus(g, 1, 1.15), graus(g, .9, -.6), c, c * .80, cair=.30, vinco=.55, meio=.52)
        M.fim(.5)
with variante("FlorC", -1) as v:
    base(v, 5, 1.5, .42, .8, BREJO)
    for i, (a, c, h) in enumerate(((-30, 1.3, 2.9), (80, 1.1, 2.2), (200, 1.2, 2.5))):
        P = arco((0, 0, -.05), a, c, h, .9, 5); tubo(f"{v}t{i}", P, [.055, .05, .045, .04, .035, .03], n=6, lados=3, tinta=T)
        for j, t in enumerate((3, 4, 5)): e = .26 - .03 * j; torno(f"{v}s{i}{j}", [(.04, .05), (e * .7, -.08), (e * .72, -.30), (e * 1.15, -.44), (0, -.30)], 5, pos=P[t] + Vector((0, 0, -.06)), bisel=0, tinta=tinta("petala", "#6f86b5", cor2="#cfe0f2"))
with variante("FlorD", 3) as v:
    base(v, 6, 1.5, .46, 1.0, BREJO)
    for i, (a, q, h, e) in enumerate(((-80, .45, 2.3, 1.0), (40, .35, 2.9, 1.1), (160, .6, 1.8, .85))):
        p = graus(a, q, h); talo(v, i, [graus(a, .06, -.05), graus(a, q * .5, h * .5), p], .06); M = Maco(f"{v}p{i}", [("#a8553f", "#e49a68"), ("#bb6a48", "#f2c08c")], "petala")
        for j in range(6): g = j * 60; M.folha(j, p + graus(g, .05 * e), graus(g, .34 if j % 2 else .52, 1), graus(g), .88 * e, .56 * e, cair=-.16 if j % 2 else .05, vinco=.35, meio=.5)
        M.fim(.5)
with variante("FlorE", 7.3) as v:
    base(v, 6, 1.9, .52, .35, SALVIA, .12); talo(v, 0, [(0, 0, -.05), (.12, 0, 1.3), (.3, -.15, 2.5)], .085, 4); M = Maco(v + "p", [("#b58fae", "#f3dfe8"), ("#8f7fb6", "#d9ccef")], "petala"); d = Vector((.35, -.55, 1)).normalized(); q = d.to_track_quat("Z", "Y")
    for j in range(10): k = j // 5; w = q @ graus(j * 72 + 36 * k, 1, .28 + .55 * k); M.folha(k, (.3, -.15, 2.45), w, q @ (Vector((0, 0, 1)) - graus(j * 72 + 36 * k, .3)), 1.30 - .30 * k, .50, cair=.22, vinco=.4)
    M.fim(.5); corola(v + "mi", 5, .26, .5, .2, .11, ("#cf9160", "#f2d6a4"), "#e6bb88", Vector((.3, -.15, 2.55)) + d * .1, d)
with variante("FlorF", 11.5) as v:
    R = rnd(v); M = Maco(v + "fo", RELVA)
    for i in range(8):
        o = graus(i * 137.5, .25 + 1.35 * math.sqrt(i / 8)); h = R.uniform(.35, .8); p = o + Vector((R.uniform(-.1, .1), R.uniform(-.1, .1), h)); tubo(f"{v}t{i}", [o - Vector((0, 0, .05)), p], [.035, .03], n=2, lados=3, tinta=T); corola(f"{v}f{i}", 5, R.uniform(.26, .36), .5, .06, .09, (ROXA, NEVE, ROSA)[i % 3], "#e0b070", p, (R.uniform(-.3, .3), R.uniform(-.5, .1), 1), i * 31)
        M.folha(i, o + Vector((0, 0, -.03)), graus(i * 97, 1, .6), (0, 0, 1), .6, .26, cair=.25)
    M.fim(.5)
fecha(PASTA, textura=512, foco=(3, 0, 2.3, 2.6), dist=30)
