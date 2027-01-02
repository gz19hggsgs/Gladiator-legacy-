"""Alabarda do Sol de Obsidiana: arma dos sacerdotes do templo do meio-dia."""
# IDEIA     o sol de pedra do templo caiu; o que ficou inteiro foi a cara dele, e os raios viraram laminas de vidro negro
# SILHUETA  meio sol com raios de obsidiana de um lado, leque de penas verdes do outro, ponta de lanca dentada
# CORES     60 pedra areia #c9a06a e obsidiana | 30 turquesa, penas verdes | 10 boca do sol acesa #ff9a3a
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("AlabardaObsidiana", "fantasia", 67); N = "AlabardaObsidiana"; Z = 5.35; FG = "#ffa33a"
OBS = tinta("gema", "#2b2340", fio="#7a6ab0", aceso=0, borda=.5); AR = tinta("pedra", "#cf9f63", rachaduras=.3); TQ = tinta("pintura", "#2fa9a0"); OUV = metal("#d99a3a", "#ffe2a0", "#8a5a1e"); VERM = tinta("pintura", "#b5402f")
tubo("has", [(0, 0, .35), (.03, 0, 2.6), (0, 0, Z + .3)], [.12, .125, .14], n=8, lados=9, ponta="reta", tinta=tinta("madeira", "#6d4330"))
for i, (z, c) in enumerate(((4.05, TQ), (4.20, OUV), (4.35, VERM), (4.50, OUV), (4.65, TQ))): aro(f"bd{i}", .135, .11, .035, lados=9, pos=(.01, 0, z), tinta=c)
# disco do sol com a cara
torno("dis", [(.02, -.17), (.52, -.17), (.60, -.10), (.60, .10), (.52, .17), (.02, .17)], 20, pos=(.16, 0, Z), rot=(90, 0, 0), bisel=.03, tinta=AR); mover(aro("dia", .60, .14, .05, lados=20, tinta=OUV), rot=(90, 0, 0), pos=(.16, 0, Z))
def cara():
    for a in range(0, 360, 30): q = graus(a, .47); placa(f"gl{a}", [(-.05, -.05, 1), (.05, -.05, 1), (.05, .05, 1), (-.05, .05, 1)], .05, bisel=.01, pos=(.16 + q.x, -.17, Z + q.y), rot=(0, -a, 0), tinta=TQ if a % 60 else VERM)
    organico("rs", [bola((.16, -.17, Z), (.33, .09, .34)), capsula((.16, -.26, Z + .13), (.16, -.27, Z - .02), .045, .065), par(bola((0, 0, 0), .001)) if False else capsula((.02, -.24, Z + .17), (.30, -.24, Z + .17), .045, .045), tirar(bola((.05, -.26, Z + .07), (.06, .05, .04)), cor="#2a1620"), tirar(bola((.27, -.26, Z + .07), (.06, .05, .04)), cor="#2a1620"), tirar(bola((.16, -.27, Z - .15), (.13, .07, .065)), cor="#3a1510")], mistura=.03, triangulos=560, tinta=AR)
    placa("lg", [(-.07, 0, 1), (.07, 0, 1), (.05, -.16), (0, -.20), (-.05, -.16)], .05, centro=False, suave=2, bisel=.012, pos=(.16, -.255, Z - .13), rot=(-10, 0, 0), tinta=acesa(FG), grupo=N + "Luz")
    for s in (1, -1): gema(f"oj{s}", .032, .03, 6, pos=(.16 + s * .11, -.235, Z + .07), tinta=acesa(FG), grupo=N + "Luz"); torno(f"br{s}", [(.03, 0), (.06, 0), (.06, .03), (.03, .03)], 10, pos=(.16 + s * .35, -.17, Z - .06), rot=(90, 0, 0), oco=True, bisel=.006, tinta=OUV)
verso(nova(cara))
# raios-lamina de vidro vulcanico so do lado do corte
for i, (a, c) in enumerate(((66, .70), (40, .92), (14, 1.12), (-12, 1.16), (-38, .98), (-64, .74))): q = placa(f"rai{i}", [(-.16, 0, 1), (.16, 0, 1), (.21, c * .34, 1), (.11, c * .62, 1), (.02, c, 1), (-.13, c * .66, 1), (-.20, c * .32, 1)], .22, centro=False, bisel=.05, fio=.10, tinta=OBS, angulo=20); mover(q, rot=(0, 90 - a, 0), pos=(.16 + math.cos(math.radians(a)) * .54, 0, Z + math.sin(math.radians(a)) * .54))
# ponta de lanca dentada
lamina("pta", 1.5, .62, .26, [(0, .30, .30), (.16, .62, .62), (.30, .40, .40), (.42, .54, .54), (.56, .34, .34), (.68, .42, .42), (1, .01, .01)], fio=.30, sulco=0, lapidar=1, pos=(0, 0, Z + .72), tinta=OBS); enrolar("amp", .15, Z + .58, Z + .86, 3, .08, .04, lados=8, tinta=tinta("corda", "#d9b46a"))
# leque de penas atras
for i, (a, c, cor, c2) in enumerate(((118, 1.0, "#1f7d55", "#7ee0a0"), (142, 1.24, "#23895c", "#8cecaa"), (166, 1.34, "#1f7d55", "#7ee0a0"), (190, 1.20, "#23895c", "#8cecaa"), (214, .96, "#1f7d55", "#7ee0a0"))): d = Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); q = placa(f"pn{i}", [(-.03, 0, 1), (.03, 0, 1), (.12, c * .45), (.14, c * .8), (0, c, 1), (-.14, c * .8), (-.12, c * .45)], .05 + .015 * (i % 2), centro=False, suave=2, bisel=.012, tinta=tinta("pena", cor, cor2=c2)); mover(q, rot=(0, 90 - a, 0), pos=(d * .22 + Vector((-.02, 0, Z)))[:]); gema(f"ol{i}", .075, .045, 8, pos=(d * (c * .78 + .22) + Vector((-.02, -.035, Z)))[:], tinta=tinta("gema", "#c0392b", aceso=.2))
placa("lqe", [(.06, .36, 1), (-.26, .30), (-.40, 0), (-.26, -.30), (.06, -.36, 1)], .24, centro=False, suave=3, bisel=.03, pos=(-.06, 0, Z), tinta=OUV); verso(placa("lqt", [(.0, .24, 1), (-.20, .20), (-.29, 0), (-.20, -.20), (.0, -.24, 1)], .05, centro=False, suave=3, bisel=.01, pos=(-.06, -.125, Z), tinta=TQ))
# franjas de contas, punhos e contrapeso de jade
for i, a in enumerate((215, 250, 290)):
    p = graus(a, .15, 4.0); tubo(f"fc{i}", [p[:], (p + graus(a, .05, -.28))[:], (p + graus(a, .03, -.52 - .08 * i))[:]], .018, n=4, lados=5, tinta=COURO2); torno(f"cc{i}", [(.01, -.06), (.055, 0), (.01, .06)], 6, pos=p + graus(a, .03, -.56 - .08 * i), tinta=TQ if i % 2 else VERM)
for n_, z0, z1 in (("p1", 2.95, 3.65), ("p2", 1.45, 2.1)): enrolar(n_, .135, z0, z1, 5, .13, .04, lados=8, tinta=tinta("couro", "#3d6f5c"))
torno("pt", [(.02, 0), (.15, .10), (.18, .26), (.12, .42)], 7, pos=(0, 0, 0), facetado=True, tinta=gem("#3fae8c", .1)); aro("pta", .145, .10, .04, lados=9, pos=(0, 0, .44), tinta=OUV)
pegada(N, 3.3); pegada(N, 1.78, "Esquerda"); rastro(N, (1.3, 0, Z - .9), (1.3, 0, Z + .9)); efeito(N, "Sol", (.16, -.3, Z - .1), (0, -1, 0)); pivo(N, (0, 0, 3.3)); pivo(N + "Luz", (0, 0, 3.3))
fecha(PASTA, "alto", [(0, 0, Z + .1, 3.0), (.16, 0, Z, 1.5)], clarao=.35, neons={N + "Luz": FG})
