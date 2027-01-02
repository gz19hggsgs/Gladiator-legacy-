"""Tapetes de gramado: cobrem o chao em volta do jogador. Peca nova do mapa natural; nao substitui as relvas soltas."""
# IDEIA     o campo penteado pelo vento: cada tapete e uma onda, com crista clara e fundo escuro
# SILHUETA  A campo; B capim alto tombado com plumas; C campo florido; D chao de mata; E pasto dourado da serra; F pedrisco com relva
# CORES     60 relva #587a48 | 30 crista #8fae6a | 10 lilas e creme
# ESCALA    x1: tapetes de 11 studs, lamina de 1 a 3 studs, encaixam em grade de 9 studs
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
familia("Gramados", 51)
CAMPO = [("#6f9d5a", "#99c56f"), ("#7cab62", "#b0d87e"), ("#8bb96a", "#cfea96")]; MATA = [("#5f8b5b", "#8ab476"), ("#6c9b64", "#9fc782"), ("#7dab70", "#bbda94")]; OURO = [("#7f8f52", "#aab56c"), ("#929858", "#c9c47e"), ("#a8a564", "#e3d796")]; NEVE = ("#d9cdbf", "#fbf3e2"); ROXA = ("#7d6fa8", "#c3b3e0"); ROSA = ("#b0707c", "#ecc0ba")

def tufos(M, v, n, h, W, folhas=5, abre=.55, raio=5.4, vento=.35, q=0, alto=None):
    """Tufos bem espacados; no meio do tapete sao mais altos, na beira somem no chao."""
    R = rnd(v, f"t{q}")
    for i in range(n):
        a, d = i * 137.508 + R.uniform(-16, 16), raio * math.sqrt((i + .5) / n); c = graus(a, d); H = h * (1.12 - .34 * (d / raio) ** 2) * R.uniform(.82, 1.2); g0 = R.uniform(0, 360)
        for j in range(folhas):
            g = g0 + j * 360 / folhas + R.uniform(-22, 22); L = H * R.uniform(.78, 1.15); q_ = abre * R.uniform(.6, 1.35); o = c + graus(g, .16) - Vector((0, 0, .12)); M.folha(min(2, max(0, int(R.random() * 2.1 + .9 * (1 - d / raio)))), o, graus(g, q_) + Vector((vento, vento * .3, 1)), graus(g, -1, q_), L, W * R.uniform(.85, 1.2), cair=.30, vinco=.34, meio=.42)
def flores(v, n, raio, tons, h=(1.3, 2.2), r=(.30, .44)):
    R = rnd(v, "fl")
    for i in range(n): p = graus(i * 222.5 + R.uniform(-20, 20), raio * math.sqrt((i + .6) / n)); z = R.uniform(*h); t = p + Vector((.25, .05, z)); tubo(f"{v}t{i}", [p - Vector((0, 0, .1)), t], [.05, .04], n=2, lados=3, tinta=tinta("folha", "#4f7350")); corola(f"{v}c{i}", 5, R.uniform(*r), .5, .09, .11, tons[i % len(tons)], "#e0b070", t, (.25, -.2, 1), i * 29)

with variante("GramadoA", -35) as v: M = Maco(v, CAMPO); tufos(M, v, 30, 1.45, .30, 4); M.fim(.45)
with variante("GramadoB", -21) as v:
    M = Maco(v, CAMPO); tufos(M, v, 20, 1.5, .30, 4, q=1); tufos(M, v, 9, 2.9, .30, 5, .36, 4.4, .55, 2); M.fim(.45); R = rnd(v, "e")
    for i in range(7): p = graus(i * 137.5, 3.9 * math.sqrt((i + .5) / 7)); h = R.uniform(3.0, 4.1); t = p + Vector((1.1, .3, h)); tubo(f"{v}h{i}", [p - Vector((0, 0, .1)), p + Vector((.25, .05, h * .6)), t], [.05, .045, .03], n=3, lados=3, tinta=tinta("folha", "#8f9a5e")); apontar(torno(f"{v}p{i}", [(0, 0), (.14, .30), (.11, .75), (0, 1.15)], 5, bisel=0, tinta=tinta("pele", "#b98a5c", cor2="#ecd3a0")), t - Vector((.05, 0, .1)), t + Vector((.55, .1, .7)))
with variante("GramadoC", -7) as v: M = Maco(v, CAMPO); tufos(M, v, 24, 1.35, .30, 4, q=3); M.fim(.45); flores(v, 13, 4.9, (ROXA, NEVE, ROXA, ROSA))
with variante("GramadoD", 7) as v:
    M = Maco(v, MATA); tufos(M, v, 18, 1.1, .34, 4, q=4); R = rnd(v, "d")
    for i in range(5):
        o = graus(i * 137.5 + 40, 4.0 * math.sqrt((i + .5) / 5))
        for j in range(5): a = j * 72 + i * 31 + R.uniform(-10, 10); M.folha(1 + j % 2, o + graus(a, .12), graus(a, 1, .42), graus(a, -.3, 1), R.uniform(1.0, 1.5), .78, cair=.28, vinco=.30, meio=.50)
    M.fim(.45)
    for i in range(7): p = graus(i * 137.5 + 15, 4.6 * math.sqrt((i + .5) / 7)); pedra(f"{v}s{i}", (R.uniform(.35, .7), R.uniform(.35, .6), R.uniform(.22, .4)), pos=p + Vector((0, 0, .08)), cortes=5, bisel=0, base=False, tinta=tinta("pedra", "#8b8698"))
with variante("GramadoE", 21) as v: M = Maco(v, OURO); tufos(M, v, 28, 1.5, .26, 4, .5, vento=.5, q=5); M.fim(.45)
with variante("GramadoF", 35) as v:
    M = Maco(v, CAMPO); tufos(M, v, 12, 1.0, .30, 4, raio=4.8, q=6); M.fim(.45); R = rnd(v, "p")
    for i in range(20): p = graus(i * 137.508, 4.9 * math.sqrt((i + .5) / 20)); e = R.uniform(.45, 1.25); pedra(f"{v}p{i}", (e * 1.3, e, e * .55), pos=p + Vector((0, 0, e * .12)), rot=(R.uniform(-10, 10), R.uniform(-10, 10), R.uniform(0, 360)), cortes=6, bisel=0, base=False, tinta=tinta("pedra", ("#8b8698", "#a39b9a", "#74708a", "#b3a48e")[i % 4]))
fecha(PASTA, textura=512, foco=(-7, 0, 1.2, 6), dist=34)
