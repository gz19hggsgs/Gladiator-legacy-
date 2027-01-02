"""Punhos do Vulcão: duas mãos de basalto que ainda não esfriaram."""
# IDEIA     Ironhold pescou as maos de um golem dentro da cratera; cada uma ficou com um vulcaozinho de estimacao no antebraco
# SILHUETA  punho largo de colunas de basalto, cratera acesa do lado de fora do antebraco
# CORES     60 basalto escuro #4a4556 | 30 ferro, couro tostado | 10 lava
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("PunhosVulcao", "fantasia", 131); N = "PunhosVulcao"; LV = "#ff8a2c"
BA = tinta("pedra", "#4f4a5e", rachaduras=.25); BA2 = tinta("pedra", "#635d73", rachaduras=.15); LAVA = tinta("lava", "#ff8f34", largura=.22, escala=.45)
MAO, ANT = N + "_LeftHand", N + "_LeftLowerArm"; cx = 1.472
def lado():
    # mao: palma e colunas sextavadas no lugar dos dedos (a pancada sai para baixo)
    manga("pal", "LeftHand", [(1.98, .47, .62, .60, .60), (2.10, .50, .70, .68, .66), (2.38, .50, .72, .70, .68), (2.56, .49, .60, .60, .60)], r=.20, bisel=.04, tinta=BA)
    manga("bra", "LeftHand", [(1.90, .36, .50, .50, .50), (2.02, .40, .55, .54, .53)], r=.12, bisel=.02, tinta=LAVA, grupo=MAO + "Luz")
    for i, (x, y, r, z) in enumerate(((-.24, -.36, .23, 1.62), (-.22, .05, .24, 1.54), (-.24, .42, .21, 1.66), (.22, -.40, .25, 1.56), (.26, .04, .26, 1.48), (.24, .44, .22, 1.64), (.60, -.18, .17, 1.80), (.60, .26, .16, 1.86))): torno(f"cl{i}", [(r * .82, 0), (r, .06), (r * .98, .50 + .02 * i)], 6, pos=(cx + x, y, z), rot=(0, 0, 14 * i), bisel=.03, tinta=BA2 if i % 2 else BA, grupo=MAO)
    for i, (a, b, r, l) in enumerate((((-.22, -.60, 2.40), (.24, -.80, 2.14), .19, .46), ((.14, -.74, 2.20), (.42, -.66, 1.80), .165, .42))): q = torno(f"dp{i}", [(r * .8, 0), (r, .06), (r, l - .06), (r * .8, l)], 6, bisel=.03, tinta=BA2 if i else BA, grupo=MAO); apontar(q, (cx + a[0], a[1], a[2]), (cx + b[0], b[1], b[2]))
    # antebraco: casca de pedra partida, lava aparecendo no meio, cintas de ferro
    manga("ab1", "LeftLowerArm", [(2.60, .49, .66, .64, .62), (2.70, .50, .74, .70, .68), (2.94, .50, .72, .68, .66), (3.00, .49, .62, .60, .60)], r=.18, bisel=.04, tinta=BA2); manga("ab2", "LeftLowerArm", [(2.90, .49, .58, .57, .57), (3.12, .49, .58, .57, .57)], r=.15, bisel=.0, tinta=LAVA, grupo=ANT + "Luz"); manga("ab3", "LeftLowerArm", [(3.06, .49, .60, .60, .59), (3.14, .50, .70, .67, .65), (3.36, .50, .76, .72, .70), (3.46, .50, .70, .68, .66)], r=.20, bisel=.04, tinta=BA)
    for i, (x, y, z, d) in enumerate(((.66, -.30, 3.40, (.5, -.4, 1)), (.70, .28, 3.42, (.6, .3, 1)), (.10, -.68, 3.40, (0, -.5, 1)), (.20, .66, 3.40, (.1, .5, 1)))): q = pedra(f"pn{i}", (.22, .20, .34), cortes=8, quadrada=.15, bisel=.02, tinta=BA2 if i % 2 else BA, grupo=ANT); apontar(q, (cx + x, y, z - .10), Vector((cx + x, y, z)) + Vector(d))
    # vulcao do lado de fora, com a boca acesa e lava escorrendo
    V = Vector((cx + .66, 0, 2.92)); D = Vector((1, 0, .28)).normalized(); q = torno("vul", [(.44, 0), (.40, .10), (.27, .28), (.20, .40), (.22, .44), (.13, .43), (.10, .32)], 9, facetado=True, bisel=.02, tinta=BA, grupo=ANT); apontar(q, V, V + D); q = torno("vlv", [(.125, .0), (.11, .05), (.01, .09)], 9, bisel=.01, tinta=acesa("#ffd04a"), grupo=ANT + "Luz"); apontar(q, V + D * .34, V + D)
    for i, (a, l) in enumerate(((-70, .52), (-120, .40), (30, .34))):
        u = Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))); u = (u - D * u.dot(D)).normalized(); tubo(f"es{i}", [(V + D * .435 + u * .14)[:], (V + D * .36 + u * .26)[:], (V + D * .24 + u * .35)[:], (V + D * .10 + u * (.30 + l * .35))[:]], [.05, .055, .05, .035], n=8, lados=6, tinta=LAVA, grupo=ANT + "Luz")
    for i, z in enumerate((2.615, 3.47)): manga(f"ci{i}", "LeftLowerArm", [(z - .07, .505, .70, .68, .66), (z + .07, .505, .70, .68, .66)], r=.19, bisel=.025, tinta=FERRO)
    rebites("rb", [(cx + .71, y, 3.47) for y in (-.3, 0, .3)] + [(cx + x, -.69, 3.47) for x in (-.25, .1, .42)], .05, normal=[(1, 0, 0)] * 3 + [(0, -1, 0)] * 3, tinta=OURO, grupo=ANT)
E_, D_ = dois(lado)
veste(N, "LeftHand", "RightHand", "LeftLowerArm", "RightLowerArm")
for s, m in ((1, "Left"), (-1, "Right")): efeito(f"{N}_{m}LowerArm", "Cratera", (s * (cx + 1.12), 0, 3.06), (s, 0, .28)); efeito(f"{N}_{m}Hand", "Punho", (s * cx, 0, 1.5), (0, 0, -1))
fecha(PASTA, "corpo", [(cx + .2, 0, 2.6, 2.5, (.6, -1, .1)), (cx + .2, 0, 2.5, 2.5, (1, .2, .1))], textura=1024, clarao=.45, neons={f"{N}_{m}{p}Luz": LV for m in ("Left", "Right") for p in ("Hand", "LowerArm")}, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))] + ["bra", "ab2", "vlv"])
