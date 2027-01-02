"""Lança da Tempestade: aponta sozinha para a nuvem mais proxima."""
# IDEIA     um raio caiu no cata-vento de uma torre e ficou preso; fizeram dele a ponta da lanca, e as nuvens vieram junto
# SILHUETA  ponta aberta em dois raios de bronze, colar de nuvens, flecha de cata-vento atravessada, fitas ao vento
# CORES     60 aco azul #7c8fc4 | 30 bronze, madeira azulada, fitas azuis | 10 raio aceso #9fd4ff
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("LancaTempestade", "fantasia", 53); N = "LancaTempestade"; Z = 5.55; R_ = "#9fdcff"
NUV = tinta("pintura", "#dfe5f4"); ACZ = metal("#6c80ba", "#f0f7ff", "#36437a"); FITA = tinta("tecido", "#3f78c4")
H = [(0, 0, .35), (.05, 0, 1.8), (-.04, 0, 3.5), (0, 0, Z)]; tubo("has", H, [.11, .125, .12, .14], n=14, lados=9, ponta="reta", tinta=tinta("madeira", "#4a4f74", cor2="#2f3352"))
lamina("lam", 1.95, .92, .24, [(0, .26, .26), (.10, .30, .30), (.20, .78, .78), (.34, .44, .44), (.60, .52, .52), (1, .01, .01)], fio=.30, sulco=.34, sulco_ate=.8, pos=(0, 0, Z + .12), tinta=ACZ)
placa("raio", "raio", .27, tam=(.34, None), bisel=.02, pos=(.0, 0, Z + .92), tinta=acesa(R_), grupo=N + "Luz")
for s in (1, -1):                       # dois raios de bronze que abrem a ponta
    q = placa(f"rb{s}", "raio", .17, tam=(.58, None), bisel=.03, tinta=BRONZE)
    if s < 0: q = espelhar(q, "x"); bpy.data.objects.remove(next(o for o in pecas() if o.name == "rb-1"), do_unlink=True)
    mover(q, rot=(0, s * 20, 0), pos=(s * .50, 0, Z + .46))
# colar de nuvens e granizo
organico("nuv", [bola(graus(a, r, Z + z), t) for a, r, z, t in ((0, .24, .02, .20), (55, .22, -.08, .17), (110, .22, .04, .19), (170, .26, -.02, .21), (230, .22, .05, .17), (290, .24, -.06, .19), (20, .12, .16, .15), (200, .12, .17, .15), (10, .14, -.2, .15), (190, .16, -.2, .15))], mistura=.05, triangulos=620, tinta=NUV)
for i, (a, z, h) in enumerate(((-60, -.24, .26), (-110, -.24, .20), (70, -.28, .24), (150, -.26, .18))): p = graus(a, .20, Z + z); q = cristal(f"gr{i}", h, .05, 5, tinta=tinta("cristal", R_, aceso=.35)); apontar(q, p, p + graus(a, .12, -1))
# flecha de cata-vento logo abaixo
W = Z - .62; tubo("cv", [(-.62, 0, W), (.62, 0, W)], .035, n=2, lados=6, ponta="reta", tinta=BRONZE); placa("cvp", [(0, .15, 1), (.26, 0, 1), (0, -.15, 1), (.05, 0, 1)], .07, centro=False, bisel=.015, pos=(.60, 0, W), tinta=BRONZE); placa("cvr", [(0, .0, 1), (-.10, .17, 1), (-.36, .17, 1), (-.26, 0, 1), (-.36, -.17, 1), (-.10, -.17, 1)], .05, centro=False, bisel=.012, pos=(-.44, 0, W), tinta=BRONZE)
torno("cvc", [(.13, 0), (.20, .06), (.20, .16), (.13, .22)], 10, pos=(0, 0, W - .11), tinta=BRONZE); verso(gema("cvg", .085, .07, 8, pos=(0, -.20, W), tinta=gem(R_, .7)))
# fitas que o vento segura sempre para o mesmo lado
for i, (y, c, z) in enumerate(((-.08, 1.5, 0), (.07, 1.15, -.06), (-.02, .85, -.10))): faixa(f"ft{i}", [(-.10, y, W - .20 + z), (-.34, y * 2.4, W - .26 + z), (-.52 - c * .1, y * .6, W - .55), (-.44 - c * .16, y * 3, W - .55 - c * .42), (-.66 - c * .2, y, W - .55 - c * .80)], .16 - .02 * i, .03, lado=(.35, 1, .2), tinta=FITA if i != 1 else tinta("tecido", "#e7ecf7"))
aro("fa", .145, .12, .05, lados=10, pos=(0, 0, W - .22), tinta=BRONZE)
# punhos e contrapeso em gota de chuva
for n_, z0, z1 in (("p1", 3.05, 3.85), ("p2", 1.75, 2.45)): enrolar(n_, .135, z0, z1, 5, .14, .04, lados=8, tinta=tinta("couro", "#3a5f96")); aro(n_ + "a", .14, .07, .045, lados=10, pos=(.0, 0, z1 + .06), tinta=BRONZE); aro(n_ + "b", .14, .07, .045, lados=10, pos=(0, 0, z0 - .05), tinta=BRONZE)
torno("bot", [(.11, .46), (.19, .40), (.15, .24), (.02, -.12)][::-1], 8, pos=(0, 0, .12), facetado=True, tinta=BRONZE); raio2 = [placa(f"br{s}", "raio", .05, tam=(.16, None), bisel=.01, pos=(s * .0, 0, 2.78 + s * .0), tinta=BRONZE, grupo=N) for s in ()]
pegada(N, 3.45); pegada(N, 2.1, "Esquerda"); rastro(N, (0, 0, Z + .3), (0, 0, Z + 2.05)); efeito(N, "Raio", (0, 0, Z + 1.0)); efeito(N, "Nuvem", (0, 0, Z)); pivo(N, (0, 0, 3.45)); pivo(N + "Luz", (0, 0, 3.45))
fecha(PASTA, "alto", [(0, 0, Z + .6, 2.5), (-.25, 0, W - .5, 2.2)], clarao=.35, neons={N + "Luz": R_})
