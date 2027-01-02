"""Patas do Leão de Nemeia: a pele que nenhuma arma corta."""
# IDEIA     Heracles fez a capa com o leao; um luveiro de Atenas ficou com as patas e com as caras
# SILHUETA  pata de leao com garras para baixo, cabeca com juba no antebraco olhando para fora
# CORES     60 pelo dourado #d9a04a | 30 juba castanha, bronze | 10 olho verde-azulado
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("PatasNemeia", "fantasia", 137); N = "PatasNemeia"
PE = tinta("pele", "#dda552", manchas=[mancha((1.55, 0, 1.72), (.7, .8, .22), "#f7e2b4")]); JU = tinta("pelo", "#8a4526", cor2="#d98440"); JU2 = tinta("pelo", "#a5562c", cor2="#eda85a"); GA = tinta("osso", "#fff3dc", cor2="#7c5f4a"); VO = tinta("tecido", "#9c2f38", fio="#f0c060")
MAO, ANT = N + "_LeftHand", N + "_LeftLowerArm"; cx = 1.472
def lado():
    # pata: almofada grande e quatro dedos gordos com garra
    organico("pat", [bloco((cx + .07, 0, 2.28), (1.14, 1.22, .52), .2), bola((cx + .06, -.42, 1.98), (.25, .25, .24)), bola((cx + .36, -.18, 1.93), (.25, .22, .24)), bola((cx + .36, .22, 1.93), (.25, .22, .24)), bola((cx + .04, .44, 1.98), (.25, .24, .24)), bola((cx - .20, -.14, 2.02), (.22, .24, .20)), bola((cx - .20, .20, 2.02), (.22, .24, .20))], mistura=.07, triangulos=500, tinta=PE, grupo=MAO)
    for i, (x, y, dx, dy) in enumerate(((.07, -.46, .02, -.16), (.42, -.20, .16, -.06), (.42, .24, .16, .07), (.05, .48, .0, .16))): garra(f"ga{i}", (cx + x, y, 1.84), (cx + x + dx * .6, y + dy * .6, 1.34), .095, (dx * .9, dy * .9, .02), n=6, lados=7, tinta=GA, grupo=MAO); aro(f"gb{i}", .105, .08, .04, lados=8, pos=(cx + x + dx * .18, y + dy * .18, 1.80), tinta=BRONZE, grupo=MAO)
    for i, (y, z) in enumerate(((-.20, 1.815), (.20, 1.815))): pass
    # bracadeira de bronze com faixa votiva e grega
    manga("brc", "LeftLowerArm", [(2.56, .505, .58, .58, .57), (2.64, .51, .61, .60, .59), (3.42, .51, .61, .60, .59), (3.50, .505, .58, .58, .57)], r=.17, bisel=.02, tinta=VO)
    for i, z in enumerate((2.62, 3.46)): manga(f"ab{i}", "LeftLowerArm", [(z - .07, .515, .64, .63, .62), (z + .07, .515, .64, .63, .62)], r=.18, bisel=.025, tinta=BRONZE)
    for y in (-.605, .595): caixa(f"gl{y}", (.98, .05, .05), (cx + .05, y, 2.84), bisel=.006, tinta=OURO, grupo=ANT); caixa(f"gm{y}", (.98, .05, .04), (cx + .05, y, 3.20), bisel=.006, tinta=OURO, grupo=ANT)
    for i, x in enumerate((-.26, .06, .38)): placa(f"gr{i}", risco([(-.11, -.13), (-.11, .12), (.12, .12), (.12, -.05), (.0, -.05), (.0, .03)], .05), .05, centro=False, bisel=.006, pos=(cx + x - .02, -.61, 2.98), tinta=OURO, grupo=ANT); placa(f"gt{i}", risco([(.11, -.13), (.11, .12), (-.12, .12), (-.12, -.05), (.0, -.05), (.0, .03)], .05), .05, centro=False, bisel=.006, pos=(cx + x - .02, .60, 2.98), tinta=OURO, grupo=ANT)
    # juba: duas coroas de mechas saindo da cabeca, do lado de fora
    X = cx + .62; Zc = 3.02
    for k in range(11): a = math.radians(360 / 11 * k + 8); u = Vector((0, math.cos(a), math.sin(a))); mecha(f"jb{k}", [(Vector((X + .02, 0, Zc)) + u * .22)[:], (Vector((X + .18, 0, Zc)) + u * .46)[:], (Vector((X + .10, 0, Zc)) + u * (.66 + .07 * (k % 2)) + Vector((0, 0, -.06)))[:]], .27, .5, n=4, tinta=JU, grupo=ANT)
    for k in range(8): a = math.radians(45 * k + 22); u = Vector((0, math.cos(a), math.sin(a))); mecha(f"jc{k}", [(Vector((X + .16, 0, Zc)) + u * .14)[:], (Vector((X + .34, 0, Zc)) + u * .34)[:], (Vector((X + .28, 0, Zc)) + u * .52 + Vector((0, 0, -.04)))[:]], .24, .5, n=4, tinta=JU2, grupo=ANT)
    # cabeca olhando para fora (+X), boca aberta
    organico("cab", [bola((X + .26, 0, Zc + .04), (.28, .29, .28)), capsula((X + .42, 0, Zc + .02), (X + .62, 0, Zc - .03), .155, .125), bola((X + .56, -.10, Zc - .09), (.13, .10, .09)), bola((X + .56, .10, Zc - .09), (.13, .10, .09)), capsula((X + .36, 0, Zc - .24), (X + .55, 0, Zc - .30), .12, .09), capsula((X + .38, -.07, Zc + .21), (X + .44, -.20, Zc + .19), .06, .05), capsula((X + .38, .07, Zc + .21), (X + .44, .20, Zc + .19), .06, .05), tirar(bola((X + .62, 0, Zc - .20), (.16, .13, .07)), cor="#5a1c1c"), tirar(bola((X + .47, -.16, Zc + .09), (.06, .06, .05)), cor="#3a2015"), tirar(bola((X + .47, .16, Zc + .09), (.06, .06, .05)), cor="#3a2015")], mistura=.035, triangulos=560, tinta=tinta("pele", "#dda552", manchas=[mancha((X + .62, 0, Zc - .14), (.16, .24, .14), "#f7e2b4")]), grupo=ANT)
    placa("nar", [(-.08, .05, 1), (.08, .05, 1), (.03, -.05, 1), (-.03, -.05, 1)], .08, bisel=.02, pos=(X + .745, 0, Zc + .045), rot=(0, 0, 90), tinta=tinta("pintura", "#4a2822"), grupo=ANT)
    for s in (1, -1): gema(f"ol{s}", .05, .05, 7, pos=(X + .475, s * .165, Zc + .09), rot=(0, 0, 90 + 20 * s), tinta=gem("#58e0cf", .8), grupo=ANT); garra(f"dc{s}", (X + .60, s * .09, Zc - .13), (X + .63, s * .085, Zc - .29), .035, lados=5, tinta=GA, grupo=ANT); garra(f"dd{s}", (X + .55, s * .06, Zc - .24), (X + .57, s * .06, Zc - .14), .028, lados=5, tinta=GA, grupo=ANT); organico(f"or{s}", [bola((X + .22, s * .23, Zc + .27), (.06, .10, .10)), tirar(bola((X + .28, s * .24, Zc + .28), (.04, .06, .06)), cor="#8c4f3a")], mistura=.02, triangulos=90, tinta=PE, grupo=ANT)
    argola("arg", .12, .03, pos=(X + .60, 0, Zc - .43), rot=(0, 0, 90), lados=10, sec=6, tinta=BRONZE, grupo=ANT)
    for k in range(7): a = (-.44, -.16, .14, .42)[k] if k < 4 else None; mecha(f"fr{k}", [(cx + a, -.50, 2.62), (cx + a, -.68, 2.56), (cx + a + .03, -.70, 2.38)], .24, .45, n=3, tinta=JU2, grupo=ANT) if a is not None else mecha(f"fr{k}", [(cx + (-.40, .0, .40)[k - 4], .50, 2.62), (cx + (-.40, .0, .40)[k - 4], .68, 2.56), (cx + (-.40, .0, .40)[k - 4], .69, 2.38)], .28, .45, n=3, tinta=JU2, grupo=ANT)
E_, D_ = dois(lado)
veste(N, "LeftHand", "RightHand", "LeftLowerArm", "RightLowerArm")
for s, m in ((1, "Left"), (-1, "Right")): rastro(f"{N}_{m}Hand", (s * (cx + .3), -.3, 1.8), (s * (cx + .4), -.3, 1.34)); efeito(f"{N}_{m}LowerArm", "Rugido", (s * (cx + 1.3), 0, 2.85), (s, 0, 0))
fecha(PASTA, "corpo", [(cx + .3, 0, 2.6, 2.6, (1, -.8, .1)), (cx + .2, 0, 2.5, 2.4, (.1, -1, .1))], textura=1024, clarao=.2, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
