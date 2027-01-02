"""Machado Crescente: forjado em Ironhold na noite em que a lua apareceu partida."""
# IDEIA     a lua rachou e o machado rachou junto; o ferreiro grampeou as duas metades com bronze e o luar ficou preso na fresta
# SILHUETA  meia-lua enorme quebrada em dois pedacos desalinhados, presa torta atras, dentes de lobo pendurados
# CORES     60 ferro #6f7488 | 30 bronze, couro, pelo claro | 10 luar na fresta
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MachadoCrescente", "fantasia", 19); N = "MachadoCrescente"; Z = 3.0
F_ = metal("#646b82", "#e6edfb", "#454a60"); PELO = tinta("pelo", "#d9c9ac", cor2="#fff6e2")
tubo("h", [(0, 0, .10), (.05, 0, 1.0), (-.04, 0, 2.1), (0, 0, 3.52)], [.13, .115, .12, .145], n=12, lados=9, ponta="reta", tinta=tinta("madeira", "#7c5638"))
cima = [(.06, .30, 1), (.48, .40), (.80, 1.10, 1), (1.26, .82), (1.46, .36), (1.50, .16, 1), (1.20, .05, 1), (1.02, .16, 1), (.74, .02, 1), (.06, .04, 1)]; baixo = [(.06, -.03, 1), (.74, -.06, 1), (1.04, .07, 1), (1.22, -.05, 1), (1.54, .05, 1), (1.52, -.22), (1.36, -.78), (.92, -1.28, 1), (.62, -.44), (.06, -.30, 1)]
placa("cima", cima, .26, centro=False, suave=4, bisel=.03, fio=.26, fio_onde=lambda x, z: (x - .86) / .2, miolo=.04, miolo_borda=.11, pos=(0, 0, Z + .05), rot=(0, -3, 0), tinta=F_)
placa("baixo", baixo, .26, centro=False, suave=4, bisel=.03, fio=.26, fio_onde=lambda x, z: (x - .86) / .2, miolo=.04, miolo_borda=.11, pos=(0, 0, Z - .03), rot=(0, 3, 0), tinta=F_)
placa("luar", [(.30, .10, 1), (.76, .08, 1), (1.02, .22, 1), (1.20, .10, 1), (1.46, .20, 1), (1.48, .05, 1), (1.22, -.06, 1), (1.04, .05, 1), (.74, -.08, 1), (.30, -.08, 1)], .15, centro=False, bisel=.015, pos=(0, 0, Z), tinta=acesa("#bfe9ff"), grupo=N + "Luz")
for i, (x, z, a) in enumerate(((.56, .01, 8), (.90, .06, -24), (1.16, .02, 20))): placa(f"gr{i}", [(-.045, -.17, 1), (.045, -.17, 1), (.045, .17, 1), (-.045, .17, 1)], .31, bisel=.02, pos=(x, 0, Z + z), rot=(0, a, 0), tinta=BRONZE); verso(rebites(f"gb{i}", [(x + math.sin(math.radians(a)) * s * .12, -.155, Z + z + s * .12) for s in (1, -1)], .032, tinta=OURO))
# olhal com nos entalhados, presa de ferro atras e espigao
caixa("olh", (.46, .46, .74), (0, 0, Z - .37), bisel=.08, afinar=(.92, .92), tinta=BRONZE); verso(placa("no", [(0, .24, 1), (.10, .08), (.15, 0, 1), (.10, -.08), (0, -.24, 1), (-.10, -.08), (-.15, 0, 1), (-.10, .08)], .05, centro=False, suave=2, miolo=.02, miolo_borda=.05, bisel=.012, pos=(0, -.235, Z), tinta=OURO))
garra("presa", (-.16, 0, Z + .06), (-.92, 0, Z - .34), .20, (-.08, 0, .24), n=8, lados=8, tinta=F_); aro("pan", .185, .10, .05, lados=10, pos=(-.30, 0, Z + .13), rot=(0, 78, 0), tinta=BRONZE); torno("top", [(.19, 0), (.24, .07), (.17, .15), (.13, .20), (.15, .26), (.02, .46)], 8, pos=(0, 0, Z + .35), tinta=F_)
# gola de pelo, tiras e dentes de lobo
g = aro("gola", .17, .26, .07, lados=12, pos=(0, 0, Z - .54), tinta=PELO); pelagem("pel", g, 20, para=(0, 0, -1), comp=.34, larg=.18, levantar=.20, tinta=PELO)
for i, (a, l) in enumerate(((200, .30), (235, .44), (160, .36))): p = graus(a, .13, Z - .64); q = graus(a, .30, Z - .66 - l); corda(f"ti{i}", [p[:], ((p + q) / 2 + graus(a, .05))[:], q[:]], .02, tinta=COURO2); garra(f"de{i}", q + Vector((0, 0, .07)), q + graus(a + 30, .05, -.24), .05, graus(a, .035), lados=6, tinta=OSSO)
# punho
enrolar("cou", [.14, .155, .14], .36, 1.28, 6, .15, .045, lados=8, tinta=COURO); aro("an1", .145, .10, .05, lados=10, pos=(.03, 0, 1.38), tinta=BRONZE); aro("an2", .145, .09, .05, lados=10, pos=(0, 0, .29), tinta=BRONZE)
torno("pm", [(.04, 0), (.18, .06), (.22, .18), (.15, .30)], 8, pos=(0, 0, -.08), facetado=True, tinta=F_); argola("al", .09, .028, pos=(0, 0, -.13), lados=10, sec=5, tinta=BRONZE)
pegada(N, .82); rastro(N, (.9, 0, Z - 1.1), (.8, 0, Z + 1.0)); efeito(N, "Fresta", (1.0, 0, Z + .05)); pivo(N, (0, 0, .82)); pivo(N + "Luz", (0, 0, .82))
fecha(PASTA, "alto", [(.35, 0, Z, 2.7), (0, 0, .7, 1.7)], clarao=.4, neons={N + "Luz": "#bfe9ff"})
