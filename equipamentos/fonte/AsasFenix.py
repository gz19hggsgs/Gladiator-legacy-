"""Asas da Fênix: duas laminas que formam um par de asas."""
# IDEIA     a fenix morreu na Arena e deixou as duas asas; cada pena virou uma lamina, da brasa na raiz ao ouro na ponta
# SILHUETA  cada arma e uma asa aberta: cinco penas-lamina em leque, cabeca de ave curvada fazendo a guarda
# CORES     60 carmim #b8342c | 30 laranja #e9742b, ouro | 10 brasa #ffb03a
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("AsasFenix", "fantasia", 13); N = "AsasFenix"; Z = 1.06
def asa():
    P = [(2.62, 4, "#8a1d30", "#ffc24d", .11, .00), (2.10, 17, "#a3262c", "#ffcb5c", .14, .03), (1.62, 31, "#bd3628", "#ffd878", .17, .05), (1.18, 47, "#d44f27", "#ffe394", .20, .06), (.78, 66, "#e56c28", "#fff0b8", .23, .06)]
    for i, (c, a, cor, fio, e, x) in enumerate(P):
        placa(f"pn{i}", [(-.10, 0, 1), (.08, 0, 1), (.20, c * .30), (.27, c * .62), (.20, c * .85), (.02, c, 1), (-.05, c * .84), (-.07, c * .5)], e, centro=False, suave=3, bisel=.03, fio=.12, fio_onde=lambda x, z: 1 if x > .06 else 0, pos=(x, 0, Z + .28 - .05 * i), rot=(0, a, 0), tinta=metal(cor, fio))
        q = placa(f"rq{i}", [(-.022, 0, 1), (.022, 0, 1), (.03, c * .5), (.0, c * .78, 1), (-.015, c * .5)], e + .03, centro=False, suave=2, bisel=.008, pos=(x + .05 * math.cos(math.radians(a)), 0, Z + .34 - .05 * i), rot=(0, a + 4, 0), tinta=tinta("gema", "#ffd766", aceso=.9))
    # costas da asa: osso de ouro que sobe e termina em gancho
    tubo("braco", [(-.02, 0, Z + .05), (-.14, 0, Z + .60), (-.10, 0, Z + 1.20), (.06, 0, Z + 1.72)], [.13, .11, .085, .02], n=10, lados=8, ponta="fina", tinta=OURO)
    for i, z in enumerate((.42, .78, 1.10)): garra(f"pq{i}", (-.12, 0, Z + z), (-.36 + .05 * i, 0, Z + z + .34), .075, (-.04, 0, -.06), lados=5, tinta=tinta("pena", "#c23a2c", cor2="#ffb35a"))
    # cabeca da fenix curvada sobre a mao
    organico("cab", [capsula((.0, 0, Z - .02), (.30, 0, Z + .04), .18, .17), bola((.46, 0, Z + .0), (.21, .18, .19)), capsula((.58, 0, Z + .0), (.86, 0, Z - .24), .105, .02)], mistura=.06, triangulos=420, tinta=tinta("pele", "#b8342c", manchas=[mancha((.78, 0, Z - .12), .19, "#f2b53f")]))
    for s in (1, -1): gema(f"ol{s}", .05, .04, 6, pos=(.50, -s * .16, Z + .05), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#fff0a0", .9))
    for i, (x, h, a) in enumerate(((.40, .34, -18), (.30, .40, -32), (.20, .34, -46))): garra(f"cr{i}", (x, 0, Z + .10), (x + math.sin(math.radians(a)) * h, 0, Z + .10 + h * .9), .05, (.03, 0, 0), lados=5, tinta=tinta("fogo", "#ff8a2a"))
    garra("rabo", (-.06, 0, Z - .02), (-.46, 0, Z - .28), .11, (-.06, 0, .08), tinta=OURO)
    # cabo
    torno("cb", [(.13, .20), (.165, .48), (.14, .90)], 10, suave=2, tinta=COURO2); enrolar("fi", [.145, .178, .152], .24, .86, 5, .09, .035, lados=8, tinta=tinta("couro", "#c0452f")); torno("gl", [(.15, 0), (.20, .05), (.17, .12)], 10, pos=(0, 0, .86), tinta=OURO)
    torno("pm", [(.03, 0), (.15, .08), (.19, .20), (.13, .30)], 8, pos=(0, 0, -.06), facetado=True, tinta=OURO)
    for i, (x, r, c) in enumerate(((-.10, -24, .52), (.03, 4, .66), (.14, 26, .46))): q = folha(f"pe{i}", c, .16, .03, cair=.1, tinta=tinta("pena", "#d8482c", cor2="#ffc45a")); mover(q, rot=(78, 0, 0)); mover(q, rot=(0, r, 0), pos=(x * .6, -.02 * i, .0))
E_, D_ = dupla(N, asa, 1.05)
pares(N, 1.05, .56, (.25, 0, Z + .7), (.25, 0, Z + 2.8), (("Brasas", (.35, 0, Z + 1.2)),))
fecha(PASTA, "largo", [(1.25, 0, Z + .1, 1.7), (1.25, 0, Z + 1.3, 1.9)], clarao=.35, solto=[o.name for o in D_])
