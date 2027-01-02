"""Calças do Arenário: areia em todo bolso."""
# IDEIA     a calca de quem limpava a arena; virou gladiador sem trocar de roupa e so acrescentou uma placa na perna que mais apanha
# SILHUETA  saiote vermelho com ponta dourada na frente, coxa esquerda blindada, punhal romano na coxa direita
# CORES     60 tecido areia #d8bf94 | 30 vermelho, couro | 10 bronze
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("CalcasArenario", "fantasia", 181); N = "CalcasArenario"; L, LE, LD = N + "_LowerTorso", N + "_LeftUpperLeg", N + "_RightUpperLeg"
AR = tinta("tecido", "#dcc59b"); AR2 = tinta("tecido", "#c7ab7c"); VM = tinta("tecido", "#b23a34", fio="#f0c060"); COU = tinta("couro", "#7d4a30"); BR = tinta("ouro", "#c9863c")
# cintura enrolada e no do lado
for i, (z, h, e) in enumerate(((2.28, .11, .545), (2.42, .10, .555), (2.54, .08, .54))): manga(f"ci{i}", "LowerTorso", [(z - h, 1.0 + .0 * i, 1.0, e - .03, e - .03), (z, 1.005, 1.005, e + .02, e + .02), (z + h * .8, 1.0, 1.0, e - .03, e - .03)], r=.12, ri=.12, bisel=.015, tinta=VM if i != 1 else tinta("tecido", "#8e2b2b"))
organico("no", [bola((.62, -.62, 2.42), (.13, .09, .12)), capsula((.62, -.62, 2.40), (.74, -.64, 2.12), .07, .06), capsula((.60, -.62, 2.40), (.50, -.64, 2.08), .07, .05)], mistura=.03, triangulos=170, tinta=VM, grupo=L)
# saiote: pano da frente com sol bordado e pano de tras
for s, c in ((-1, .86), (1, .72)):
    chapa(f"sa{s}", lambda u, v, s=s, c=c: ((2 * u - 1) * (.46 + .07 * v), s * (.565 + .05 * v + .035 * math.sin(u * 9 + 1) * v), 2.26 - v * (c - .22 * abs(2 * u - 1))), 8, 4, .05, tinta=VM, grupo=L)
placa("bd", [(r * math.sin(math.radians(22.5 * k)), r * math.cos(math.radians(22.5 * k)), 1) for k in range(16) for r in [(.17 if k % 2 == 0 else .10)]], .04, centro=False, bisel=.008, pos=(0, -.64, 1.86), rot=(-3, 0, 0), tinta=OURO, grupo=L); torno("bdp", [(.01, -.16), (.05, -.08), (.05, .0), (.02, .06)], 7, pos=(0, -.625, 1.40), tinta=OURO, grupo=L)
# pernas: tecido fofo com amarras
def perna():
    manga("pe", "LeftUpperLeg", [(1.06, .495, .53, .52, .52), (1.20, .50, .57, .56, .57), (1.55, .50, .60, .585, .60), (1.95, .50, .585, .575, .585), (2.36, .495, .525, .515, .52)], r=.18, ri=.05, bisel=.02, tinta=AR, grupo=LE)
    for i, z in enumerate((1.16, 1.27)): manga(f"at{i}", "LeftUpperLeg", [(z - .035, .503, .595 + .0 * i, .585, .595), (z + .035, .503, .595, .585, .595)], r=.18, ri=.05, bisel=.012, tinta=COU, grupo=LE)
dois(perna); [mover(o, pos=(0, 0, .03)) for o in pecas() if o.name in ("at0_esp", "at1_esp")]
# coxa esquerda blindada: tres laminas de bronze
for i in range(3): z = 2.10 - .27 * i; em_arco(f"lm{i}", "LeftUpperLeg", -87, 40, z - .20, z + .14, .625 + .012 * i, .615 + .012 * i, .62, .06, n=7, abre=.045, bisel=.018, tinta=BR, grupo=LE); rebites(f"lr{i}", [(.498 + .66 + .01 * i, -.12, z + .02), (.498 + .30, -.645 - .012 * i, z + .02)], .04, normal=[(1, 0, 0), (0, -1, 0)], tinta=OURO, grupo=LE)
manga("lf", "LeftUpperLeg", [(1.38, .505, .615, .605, .615), (1.48, .505, .615, .605, .615)], r=.18, ri=.05, bisel=.015, tinta=COU, grupo=LE)
# coxa direita: punhal na bainha e saquinho de moedas
manga("cd", "RightUpperLeg", [(1.72, .61, .505, .60, .61), (1.84, .61, .505, .60, .61)], r=.05, ri=.18, bisel=.015, tinta=COU, grupo=LD)
q = [placa("ba", [(-.11, .0, 1), (.11, .0, 1), (.13, -.34), (.07, -.58), (0, -.72, 1), (-.07, -.58), (-.13, -.34)], .11, centro=False, suave=2, bisel=.025, tinta=COU, grupo=LD), placa("bb", [(-.14, .02, 1), (.14, .02, 1), (.14, -.10, 1), (-.14, -.10, 1)], .15, centro=False, bisel=.02, tinta=BR, grupo=LD), torno("bp", [(.055, .02), (.07, .18), (.055, .34)], 7, tinta=MADEIRA2, grupo=LD), caixa("bg", (.30, .12, .06), (0, 0, .03), bisel=.02, tinta=BR, grupo=LD), torno("bt", [(.03, 0), (.10, .04), (.03, .11)], 8, pos=(0, 0, .32), tinta=BR, grupo=LD)]; mover(q, rot=(0, 0, 90)); mover(q, rot=(10, 0, 0), pos=(-.498 - .67, -.10, 1.98))
organico("sq", [bola((-.498 - .30, .68, 1.72), (.15, .12, .16)), bola((-.498 - .30, .66, 1.90), (.08, .07, .05))], mistura=.05, triangulos=120, tinta=COURO2, grupo=LD); mover(moeda("mo", .07, .03, None, 9, tinta=OURO, grupo=LD), pos=(-.498 - .30, .81, 1.72))
veste(N, "LowerTorso", "LeftUpperLeg", "RightUpperLeg")
fecha(PASTA, "corpo", [(.1, 0, 1.9, 2.7), (-.3, 0, 1.8, 2.5, (-1, -.5, .1))], textura=1024, clarao=.05)
