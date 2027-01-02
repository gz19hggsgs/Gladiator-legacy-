"""Suneate do Oni Carmesim: pisadas que a cidade inteira escuta."""
# IDEIA     cada pe matou um demonio; os dois agora servem de joelheira e brigam entre si, um ri e o outro chora
# SILHUETA  mascara de oni em cada joelho (uma rindo, uma brava), talas de laca, sandalia de palha com garras
# CORES     60 laca carmesim e preta | 30 palha #d9bd86 | 10 ouro, chifre creme
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("SuneateOni", "fantasia", 223); N = "SuneateOni"; CA, PE = N + "_LeftLowerLeg", N + "_LeftFoot"; cx = .498
LC = tinta("pintura", "#a8242c", fio="#f08a6a"); PT = tinta("pintura", "#2a2530", fio="#7b6f92"); OU = tinta("ouro", "#e9b649"); CH = tinta("osso", "#f4e8cc", cor2="#8a5f4a"); PAL = tinta("corda", "#d9bd86"); TEC = tinta("tecido", "#3a3550"); CRE = tinta("tecido", "#f0e2c0")
def lado():
    manga("tec", "LeftLowerLeg", [(.30, .497, .53, .53, .53), (.80, .50, .565, .565, .575), (1.40, .497, .54, .54, .54)], r=.17, ri=.05, bisel=.02, tinta=TEC)
    for i, x in enumerate((-.31, -.10, .11, .32)): placa(f"ta{i}", [(-.095, .36, 1), (.095, .36, 1), (.10, 1.16, 1), (0, 1.22, 1), (-.10, 1.16, 1)], .11, centro=False, bisel=.028, pos=(cx + x + .01, -.60 - .012 * (1 if i in (1, 2) else 0), 0), tinta=LC if i % 2 else PT, grupo=CA)
    for i, y in enumerate((-.28, -.02, .24)): q = placa(f"tb{i}", [(-.11, .40, 1), (.11, .40, 1), (.115, 1.12, 1), (0, 1.18, 1), (-.115, 1.12, 1)], .10, centro=False, bisel=.028, tinta=PT if i % 2 else LC, grupo=CA); mover(q, rot=(0, 0, 90), pos=(cx + .59, y, 0))
    for i, z in enumerate((.52, .96)): manga(f"co{i}", "LeftLowerLeg", [(z - .045, .504, .665, .68, .60), (z + .045, .504, .665, .68, .60)], r=.14, ri=.05, bisel=.015, tinta=CRE); [tubo(f"cn{i}{s}", [(cx + .02, .61, z), (cx + .02 + s * .14, .66, z + .09), (cx + .02 + s * .18, .65, z - .03), (cx + .02, .62, z)], .028, n=9, lados=5, tinta=CRE, grupo=CA) for s in (1, -1)]
    # sandalia: tabi fendido, sola de palha, cordas e garras
    manga("tab", "LeftFoot", [(.10, .495, .525, .55, .525), (.26, .497, .535, .55, .53), (.37, .495, .53, .53, .53)], r=.16, ri=.05, bisel=.025, tinta=CRE); manga("sol", "LeftFoot", [(.0, .50, .56, .62, .555), (.11, .50, .56, .62, .555)], r=.20, ri=.08, bisel=.03, tinta=PAL)
    for i, z in enumerate((.035, .085)): CC = cantos(.49, .565, .625, .56, .20, .08, 4); tubo(f"so{i}", [(cx + x, y, z) for x, y in CC], .035, n=34, lados=5, fechado=True, aneis=34, fundo_anel=.15, tinta=PAL, grupo=PE)
    for i, (y, h) in enumerate(((-.30, .375), (-.02, .41), (.26, .41))): tubo(f"cp{i}", [(cx - .48, y, .10), (cx - .47, y, h), (cx, y - .04, h + .035), (cx + .52, y, h), (cx + .565, y, .10)], .045, n=14, lados=6, suave=False, aneis=14, fundo_anel=.14, tinta=PAL, grupo=PE)
    caixa("fen", (.03, .16, .22), (cx - .16, -.52, .12), bisel=.005, tinta=tinta("liso", "#57496b"), grupo=PE)
    for i, x in enumerate((-.34, -.02, .18, .38)): garra(f"ga{i}", (cx + x, -.50, .20), (cx + x * 1.05, -.76, .07), .085 if i == 0 else .07, (0, -.03, .05), lados=6, tinta=CH, grupo=PE)
def joelho(s, g, ri):
    """Mascara de joelho: a esquerda ri, a direita esta brava."""
    K = Vector((s * cx, -.62, 1.42)); b = -1 if ri else 1; organico(f"on{g[0]}", [bola(K, (.33, .14, .29)), bola(K + Vector((0, -.15, .0)), (.085, .08, .07)), capsula(K + Vector((-.05, -.13, .10 + .0 * b)), K + Vector((-.24, -.09, .10 + .075 * (1 if not ri else -.2))), .055, .045), capsula(K + Vector((.05, -.13, .10)), K + Vector((.24, -.09, .10 + .075 * (1 if not ri else -.2))), .055, .045), bola(K + Vector((-.17, -.11, -.05)), (.09, .06, .07)), bola(K + Vector((.17, -.11, -.05)), (.09, .06, .07)), bola(K + Vector((0, -.10, -.25)), (.13, .08, .06)), tirar(bola(K + Vector((-.13, -.15, .045)), (.055, .05, .035)), cor="#1f1016"), tirar(bola(K + Vector((.13, -.15, .045)), (.055, .05, .035)), cor="#1f1016"), *[tirar(capsula(K + Vector((a * .17, -.15, -.10 if ri else -.18)), K + Vector((0, -.17, -.17 if ri else -.11)), .035, .045), cor="#2b0d12") for a in (1, -1)]], mistura=.035, triangulos=560, tinta=tinta("pintura", "#c02c31" if ri else "#3a3346"), grupo=g)
    for d in (1, -1): garra(f"oc{g[0]}{d}", K + Vector((d * .17, -.05, .22)), K + Vector((d * (.28 if ri else .22), -.16, .50 if ri else .58)), .07, (d * .05, 0, 0), n=6, lados=7, tinta=CH if ri else OU, grupo=g); garra(f"op{g[0]}{d}", K + Vector((d * .085, -.14, -.19)), K + Vector((d * .095, -.19, -.06)), .028, lados=5, tinta=CH, grupo=g); gema(f"oo{g[0]}{d}", .028, .025, 6, pos=(K + Vector((d * .13, -.13, .045)))[:], tinta=gem("#ffd257", .8), grupo=g)
def borda(s, g): K = Vector((s * cx, -.57, 1.42)); mover(aro("ob" + g[0], .36, .08, .05, lados=14, tinta=OU, grupo=N + "_" + g), rot=(90, 0, 0), pos=K[:])
E_, D_ = dois(lado)
for s, g, ri in ((1, "LeftLowerLeg", True), (-1, "RightLowerLeg", False)):
    q = nova(lambda: (joelho(s, g, ri), borda(s, g)))
    for o in q: o["f_grupo"] = N + "_" + g
veste(N, "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot")
fecha(PASTA, "corpo", [(0, 0, 1.0, 2.5), (.2, 0, .8, 2.3, (1, .5, .2))], textura=1024, clarao=.05)
