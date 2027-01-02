"""Alabarda da Guarda Real de Valdora."""
# IDEIA     a alabarda da sentinela do portao: cerimonial na frente, gasta atras; a flamula conta os anos de vigia
# SILHUETA  lamina larga recortada em coroa, pua longa em cima, gancho de bico atras, flamula em rabo de andorinha
# CORES     60 aco claro | 30 azul real #2f5aa8, ouro | 10 vermelho rubi
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("AlabardaReal", "fantasia", 61); N = "AlabardaReal"; Z = 5.35
AZ = tinta("pintura", "#2c56a4"); PANO = tinta("tecido", "#2f5aa8"); ACL = metal("#a7b1c6", "#ffffff", "#5b6784"); AZT = tinta("tecido", "#efe7d6")
tubo("has", [(0, 0, .30), (0, 0, 2.8), (0, 0, Z + .2)], [.115, .12, .13], n=6, lados=8, ponta="reta", tinta=tinta("madeira", "#7a4f35"))
enrolar("esp", .118, 3.95, 4.95, 3, .15, .02, lados=8, tinta=AZ)
# machado: duas pontas, barriga e recorte de coroa junto ao olhal
L = placa("lam", [(.05, .34, 1), (.36, .30, 1), (.44, .50, 1), (.56, .32, 1), (.72, .46), (1.06, 1.02, 1), (1.34, .52), (1.44, -.04), (1.34, -.60), (1.06, -1.10, 1), (.72, -.50), (.56, -.36, 1), (.44, -.54, 1), (.36, -.34, 1), (.05, -.38, 1)], .20, centro=False, suave=3, bisel=.03, fio=.20, fio_onde=lambda x, z: (x - .98) / .15, pos=(0, 0, Z), tinta=ACL)
verso(placa("bra", "escudo", .06, tam=(.50, None), bisel=.02, pos=(.72, -.11, Z - .02), tinta=OURO)); verso(placa("bra2", "escudo", .08, tam=(.40, None), bisel=.015, pos=(.72, -.12, Z - .02), tinta=AZ)); verso(placa("cor", "coroa", .05, tam=(.24, None), bisel=.01, pos=(.72, -.165, Z + .03), tinta=OURO))
verso(rebites("rl", [(.20, -.10, Z + .22), (.20, -.10, Z - .24), (1.02, -.10, Z + .58), (1.02, -.10, Z - .66)], .045, tinta=OURO))
# pua, gancho e olhal
lamina("pua", 1.72, .46, .22, [(0, .30, .30), (.12, .48, .48), (.24, .30, .30), (1, .01, .01)], fio=.34, sulco=.2, pos=(0, 0, Z + .55), tinta=ACL); torno("col", [(.15, 0), (.23, .05), (.20, .16), (.24, .22), (.14, .30)], 8, pos=(0, 0, Z + .36), tinta=OURO)
placa("gan", [(-.04, .20, 1), (-.44, .26), (-.92, .04), (-1.16, -.44, 1), (-.84, -.20), (-.46, -.06), (-.04, -.20, 1)], .17, centro=False, suave=4, bisel=.03, fio=.10, pos=(0, 0, Z), tinta=ACL); aro("ga", .24, .10, .05, lados=8, pos=(-.30, 0, Z + .06), rot=(0, 86, 0), tinta=OURO)
caixa("olh", (.36, .38, .86), (0, 0, Z - .44), bisel=.06, tinta=OURO); verso(placa("ole", [(0, -.30, 1), (.11, -.14), (.11, .14), (0, .30, 1), (-.11, .14), (-.11, -.14)], .05, centro=False, suave=2, bisel=.015, pos=(0, -.19, Z), tinta=AZ)); verso(gema("rb", .09, .08, 8, pos=(0, -.22, Z), tinta=gem("#e0304a", .45)))
for s in (1, -1): verso(faixa(f"lg{s}", [(s * .12, -.14, Z - .42), (s * .12, -.145, Z - .95), (s * .10, -.14, Z - 1.26)], .06, .035, lado=(1, 0, 0), tinta=ACL))
aro("lga", .15, .10, .045, lados=8, pos=(0, 0, Z - 1.28), tinta=OURO)
# flamula presa por vara curta, com leao-sol simplificado e remendos
V = Z - .74; tubo("var", [(0, 0, V), (-.98, 0, V + .06)], .03, n=2, lados=6, ponta="reta", tinta=OURO); torno("vap", [(.01, -.06), (.05, 0), (.01, .06)], 6, pos=(-1.0, 0, V + .06), rot=(0, 90, 0), tinta=OURO)
def pano(u, v): x = -.16 - .76 * u; return (x + .05 * math.sin(v * 4) * v, .07 * math.sin(u * 6 + v * 4.5) * (.3 + v), V + .03 * u - v * (1.10 + .34 * abs(u - .5) * 2))
chapa("fla", pano, 9, 6, .035, tinta=tinta("tecido", "#2f5aa8", fio="#f0c04a")); sol = placa("sol", "estrela", .10, tam=(.38, None), bisel=.01, pos=(-.55, -.045, V - .46), tinta=OURO)
for i in range(3): placa(f"ano{i}", [(-.15, -.022, 1), (.15, -.022, 1), (.15, .022, 1), (-.15, .022, 1)], .10, bisel=.006, pos=(-.55, -.038 + .020 * i, V - .76 - .09 * i), rot=(0, 2 * i - 2, 0), tinta=AZT)
# punhos e conteira
for n_, z0, z1 in (("p1", 2.95, 3.72), ("p2", 1.45, 2.15)): enrolar(n_, .13, z0, z1, 5, .15, .04, lados=8, tinta=tinta("couro", "#8a2f35")); aro(n_ + "a", .135, .08, .045, lados=8, pos=(0, 0, z1 + .06), tinta=OURO); aro(n_ + "b", .135, .08, .045, lados=8, pos=(0, 0, z0 - .05), tinta=OURO)
torno("pt", [(.02, 0), (.12, .16), (.16, .30), (.13, .42)], 8, pos=(0, 0, 0), tinta=OURO)
pegada(N, 3.35); pegada(N, 1.8, "Esquerda"); rastro(N, (1.1, 0, Z - 1.0), (1.1, 0, Z + 1.0)); efeito(N, "Rubi", (0, -.28, Z), (0, -1, 0)); pivo(N, (0, 0, 3.35))
fecha(PASTA, "alto", [(.15, 0, Z + .1, 2.9), (-.5, 0, V - .55, 1.9)], clarao=.2)
