"""Madeira no chao: troncos caidos, galhos, tocos e raizes expostas."""
# IDEIA     a arvore caida vira casa: cada tronco ja foi alugado por musgo, orelha-de-pau ou broto novo
# SILHUETA  A tronco oco deitado com placa de raiz; B tronco partido em dois degraus; C curvo em ponte; D toco lascado; E toco largo com broto; F feixe de galhos; G galho em Y
# CORES     60 casca #6d5c52 | 30 musgo #6b8446 | 10 miolo claro #b89a78 e orelha cobre
# ESCALA    x1.5 a x2.5 no jogo
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Troncos", 33)
K = tinta("madeira", CASCA, veio=1.5, escala=.8); O = tinta("pele", "#b9855c", cor2="#ead2ae"); C_ = tinta("madeira", "#b89a78", veio=.8)

def musgo(v, i, c, t, rot=(0, 0, 0)): return manto(f"{v}mg{i}", Vector(c) + Vector((0, 0, .17)), (t[0], t[1] * 1.18, t[2] * 1.2), rot, franja=9, queda=.75)
def orelha(v, i, p, e, rot=(0, 0, 0)): return torno(f"{v}or{i}", [(0, -.06), (.52, 0), (.66, .12), (.46, .28), (0, .34)], 7, pos=p, rot=rot, bisel=0, tinta=O) if e is None else mover(torno(f"{v}or{i}", [(0, -.06), (.52, 0), (.66, .12), (.46, .28), (0, .34)], 7, rot=rot, bisel=0, tinta=O), esc=e, pos=p)
def brotos(v, L, tons=SALVIA):
    M = Maco(v + "broto", tons); R = rnd(v, "b")
    for (p, n, c) in L:
        for j in range(n): a = j * 360 / n + R.uniform(-20, 20); M.folha(j % 3, p, graus(a, .8, R.uniform(.5, 1.1)), graus(a, -.5, 1), c * R.uniform(.8, 1.2), c * .42, cair=.22, vinco=.4)
    M.fim(.5)
def placa_raiz(v, c, r, n, sem=""):
    """Raizes arrancadas que abrem em leque no pe do tronco caido (eixo X, para -X)."""
    R = rnd(v, "pr", sem)
    for i in range(n):
        a = math.radians(i * 360 / n + R.uniform(-12, 12)); q = r * R.uniform(1.5, 2.2); o = Vector(c); d = Vector((0, math.cos(a), math.sin(a)))
        if d.z < -.3: q *= .62
        tubo(f"{v}pr{i}", [o + Vector((.9, 0, 0)) + d * r * .5, o + d * r * .95, o + Vector((-.5, 0, 0)) + d * q * .75, o + Vector((R.uniform(-.9, .1), 0, R.uniform(-.3, .2))) + d * q], [r * .42, r * .36, r * .22, .05], n=6, lados=5, ponta="fina", tinta=K)

with variante("TroncoA", -19, assenta=.45) as v:
    t = tubo(v + "tronco", [(-4.6, 0, 1.0), (-1.5, .2, 1.1), (1.8, -.1, .95), (4.8, .15, .85)], [1.25, 1.1, 1.02, .98], n=9, lados=9, ponta="reta", tinta=K); escavar(t, "circulo", (.15, .85), (1.45, 1.45), fundo=2.6, lado="direita", casca=.16, corte="#b89a78") if False else None
    for i in range(9): a = i * 40 + 10; mg = Maco(f"{v}lasca{i}", [("#6d5c52", "#c0a181")], "madeira"); mg.folha(0, Vector((4.3, .15, .85)) + Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))) * .78, Vector((1, .12 * math.cos(math.radians(a)), .12 * math.sin(math.radians(a)))), Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))), 1.1 + .5 * (i * 7 % 3) / 2, .78, cair=0, vinco=.4, meio=.34); mg.fim(.9)
    torno(v + "miolo", [(0, 0), (.80, 0), (.74, .12), (0, .16)], 9, rot=(0, 90, 0), pos=(4.74, .15, .85), bisel=0, tinta=tinta("madeira", "#3b302f"))
    placa_raiz(v, (-4.4, 0, 1.0), 1.25, 9); musgo(v, 0, (-1.2, .15, 1.95), (3.4, 1.7, .72), (4, 2, 4)); musgo(v, 1, (2.3, -.1, 1.72), (2.0, 1.5, .6), (-5, -3, 12))
    for i, (x, z, e) in enumerate(((-.2, .9, .95), (.7, 1.25, .75), (1.25, .8, .6))): orelha(v, i, (x, -1.0, z), e)
    brotos(v, [((3.3, 0, 1.8), 6, 1.1)]); tubo(v + "galho", [(.2, .3, 1.6), (.6, 1.3, 2.7), (1.3, 1.7, 3.9)], [.38, .26, .06], n=5, lados=5, ponta="fina", tinta=K)
with variante("TroncoB", -6, assenta=.4) as v:
    tubo(v + "t1", [(-4.8, .3, 1.6), (-2.5, 0, 1.15), (-.3, -.1, .8)], [.80, .86, .84], n=6, lados=8, ponta="reta", tinta=K); tubo(v + "t2", [(.5, .2, .78), (2.6, .7, .74), (4.6, 1.4, .70)], [.84, .76, .62], n=6, lados=8, ponta="reta", tinta=K)
    for k, (x, s) in enumerate(((-.5, 1), (.7, -1))):
        mg = Maco(f"{v}la{k}", [("#9a806a", "#d3b591")], "madeira")
        for i in range(8): a = math.radians(i * 45 + k * 20); d = Vector((0, math.cos(a), math.sin(a))); mg.folha(0, Vector((x, 0, .8)) + d * .48, Vector((s, 0, 0)) + d * .1, d, .75 + .55 * ((i * 5 + k) % 3) / 2, .62, cair=0, vinco=.5, meio=.34)
        mg.fim(.9)
    pedra(v + "apoio", (2.6, 2.2, 1.5), pos=(-3.9, .3, 0), rot=(0, 5, 20), cortes=12, tinta=tinta("pedra", LAV, musgo=.5, cor2=MUSGO, rachaduras=.4)); musgo(v, 0, (-2.3, 0, 1.82), (2.5, 1.35, .6), (0, 11, 0)); musgo(v, 1, (3.0, .85, 1.32), (1.9, 1.2, .5), (0, 2, 18))
    for i, (x, y, z, e) in enumerate(((-1.5, -.86, .95, .8), (-2.1, -.84, 1.35, .6), (2.2, -.1, .75, .72))): orelha(v, i, (x, y, z), e)
with variante("TroncoC", 6, assenta=.5) as v:
    e, r = [(-5.2, 0, .1), (-3.2, 0, 1.7), (0, 0, 2.7), (3.2, .1, 1.9), (5.4, .1, .2)], [.95, .86, .78, .70, .62]; tubo(v + "tronco", e, r, n=13, lados=8, tinta=K); musgo(v, 0, (-.6, 0, 3.30), (3.3, 1.30, .62), (0, -3, 0)); musgo(v, 1, (-3.5, 0, 2.2), (1.9, 1.3, .6), (0, -36, 0))
    R = rnd(v); mg = Maco(v + "barba", BREJO)
    for i in range(11): p, q = eixo_em(e, r, .26 + .5 * i / 10); mg.folha(i, p + Vector((0, R.uniform(-.35, .35), -q * .75)), (R.uniform(-.1, .1), R.uniform(-.15, .15), -1), (0, -1, 0), R.uniform(.8, 1.9), .42, cair=0, vinco=.3, meio=.34)
    mg.fim(.5); brotos(v, [((1.4, .05, 3.2), 6, 1.0), ((2.3, .1, 2.9), 4, .7)]); raizes(v, K, .5, (150, 180, 215), (.6, 1.2), .5); mover([p for p in pecas() if p.name.startswith(v + "rz")], pos=(-5.0, 0, 0))
with variante("TocoA", 15.5, assenta=.35) as v:
    t = tubo(v + "tronco", [(0, 0, -.2), (.1, 0, 1.2), (.05, 0, 2.3)], [1.30, 1.02, .98], n=6, lados=9, ponta="reta", tinta=K); raizes(v, K, 1.2, (-110, -45, 20, 85, 150, 210), (1.0, 2.2), 1.1)
    mg = Maco(v + "lasca", [("#8d7460", "#d3b591")], "madeira")
    for i in range(9): a = i * 40; mg.folha(0, graus(a, .66, 2.0), graus(a, .06, 1), graus(a), .7 + 2.0 * max(0, math.cos(math.radians(a - 130))) ** 2 + .3 * (i % 3), .86, cair=0, vinco=.45, meio=.34)
    mg.fim(.9)
    for i, (a, z, e) in enumerate(((-75, .9, 1.0), (-48, 1.4, .72), (-95, 1.6, .55))): orelha(v, i, graus(a, 1.02, z), e)
with variante("TocoB", 22.5, assenta=.35) as v:
    tubo(v + "tronco", [(0, 0, -.2), (0, 0, .8), (.05, 0, 1.5)], [1.9, 1.55, 1.5], n=5, lados=10, ponta="reta", tinta=K); torno(v + "corte", [(0, 0), (1.42, 0), (1.36, .12), (0, .15)], 10, pos=(.05, 0, 1.53), bisel=0, tinta=C_); raizes(v, K, 1.7, (-120, -60, 0, 55, 120, 180), (1.1, 2.0), .9)
    musgo(v, 0, (-.9, .6, 1.5), (1.7, 1.4, .6), (4, -5, 30)); tubo(v + "mudinha", [(.5, .2, 1.5), (.65, .2, 2.4), (.5, .2, 3.1)], [.13, .09, .05], n=4, lados=5, tinta=K); brotos(v, [((.5, .2, 3.0), 7, 1.15), ((.62, .2, 2.3), 3, .7)])
with variante("GalhosA", 29, assenta=.12) as v:
    R = rnd(v)
    for i in range(7): a = R.uniform(-32, 32) + (90 if i == 3 else 0); c = R.uniform(1.6, 2.9); d = graus(a, c); o = Vector((R.uniform(-.5, .5), R.uniform(-.7, .7), .18 + .17 * (i // 2))); tubo(f"{v}g{i}", [o - d, o + Vector((0, 0, R.uniform(.0, .3))) + d * .1, o + d], [.17, .14, .03], n=4, lados=5, ponta="fina", tinta=K)
with variante("GalhosB", 35.5, assenta=.15) as v:
    tubo(v + "a", [(-3.0, 0, .2), (-.8, .2, .45), (1.0, .1, .6), (3.0, -.7, 1.5)], [.36, .30, .23, .04], n=8, lados=6, ponta="fina", tinta=K); tubo(v + "b", [(-.2, .15, .5), (1.1, 1.0, .9), (2.3, 1.7, .5)], [.22, .16, .03], n=5, lados=5, ponta="fina", tinta=K); tubo(v + "c", [(-1.3, .15, .4), (-.7, -.8, .9), (.2, -1.6, .15)], [.18, .13, .03], n=5, lados=5, ponta="fina", tinta=K)
    musgo(v, 0, (-1.5, .1, .62), (1.5, .68, .32), (0, -5, 5)); brotos(v, [((2.5, -.5, 1.25), 5, .62), ((1.9, 1.5, .7), 4, .55)], COBRE)
fecha(PASTA, foco=(-19, 0, 1.6, 7), dist=60)
