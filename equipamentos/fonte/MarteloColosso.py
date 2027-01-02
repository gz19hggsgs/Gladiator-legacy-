"""Martelo do Colosso: um pedaco do punho de uma estatua viva."""
# IDEIA     o Colosso perdeu a mao na Arena; prenderam o punho num mastro e ele continua quente por dentro
# SILHUETA  punho de pedra fechado, do tamanho do peito de um jogador, pulso quebrado com a brasa a mostra
# CORES     60 pedra lavanda #8b86a3 | 30 bronze, madeira escura | 10 brasa #ffb347
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MarteloColosso", "fantasia", 71); N = "MarteloColosso"; Z = 4.25; BR = "#ffae45"
PD = tinta("pedra", "#8d87a8", rachaduras=.35); PD2 = tinta("pedra", "#9c96b6", rachaduras=.2)
tubo("has", [(0, 0, .30), (.05, 0, 1.7), (-.04, 0, 2.9), (0, 0, Z + .62)], [.15, .145, .15, .18], n=12, lados=9, ponta="reta", tinta=MADEIRA2)
# palma e quatro dedos fechados virados para o impacto (+X)
M = caixa("pal", (1.36, 1.16, 1.28), (-.10, 0, Z - .64), bisel=.16, afinar=(.94, .92), lascas=3, tinta=PD)
for i, (y, t) in enumerate(((-.42, .0), (-.14, .05), (.14, .05), (.42, -.01))):
    caixa(f"d1{i}", (.52, .285, .46), (.74 + t, y, Z + .14), bisel=.09, afinar=(.86, .92), lascas=1, tinta=PD2 if i % 2 else PD); caixa(f"d2{i}", (.44, .275, .50), (.86 + t, y, Z - .38), bisel=.09, lascas=1, tinta=PD if i % 2 else PD2); caixa(f"d3{i}", (.44, .26, .26), (.66, y, Z - .64), bisel=.07, tinta=PD)
    torno(f"no{i}", [(.02, .12), (.10, .10), (.14, .02), (.15, 0)][::-1], 7, pos=(.80 + t, y, Z + .56), rot=(0, 24, 0), facetado=True, tinta=PD2)
# polegar atravessado na frente
organico("pol", [capsula((-.20, -.52, Z - .30), (.34, -.68, Z - .16), .21, .19), capsula((.34, -.68, Z - .16), (.84, -.60, Z - .02), .18, .15)], mistura=.06, triangulos=300, talhado=46, tinta=PD2)
# pulso quebrado com a brasa por dentro
placa("pul", [(-.50, -.34, 1), (-.20, -.52, 1), (.22, -.50, 1), (.50, -.24, 1), (.52, .20, 1), (.26, .50, 1), (-.16, .54, 1), (-.48, .30, 1)], .34, centro=False, bisel=.08, lascas=5, pos=(-.88, 0, Z), rot=(0, 0, 90), tinta=PD); placa("bra", [(-.34, -.22, 1), (-.10, -.36, 1), (.18, -.33, 1), (.35, -.14, 1), (.34, .16, 1), (.14, .34, 1), (-.14, .35, 1), (-.33, .18, 1)], .10, centro=False, bisel=.03, pos=(-1.04, 0, Z), rot=(0, 0, 90), tinta=tinta("lava", "#ff9a3a", largura=.2, escala=.5), grupo=N + "Luz")
for i, (y, z, l) in enumerate(((-.30, .30, .34), (.34, .22, .26), (.10, -.38, .36), (-.34, -.20, .22))): q = pedra(f"lc{i}", (.20, .22, l), cortes=8, quadrada=.2, bisel=.02, tinta=PD); apontar(q, (-.94, y, Z + z), (-1.5, y * 1.25, Z + z * 1.2))
# rachaduras acesas na palma
for v, L_ in (("frente", [[(-.62, Z + .46), (-.36, Z + .26), (-.18, Z + .34), (.10, Z + .16)], [(-.60, Z - .46), (-.42, Z - .30)]]), ("tras", [[(.62, Z + .30), (.34, Z + .14), (.18, Z - .10), (-.16, Z - .22)], [(.20, Z + .48), (.05, Z + .32), (-.20, Z + .36)]])):
    for i, q in enumerate(L_): rachadura(f"rx{v}{i}", M, q, .10, 2, cor="#2b2140", brilho=BR, lado=v, grupo_brilho=N + "Luz")
# cintas de bronze que seguram a mao no mastro
for s in (1, -1): caixa(f"ci{s}", (.24, 1.30, 1.44), (-.48 + .0 * s, 0, Z - .72), bisel=.05, tinta=BRONZE) if s > 0 else None
verso(rebites("rc", [(-.48, -.65, Z + z) for z in (-.48, -.16, .16, .48)], .06, tinta=OURO)); caixa("sob", (.62, .62, .34), (0, 0, Z - 1.0), bisel=.08, afinar=(1.2, 1.2), tinta=BRONZE); caixa("top", (.42, .42, .20), (-.02, 0, Z + .60), bisel=.06, tinta=BRONZE)
corrente("cor", [(-.48, -.68, Z - .50), (-.40, -.50, Z - .95), (-.18, -.26, Z - 1.28), (.0, -.20, Z - 1.44)], .22, .04, tinta=FERRO)
aro("an", .185, .12, .06, lados=9, pos=(0, 0, Z - 1.46), tinta=BRONZE)
for n_, z0, z1 in (("p1", 1.70, 2.45), ("p2", .52, 1.15)): enrolar(n_, .165, z0, z1, 5, .16, .05, lados=8, tinta=COURO)
torno("pm", [(.06, 0), (.24, .08), (.29, .24), (.20, .40)], 8, pos=(0, 0, 0), facetado=True, tinta=BRONZE); pedra("pmp", (.26, .26, .22), (0, 0, -.10), cortes=9, quadrada=.2, bisel=.03, tinta=PD)
pegada(N, 2.08); pegada(N, .84, "Esquerda"); rastro(N, (1.1, 0, Z - .5), (1.1, 0, Z + .6)); efeito(N, "Brasa", (-1.1, 0, Z), (-1, 0, .3)); pivo(N, (0, 0, 2.08)); pivo(N + "Luz", (0, 0, 2.08))
fecha(PASTA, "alto", [(0, 0, Z - .1, 2.7), (-.1, 0, Z - .1, 2.6, (-.9, -.8, .25))], clarao=.45, neons={N + "Luz": BR})
