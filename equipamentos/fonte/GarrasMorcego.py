"""Garras da Mãe Morcego: quem as usa ouve no escuro."""
# IDEIA     a rainha dos morcegos da masmorra trocou as garras por um favor; as asas ainda fecham sozinhas de dia
# SILHUETA  tres garras de cristal roxo, asa dobrada em leque no antebraco, orelhas enormes no punho
# CORES     60 couro ameixa #4b2f52 | 30 membrana vinho, pelo cinza | 10 cristal violeta
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("GarrasMorcego", "fantasia", 149); N = "GarrasMorcego"; LZ = "#c77dff"
CO = tinta("couro", "#53355c", cor2="#33203b"); ME = tinta("membrana", "#8e2f52"); OS = tinta("pintura", "#3a2740", fio="#8f6f9c"); PL = tinta("pelo", "#6f6480", cor2="#c9bcd6"); PR = metal("#8d90a8", "#eef0ff"); CR = tinta("cristal", "#b46bff", aceso=.6)
MAO, ANT = N + "_LeftHand", N + "_LeftLowerArm"; cx = 1.472
def lado():
    manga("luv", "LeftHand", [(2.00, .40, .44, .45, .45), (2.10, .505, .56, .57, .57), (2.42, .505, .60, .60, .59), (2.54, .505, .55, .56, .56)], r=.15, bisel=.03, tinta=CO)
    # tres dedos de osso com garra de cristal
    for i, (y, l, ax) in enumerate(((-.42, .95, -.22), (.0, 1.12, .0), (.42, .92, .22))):
        A_ = Vector((cx + .44, y, 2.16)); B_ = A_ + Vector((.24, ax * .5, -.38)); q = tubo(f"de{i}", [(A_ + Vector((-.16, 0, .12)))[:], A_[:], B_[:]], [.12, .15, .12], n=6, lados=7, tinta=OS, grupo=MAO); aro(f"da{i}", .155, .09, .045, lados=8, pos=(A_ + (B_ - A_) * .72)[:], rot=(0, 30, 0), tinta=PR, grupo=MAO)
        loft(f"ga{i}", [[(p + Vector((r * math.cos(t) * 1.25, r * math.sin(t) * .85, 0)))[:] for t in np.linspace(0, math.tau, 6, endpoint=False)] for p, r in ((B_ + Vector((-.01, 0, .10)), .09), (B_ + Vector((.05, ax * .15, -.16)), .135), (B_ + Vector((.08, ax * .25, -.48 * l)), .105), (B_ + Vector((-.02, ax * .25, -.86 * l)), .055), (B_ + Vector((-.20, ax * .15, -1.18 * l)), .008))][::-1], bisel=.02, tinta=CR, grupo=MAO)
    garra("pol", (cx - .05, -.56, 2.22), (cx + .06, -.86, 1.72), .10, (.02, -.14, .02), lados=6, tinta=CR, grupo=MAO); aro("poa", .125, .08, .04, lados=8, pos=(cx - .045, -.60, 2.16), rot=(-28, 0, 0), tinta=PR, grupo=MAO)
    # carinha da mae morcego nas costas da mao
    X = cx + .58; Zc = 2.46
    organico("car", [bola((X + .05, 0, Zc), (.20, .27, .24)), bola((X + .22, 0, Zc - .07), (.10, .13, .10)), tirar(bola((X + .21, -.12, Zc + .05), (.05, .05, .045)), cor="#1d1224"), tirar(bola((X + .21, .12, Zc + .05), (.05, .05, .045)), cor="#1d1224"), tirar(bola((X + .30, 0, Zc - .15), (.07, .10, .03)), cor="#5a1830")], mistura=.04, triangulos=360, tinta=tinta("pele", "#6c5a7c"), grupo=MAO)
    for s in (1, -1): gema(f"ol{s}", .045, .04, 7, pos=(X + .205, s * .12, Zc + .05), rot=(0, 0, 90), tinta=gem("#ffd257", .8), grupo=MAO); garra(f"pr{s}", (X + .27, s * .05, Zc - .13), (X + .285, s * .045, Zc - .25), .024, lados=5, tinta=OSSO, grupo=MAO); q = placa(f"or{s}", [(-.09, 0, 1), (.10, 0, 1), (.19, .24), (.08, .56, 1), (-.10, .28)], .07, centro=False, suave=2, bisel=.02, miolo=.02, miolo_borda=.05, tinta=tinta("pele", "#6c5a7c", miolo="#c76a8e"), grupo=MAO); mover(q, rot=(0, 0, 90)); mover(q, rot=(-s * 26, 0, 0), pos=(X + .10, s * .15, Zc + .14))
    placa("fo", "folha" if False else [(0, .10, 1), (.05, .0), (0, -.06, 1), (-.05, 0)], .05, centro=False, suave=2, bisel=.01, pos=(X + .33, 0, Zc - .03), rot=(0, 0, 90), tinta=tinta("pintura", "#c76a8e"), grupo=MAO)
    # antebraco de couro com costelas e gola de pelo
    manga("ab", "LeftLowerArm", [(2.62, .505, .57, .57, .57), (2.76, .51, .62, .61, .60), (3.44, .51, .66, .64, .62)], r=.17, bisel=.03, tinta=CO)
    for i, z in enumerate((2.80, 2.98, 3.16)): manga(f"co{i}", "LeftLowerArm", [(z - .035, .516, .685 + .01 * i, .668 + .01 * i, .662), (z + .035, .516, .685 + .01 * i, .668 + .01 * i, .662)], r=.18, bisel=.018, tinta=OS)
    manga("gof", "LeftLowerArm", [(3.36, .512, .68, .66, .64), (3.46, .512, .74, .72, .68), (3.54, .512, .66, .64, .62)], r=.18, bisel=.02, tinta=PL)
    for k, (x, y, dx, dy) in enumerate(((-.30, -.66, 0, -1), (.05, -.68, 0, -1), (.40, -.66, .3, -1), (.68, -.38, 1, -.3), (.72, .0, 1, 0), (.68, .38, 1, .3), (.40, .64, .3, 1), (.05, .66, 0, 1), (-.30, .64, 0, 1))): d = Vector((dx, dy, 0)).normalized(); p = Vector((cx + x, y, 3.47)) - d * .08; mecha(f"pl{k}", [p[:], (p + d * .17 + Vector((0, 0, -.06)))[:], (p + d * (.15 + .04 * (k % 2)) + Vector((0, 0, -.32)))[:]], .28, .45, n=3, tinta=PL, grupo=ANT)
    # asa dobrada em leque: punho no cotovelo, dedos descendo por fora
    O = Vector((cx + .76, .02, 3.34)); pts = [(-.66, -.28), (-.50, -.62), (-.06, -.80), (.42, -.66), (.70, -.24)]
    cont = [(0, .06, 1)];
    for i, (y, z) in enumerate(pts): cont.append((y, z, 1)); cont += [((y + pts[i + 1][0]) / 2 * .84, (z + pts[i + 1][1]) / 2 * .84)] if i < 4 else []
    q = placa("mem", cont, .05, centro=False, suave=2, bisel=.012, tinta=ME, grupo=ANT); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -9, 0), pos=(O + Vector((.0, 0, 0)))[:])
    R = Matrix.Rotation(math.radians(-9), 3, "Y")
    for i, (y, z) in enumerate(pts): a = O + R @ Vector((.02, 0, .04)); b = O + R @ Vector((.05, y * .55, z * .5)); c = O + R @ Vector((.01, y * 1.04, z * 1.06)); tubo(f"as{i}", [a[:], (b + Vector((.05, 0, 0)))[:], c[:]], [.06, .045, .012], n=6, lados=5, ponta="fina", tinta=OS, grupo=ANT)
    garra("gas", (O + Vector((.02, 0, 0)))[:], (O + Vector((.30, 0, .36)))[:], .09, (.10, 0, -.02), lados=6, tinta=CR, grupo=ANT); torno("noa", [(.05, -.11), (.13, -.04), (.13, .04), (.05, .11)], 8, pos=(O + Vector((.03, 0, .0)))[:], rot=(0, 90, 0), tinta=PR, grupo=ANT)
E_, D_ = dois(lado); veste(N, "LeftHand", "RightHand", "LeftLowerArm", "RightLowerArm")
for s, m in ((1, "Left"), (-1, "Right")): rastro(f"{N}_{m}Hand", (s * (cx + .66), 0, 1.7), (s * (cx + .5), 0, .5)); efeito(f"{N}_{m}Hand", "Garra", (s * (cx + .7), 0, 1.3))
fecha(PASTA, "corpo", [(cx + .3, 0, 2.3, 3.0, (1, -.7, .15)), (cx + .3, 0, 2.5, 2.4, (.2, -1, .2))], textura=1024, clarao=.35, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
