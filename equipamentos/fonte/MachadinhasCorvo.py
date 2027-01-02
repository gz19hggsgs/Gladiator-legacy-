"""Machadinhas dos Corvos Gêmeos: um corvo lembra, o outro esquece."""
# IDEIA     dois corvos de ferro de Ravenwood pousaram nos cabos e abriram a asa; a asa e a lamina, o bico e o espigao
# SILHUETA  lamina barbada com a borda de baixo recortada em penas, bico curvo atras, penas pretas penduradas
# CORES     60 aco negro azulado #474a63 | 30 freixo claro, couro | 10 olho violeta aceso
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MachadinhasCorvo", "fantasia", 29); N = "MachadinhasCorvo"; Z = 2.40
NEGRO = metal("#454862", "#cdd6f2", "#2f3148"); PENA_ = tinta("pena", "#33344a", cor2="#7a7fb0"); BICO = metal("#8b8ea0", "#f2f5ff"); FREIXO = tinta("madeira", "#b08a5e")
def machadinha():
    tubo("h", [(0, 0, .05), (.06, 0, .7), (-.05, 0, 1.6), (.02, 0, 2.66)], [.12, .105, .105, .13], n=10, lados=8, ponta="reta", tinta=FREIXO)
    placa("asa", [(.02, .26, 1), (.42, .34), (.86, .60, 1), (1.10, .16), (1.12, -.36), (.96, -1.02, 1), (.86, -.66, 1), (.80, -.90, 1), (.68, -.52, 1), (.58, -.70, 1), (.48, -.36, 1), (.36, -.48, 1), (.28, -.22), (.02, -.22, 1)], .20, centro=False, suave=2, bisel=.025, fio=.22, fio_onde=lambda x, z: (x - .80) / .12, pos=(0, 0, Z), tinta=NEGRO)
    for i, (x, c, a) in enumerate(((.22, .42, 172), (.44, .60, 166), (.66, .80, 162))): placa(f"pe{i}", [(-.08, 0, 1), (.08, 0, 1), (.11, c * .6), (.0, c, 1), (-.10, c * .6)], .245, centro=False, suave=2, bisel=.02, pos=(x, 0, Z + .20 + .05 * i), rot=(0, a, 0), tinta=metal("#5a5f80", "#dfe6ff"))
    organico("cab", [bola((-.10, 0, Z + .08), (.27, .21, .24)), capsula((.0, 0, Z), (.22, 0, Z - .04), .19, .14), capsula((0, 0, Z - .1), (0, 0, Z - .46), .18, .14), par(bola((0, 0, 0), .001)) if False else bola((-.22, 0, Z + .14), (.16, .15, .13))], mistura=.06, triangulos=420, tinta=PENA_)
    tubo("bic", [(-.28, 0, Z + .10), (-.52, 0, Z + .08), (-.72, 0, Z - .04), (-.80, 0, Z - .24)], [.125, .105, .07, .012], n=9, lados=7, achatar=.8, ponta="fina", tinta=BICO); garra("bib", (-.30, 0, Z + .0), (-.60, 0, Z - .12), .07, (0, 0, -.02), lados=6, tinta=BICO)
    for s in (1, -1): gema(f"ol{s}", .055, .045, 6, pos=(-.24, -s * .165, Z + .15), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#b78bff", .95)); garra(f"sb{s}", (-.36, -s * .12, Z + .19), (-.06, -s * .17, Z + .27), .035, (0, -s * .02, .03), lados=5, tinta=NEGRO)
    for i, (x, h, a) in enumerate(((-.14, .30, -50), (-.04, .36, -24), (.06, .30, 4))): garra(f"cr{i}", (x, 0, Z + .24), (x + math.sin(math.radians(a)) * -h * .2 + .22, 0, Z + .24 + h * .75), .05, (-.03, 0, 0), lados=5, tinta=PENA_)
    caixa("olh", (.30, .34, .16), (0, 0, Z - .56), bisel=.04, tinta=BRONZE); verso(rebites("rb", [(0, -.17, Z - .48)], .045, tinta=OURO))
    corda("fio", [(.10, -.08, Z - .58), (.16, -.14, Z - .80), (.15, -.14, Z - .94)], .022, tinta=COURO2)
    for i, (r, c, x) in enumerate(((-12, .52, .12), (10, .44, .20))): q = folha(f"pn{i}", c, .15, .025, cair=.12, tinta=PENA_); mover(q, rot=(82, 0, 0)); mover(q, rot=(0, r, 0), pos=(x, -.15, Z - .90))
    enrolar("co", [.125, .14, .125], .24, .96, 5, .13, .04, lados=8, tinta=tinta("couro", "#4c3f58")); aro("a1", .13, .08, .04, lados=8, pos=(.045, 0, 1.03), tinta=BRONZE)
    organico("gar", [bola((0, 0, .04), (.15, .15, .12)), *[capsula(graus(a, .08, .03), graus(a, .17, -.10), .045, .02) for a in (30, 150, 270)]], mistura=.03, triangulos=170, tinta=BICO); cristal("bra", .30, .075, 5, pos=(0, 0, 0), rot=(0, 180, 0), tinta=tinta("cristal", "#9a6bff", aceso=.6))
E_, D_ = dupla(N, machadinha, 1.15)
for o in D_:
    if o.name.startswith(("ol1", "ol-1")): repintar(o, tinta("gema", "#dfe6f2", aceso=.2))          # o corvo que esquece tem o olho branco
pares(N, 1.15, .58, (.9, 0, Z - .9), (.85, 0, Z + .55), (("Olho", (-.24, 0, Z + .15)), ("Pena", (.62, 0, Z - .45))))
fecha(PASTA, "largo", [(1.3, 0, Z - .1, 2.3), (1.1, 0, .4, 1.4)], clarao=.3, solto=[o.name for o in D_])
