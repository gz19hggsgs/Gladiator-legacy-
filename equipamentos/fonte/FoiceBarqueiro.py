"""Foice do Barqueiro: o remo de quem leva as almas."""
# IDEIA     Caronte trocou o remo por uma foice, mas usou o mesmo pau; a mao dele ainda nao soltou, e a lanterna guia as almas
# SILHUETA  lamina comprida em arco, pa de remo no fim do cabo, lanterna pendurada atras, mao de osso agarrada
# CORES     60 madeira molhada #4b4a4f | 30 ferro com ferrugem, cobre velho | 10 fogo de alma #66ffc2
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("FoiceBarqueiro", "fantasia", 43); N = "FoiceBarqueiro"; Z = 6.25; AL = "#66ffc2"
REMO = tinta("madeira", "#5b5656", veio=1.3, cor2="#34323a"); FE = metal("#5f6672", "#cfe8e0", "#3c4450"); COB = metal("#8d6a4a", "#d9b98a", "#46786a")
H = [(.0, 0, 1.20), (.07, 0, 2.3), (-.05, 0, 3.7), (.05, 0, 5.1), (0, 0, 6.55)]; RH = [.14, .135, .13, .13, .15]; tubo("remo", H, RH, n=18, lados=9, ponta="reta", tinta=REMO)
placa("pa", [(-.13, 1.42, 1), (-.30, 1.05), (-.36, .55), (-.30, .10), (-.14, .0, 1), (-.08, .16, 1), (.02, .02, 1), (.24, .04), (.35, .50), (.30, 1.05), (.13, 1.42, 1)], .15, centro=False, suave=3, bisel=.035, tinta=REMO); placa("paf", [(-.34, .46, 1), (.345, .46, 1), (.33, .62, 1), (-.345, .62, 1)], .20, centro=False, bisel=.02, tinta=COB); verso(rebites("par", [(x, -.10, .54) for x in (-.22, 0, .22)], .035, tinta=FE))
# lamina em arco: fio por dentro, dentes de ferrugem nas costas
c = [(.02, .26, 1), (.55, .46), (1.25, .46), (2.0, .16), (2.58, -.46), (2.86, -1.28, 1), (2.42, -.66), (1.86, -.18), (1.20, .02), (.56, .02), (.02, -.18, 1)]
L = placa("lam", c, .17, centro=False, suave=4, bisel=.025, fio=.17, fio_onde=lambda x, z: 1 if z < .46 - .11 * (x - .6) ** 2 - .10 and x > .35 else 0, lascas=3, pos=(0, 0, Z), tinta=FE)
placa("nerv", [(.20, .18, 1), (.58, .33), (1.22, .33), (1.90, .07), (2.38, -.42, 1), (1.84, -.02), (1.20, .22), (.58, .22)], .205, centro=False, suave=3, bisel=.012, pos=(0, 0, Z), tinta=COB)
for i, (x, z, a) in enumerate(((.72, .47, 8), (1.18, .46, -4), (1.62, .33, -20))): garra(f"de{i}", (x, 0, Z + z - .03), (x - .05, 0, Z + z + .26), .07, (.03, 0, 0), lados=5, tinta=FE)
# encaixe: faixa de ferro com a cara de um barqueiro (moeda nos olhos)
caixa("olh", (.42, .44, .62), (0, 0, Z - .28), bisel=.07, tinta=COB); torno("cap", [(.20, 0), (.26, .05), (.16, .20), (.03, .36)], 8, pos=(0, 0, Z + .30), tinta=FE); verso(organico("cav", [bola((0, -.20, Z + .10), (.17, .13, .17)), bola((0, -.24, Z - .08), (.11, .09, .09)), par(tirar(bola((.07, -.32, Z + .09), .045), cor="#16241f")), tirar(bola((0, -.34, Z - .01), (.022, .04, .035)), cor="#16241f")], mistura=.025, triangulos=360, tinta=OSSO))
for s in (1, -1): verso(torno(f"mo{s}", [(.005, 0), (.05, 0), (.05, .02), (.005, .02)], 8, pos=(s * .07, -.305, Z + .09), rot=(90, 0, 0), bisel=.005, tinta=OURO))
# lanterna das almas
G = [(-.12, 0, Z + .18), (-.55, 0, Z + .30), (-.86, 0, Z + .12), (-.84, 0, Z - .08)]; tubo("gan", G, [.07, .055, .045, .03], n=10, lados=6, tinta=FE); X = -.84; W = Z - 1.02
argola("la0", .07, .02, pos=(X, 0, Z - .13), lados=8, sec=5, tinta=FE); torno("la1", [(.02, .0), (.13, .03), (.27, -.14), (.25, -.19), (.02, -.17)][::-1], 6, pos=(X, 0, Z - .20), facetado=True, tinta=COB); torno("la2", [(.02, 0), (.20, 0), (.25, .08), (.02, .10)], 6, pos=(X, 0, W), facetado=True, tinta=COB)
for k in range(6): p = graus(60 * k + 30, .20, W + .07); q = graus(60 * k + 30, .215, Z - .36); tubo(f"lg{k}", [(p + Vector((X, 0, 0)))[:], ((p + q) / 2 + graus(60 * k + 30, .05) + Vector((X, 0, 0)))[:], (q + Vector((X, 0, 0)))[:]], .018, n=4, lados=4, ponta="reta", tinta=FE)
chama("alma", .46, .13, 4, pos=(X, 0, W + .08), tinta=acesa(AL), grupo=N + "Luz")
# a mao que nao soltou
M = Vector((-.0, 0, 4.62))
organico("pal", [capsula(M + Vector((-.20, -.05, -.16)), M + Vector((-.20, -.05, .16)), .07, .07), capsula(M + Vector((-.22, -.03, -.20)), M + Vector((-.36, .02, -.62)), .065, .045)], mistura=.03, triangulos=160, tinta=OSSO); tubo("ant", [(M + Vector((-.36, .02, -.58)))[:], (M + Vector((-.44, .05, -.98)))[:]], [.055, .075], n=2, lados=6, ponta="reta", tinta=OSSO)
for i in range(4): z = -.15 + .10 * i; tubo(f"dd{i}", [(M + Vector((-.20, -.08, z)))[:], (M + Vector((-.05, -.20, z + .02)))[:], (M + Vector((.12, -.16, z + .03)))[:], (M + Vector((.19, -.02, z + .02)))[:], (M + Vector((.12, .13, z)))[:]], [.045, .042, .045, .036, .02], n=8, lados=5, ponta="fina", tinta=OSSO)
faixa("trapo", [(M + Vector((-.44, .0, -.86)))[:], (M + Vector((-.58, .02, -1.10)))[:], (M + Vector((-.50, .05, -1.40)))[:], (M + Vector((-.66, .04, -1.66)))[:]], .20, .03, lado=(.2, 1, 0), tinta=tinta("tecido", "#3d4a55"))
# moedas de travessia penduradas e cordas
for i, z in enumerate((3.05, 3.17, 3.29)): argola(f"cd{i}", .155, .05, pos=(0, 0, z), rot=(90, 0, 0), lados=10, sec=5, tinta=tinta("corda", "#8b8168"))
corda("fm", [(.14, -.08, 3.05), (.26, -.14, 2.80), (.25, -.14, 2.58)], .022, tinta=tinta("corda", "#8b8168"))
for i, (x, z, g) in enumerate(((.25, 2.52, 10), (.27, 2.34, -24), (.23, 2.17, 30))): moeda(f"obo{i}", .11, .045, "caveira" if i == 1 else None, 10, pos=(x, -.14, z), rot=(0, 0, g), tinta=OURO)
pegada(N, 3.55); pegada(N, 2.35, "Esquerda"); rastro(N, (.9, 0, Z + .05), (2.85, 0, Z - 1.25)); efeito(N, "Alma", (X, 0, W + .25)); pivo(N, (0, 0, 3.55)); pivo(N + "Luz", (X, 0, Z - .1))
fecha(PASTA, "alto", [(.2, 0, Z - .35, 3.0), (-.1, 0, 4.0, 2.6)], clarao=.5, neons={N + "Luz": AL}, solto=("alma",))
