"""Lábris do Minotauro: par de machados de duas laminas."""
# IDEIA     o labirinto ficou gravado no bronze; o minotauro ainda olha do meio de cada machado, com a argola no focinho
# SILHUETA  quatro meias-luas de bronze, chifres de touro subindo do centro
# CORES     60 bronze #b57f48 | 30 azinhavre #4f9a8a, couro vermelho | 10 ouro do labirinto
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("LabrisMinotauro", "fantasia", 31); N = "LabrisMinotauro"; Z = 2.55
BRZ = metal("#b97c42", "#ffd894", "#3f8f80"); TOURO = tinta("pele", "#5b3a34", manchas=[mancha((0, -.34, Z - .24), .17, "#a97c6a")])
def labris():
    tubo("h", [(0, 0, .06), (0, 0, 1.4), (0, 0, Z + .36)], [.12, .11, .135], n=5, lados=9, ponta="reta", tinta=tinta("madeira", "#5c3b30"))
    for s in (1, -1):
        c = [(.06, .22, 1), (.40, .30), (.78, .82, 1), (1.06, .44), (1.13, 0), (1.06, -.44), (.78, -.82, 1), (.40, -.30), (.06, -.22, 1)]; c = c if s > 0 else [(-q[0], *q[1:]) for q in c][::-1]
        placa(f"la{s}", c, .24, centro=False, suave=3, bisel=.03, fio=.16, fio_onde=lambda x, z: (abs(x) - .74) / .10, pos=(0, 0, Z), tinta=BRZ); m = [(.14, .13, 1), (.42, .20), (.72, .50, 1), (.88, .24), (.90, 0), (.88, -.24), (.72, -.50, 1), (.42, -.20), (.14, -.13, 1)]; m = m if s > 0 else [(-q[0], *q[1:]) for q in m][::-1]
        placa(f"az{s}", m, .262, centro=False, suave=2, bisel=.012, pos=(0, 0, Z), tinta=tinta("pintura", "#3f8f80"))
        g = [(.34, -.11), (.34, .11), (.68, .34), (.82, .20), (.82, -.20), (.68, -.34), (.47, -.14), (.47, .08), (.66, .16), (.70, 0), (.62, -.10)]; verso(placa(f"lab{s}", traco([(s * x, z) for x, z in g], .045, n=15), .04, centro=False, bisel=.006, pos=(0, -.135, Z), tinta=OURO))
    def cara():
        organico("tou", [bola((0, -.12, Z + .08), (.25, .18, .21)), capsula((0, -.20, Z + .02), (0, -.30, Z - .20), .17, .13), par(bola((.10, -.22, Z + .10), (.09, .07, .06))), par(tirar(bola((.055, -.43, Z - .22), .032), cor="#2a1512"))], mistura=.05, triangulos=420, tinta=TOURO)
        for s in (1, -1): gema(f"ol{s}", .038, .03, 6, pos=(s * .115, -.295, Z + .05), rot=(0, 0, s * 25), tinta=gem("#ffd25a", .8)); garra(f"ore{s}", (s * .20, -.12, Z + .08), (s * .44, -.16, Z - .01), .065, (0, 0, .04), lados=5, tinta=TOURO)
        argola("arg", .075, .022, pos=(0, -.44, Z - .30), lados=10, sec=5, tinta=OURO); placa("tes", [(0, -.14, 1), (.10, .06), (0, .16, 1), (-.10, .06)], .05, centro=False, bisel=.012, pos=(0, -.285, Z + .20), rot=(-24, 0, 0), tinta=OURO)
    verso(nova(cara))
    for s in (1, -1): tubo(f"chi{s}", [(s * .14, 0, Z + .20), (s * .40, 0, Z + .30), (s * .52, 0, Z + .58), (s * .38, 0, Z + .98)], [.105, .095, .07, .012], n=10, lados=7, aneis=3, fundo_anel=.12, ponta="fina", tinta=tinta("osso", "#f0e2c2", cor2="#5c3b30"))
    torno("col", [(.15, 0), (.24, .06), (.22, .22), (.16, .30)], 9, pos=(0, 0, Z - .58), tinta=BRZ); torno("top", [(.15, 0), (.17, .08), (.02, .30)], 8, pos=(0, 0, Z + .24), facetado=True, tinta=BRZ)
    enrolar("co", [.13, .145, .13], .28, 1.06, 4, .14, .04, lados=8, tinta=tinta("couro", "#a63b30")); aro("a1", .135, .09, .045, lados=9, pos=(0, 0, 1.14), tinta=OURO); aro("a2", .135, .09, .045, lados=9, pos=(0, 0, .22), tinta=OURO)
    torno("pm", [(.05, 0), (.17, .05), (.19, .16), (.13, .24)], 8, pos=(0, 0, -.08), facetado=True, tinta=BRZ)
    for i, (z, a) in enumerate(((1.34, 200), (1.34, 250))): p = graus(a, .09, z); faixa(f"fi{i}", [p[:], (p + graus(a, .10, -.14))[:], (p + graus(a, .08, -.40))[:], (p + graus(a + 30, .14, -.58))[:]], .08, .025, lado=graus(a + 90)[:], tinta=VERMELHO)
    aro("a3", .135, .05, .05, lados=9, pos=(0, 0, 1.34), tinta=VERMELHO)
E_, D_ = dupla(N, labris, 1.35)
pares(N, 1.35, .66, (1.05, 0, Z - .5), (1.05, 0, Z + .5), (("Touro", (0, -.3, Z)),))
fecha(PASTA, "largo", [(1.35, 0, Z, 2.5), (1.35, 0, .6, 1.6)], clarao=.2, solto=[o.name for o in D_])
