"""Garras do Tigre Branco: presente do guardião do oeste."""
# IDEIA     o tigre branco das montanhas perdeu uma luta por educacao e deu as proprias garras ao vencedor
# SILHUETA  quatro laminas curvas saindo da mao, cara de tigre nas costas da mao, listras em relevo no antebraco
# CORES     60 laca branca #eef0f4 | 30 listras pretas, ouro | 10 jade nos olhos, cordao vermelho
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("GarrasTigre", "fantasia", 139); N = "GarrasTigre"
BR = tinta("pintura", "#eceef4"); PT = tinta("pintura", "#2b2836"); OU = tinta("ouro", "#e9b649"); LA = metal("#b4bfd6", "#ffffff", "#59627f"); VM = tinta("tecido", "#b52f35"); JD = gem("#5fe0a8", .7)
MAO, ANT = N + "_LeftHand", N + "_LeftLowerArm"; cx = 1.472
def lado():
    # manopla: luva de pano, chapa branca por fora e barra de ouro de onde saem as laminas
    manga("luv", "LeftHand", [(2.08, .44, .46, .48, .48), (2.14, .505, .54, .56, .56), (2.52, .505, .54, .56, .56)], r=.13, bisel=.02, tinta=VM)
    caixa("bar", (.30, 1.30, .22), (cx + .34, 0, 2.02), bisel=.05, tinta=OU, grupo=MAO)
    for s in (1, -1): torno(f"bt{s}", [(.10, 0), (.14, .05), (.05, .14)], 8, pos=(cx + .34, s * .65, 2.13), rot=(-90 * s, 0, 0), tinta=JD, grupo=MAO)
    for i, (y, c, e) in enumerate(((-.48, 1.34, .9), (-.16, 1.56, 1), (.16, 1.56, 1), (.48, 1.30, .88))):
        q = placa(f"la{i}", [(-.10, .06, 1), (-.13, -.40), (-.10, -.84), (.06, -1.24), (.30, -1.50, 1), (.17, -1.10), (.10, -.72), (.11, -.34), (.13, .06, 1)], .12, centro=False, suave=2, bisel=.03, fio=.07, tinta=LA, grupo=MAO); mover(q, esc=(e, 1, c / 1.5)); mover(q, rot=(0, 0, -8 * (y / .48)), pos=(cx + .36, y, 2.02)); aro(f"lb{i}", .13, .10, .05, lados=8, pos=(cx + .345, y, 1.90), tinta=OU, grupo=MAO)
    # cara do tigre nas costas da mao, olhando para fora
    X = cx + .56; Zc = 2.36
    organico("tig", [bola((X + .06, 0, Zc + .04), (.17, .40, .34)), capsula((X + .18, 0, Zc + .02), (X + .28, 0, Zc - .10), .11, .11), bola((X + .24, -.11, Zc - .17), (.10, .13, .10)), bola((X + .24, .11, Zc - .17), (.10, .13, .10)), capsula((X + .17, -.07, Zc + .17), (X + .19, -.28, Zc + .23), .055, .05), capsula((X + .17, .07, Zc + .17), (X + .19, .28, Zc + .23), .055, .05), tirar(bola((X + .22, -.17, Zc + .07), (.07, .085, .045)), cor="#241c2c"), tirar(bola((X + .22, .17, Zc + .07), (.07, .085, .045)), cor="#241c2c"), tirar(bola((X + .27, 0, Zc - .30), (.12, .15, .055)), cor="#6a1f2a")], mistura=.035, triangulos=420, tinta=tinta("pintura", "#f1f2f6"), grupo=MAO)
    placa("nar", [(-.07, .04, 1), (.07, .04, 1), (.02, -.05, 1), (-.02, -.05, 1)], .07, bisel=.015, pos=(X + .375, 0, Zc - .075), rot=(0, 0, 90), tinta=tinta("pintura", "#d8707c"), grupo=MAO)
    for s in (1, -1):
        gema(f"ol{s}", .05, .045, 7, (1.3, .8), pos=(X + .205, s * .17, Zc + .07), rot=(0, 0, 90), tinta=JD, grupo=MAO); garra(f"pr{s}", (X + .30, s * .12, Zc - .22), (X + .33, s * .11, Zc - .44), .04, lados=5, tinta=OSSO, grupo=MAO)
        q = placa(f"or{s}", [(-.13, 0, 1), (.13, 0, 1), (.12, .16), (0, .25), (-.12, .16)], .10, centro=False, suave=2, bisel=.025, miolo=.03, miolo_borda=.05, tinta=tinta("pintura", "#f1f2f6", miolo="#d8707c"), grupo=MAO); mover(q, rot=(0, 0, 90)); mover(q, rot=(-s * 30, 0, 0), pos=(X + .08, s * .27, Zc + .26))
        for i, (a, b, g) in enumerate((((.05, .38, .02), (.20, .24, -.02), .035), ((.06, .36, -.10), (.20, .24, -.10), .03), ((.10, .09, .33), (.17, .04, .20), .032))): garra(f"ls{s}{i}", (X + a[0], s * a[1], Zc + a[2]), (X + b[0], s * b[1], Zc + b[2]), g, (.05, 0, 0), lados=5, tinta=PT, grupo=MAO)
    placa("rei", [(-.015, .10, 1), (.015, .10, 1), (.015, .03, 1), (.06, .03, 1), (.06, 0, 1), (-.06, 0, 1), (-.06, .03, 1), (-.015, .03, 1)], .05, bisel=.004, pos=(X + .20, 0, Zc + .29), rot=(0, 0, 90), tinta=OU, grupo=MAO)
    # antebraco branco com listras em relevo, abas de ouro e cordao trancado atras
    manga("ab", "LeftLowerArm", [(2.60, .505, .58, .57, .57), (2.72, .51, .63, .62, .60), (3.20, .51, .67, .66, .62), (3.50, .51, .74, .72, .64)], r=.18, bisel=.03, tinta=BR)
    for i, (z, l) in enumerate(((2.66, .04), (3.46, .065))): manga(f"fr{i}", "LeftLowerArm", [(z - .05, .533, .61 + l + .08 * i, .60 + l + .07 * i, .60 + l), (z + .05, .533, .61 + l + .08 * i, .60 + l + .07 * i, .60 + l)], r=.18, bisel=.02, tinta=OU)
    for i, (z, w) in enumerate(((2.86, .30), (3.04, .40), (3.22, .34))):
        for s in (1, -1): garra(f"lx{i}{s}", (cx + .655 + .05 * (z - 2.9), s * .46, z + .06), (cx + .675 + .05 * (z - 2.9), s * (.46 - w), z - .04), .05, (.03, 0, -.03), lados=5, tinta=PT, grupo=ANT); garra(f"ly{i}{s}", (cx + .48, s * .63, z + .05), (cx + .48 - w * 1.2, s * .645, z - .04), .05, (0, s * .02, -.03), lados=5, tinta=PT, grupo=ANT)
    placa("cot", [(-.30, 0, 1), (.30, 0, 1), (.26, .22), (0, .46, 1), (-.26, .22)], .10, centro=False, suave=2, bisel=.025, miolo=.03, miolo_borda=.07, pos=(cx + .76, 0, 3.44), rot=(0, 0, 90), tinta=tinta("pintura", "#eceef4", fio="#e9b649", miolo="#b52f35"), grupo=ANT); gema("cog", .08, .06, 8, pos=(cx + .82, 0, 3.64), rot=(0, 0, 90), tinta=JD, grupo=ANT)
    for i in range(2): z = 2.98 + .0 * i; tubo(f"bc{i}", [(cx + .30, .60, 2.72), (cx + .34 + .12 * i, .74, 2.52), (cx + .26 + .16 * i, .76, 2.26 - .1 * i)], .025, n=6, lados=5, tinta=VM, grupo=ANT); torno(f"bo{i}", [(.03, -.34), (.08, -.30), (.05, -.02), (.03, 0)], 7, pos=(cx + .26 + .16 * i, .76, 2.28 - .1 * i), tinta=tinta("pelo", "#b52f35", cor2="#ff8f82"), grupo=ANT); torno(f"cj{i}", [(.01, -.06), (.065, 0), (.01, .06)], 7, pos=(cx + .26 + .16 * i, .76, 2.32 - .1 * i), tinta=JD, grupo=ANT)
E_, D_ = dois(lado); veste(N, "LeftHand", "RightHand", "LeftLowerArm", "RightLowerArm")
for s, m in ((1, "Left"), (-1, "Right")): rastro(f"{N}_{m}Hand", (s * (cx + .36), 0, 1.8), (s * (cx + .62), 0, .55)); efeito(f"{N}_{m}Hand", "Garra", (s * (cx + .4), 0, 1.3))
fecha(PASTA, "corpo", [(cx + .3, 0, 2.2, 3.0, (1, -.7, .15)), (cx + .3, 0, 2.4, 2.4, (.2, -1, .2))], textura=1024, clarao=.2, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
