"""Kote do Oni Carmesim: a mão que não larga."""
# IDEIA     o dono perdeu o braco e o oni emprestou o dele; as contas de oracao seguram o braco no lugar
# SILHUETA  manga lacada com espinhos no cotovelo, chapa da mao com garras de ouro, rosario pendurado no pulso
# CORES     60 laca carmesim | 30 malha escura, creme | 10 ouro
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("KoteOni", "fantasia", 227); N = "KoteOni"; A, M = N + "_LeftLowerArm", N + "_LeftHand"; cx = 1.472
LC = tinta("pintura", "#a8242c", fio="#f08a6a"); PT = tinta("pintura", "#2a2530", fio="#7b6f92"); OU = tinta("ouro", "#e9b649"); CH = tinta("osso", "#f4e8cc", cor2="#8a5f4a"); CRE = tinta("corda", "#f0e2c0"); MAL = tinta("couro", "#3b3648", cor2="#211d2b"); PELE = tinta("pele", "#c02c31")
def lado():
    manga("mal", "LeftLowerArm", [(2.52, .497, .54, .54, .535), (2.70, .50, .57, .57, .565), (3.48, .50, .58, .58, .57)], r=.16, bisel=.02, tinta=MAL)
    # talas lacadas por fora, pela frente e por tras, ligadas por elos
    for i, y in enumerate((-.34, -.115, .115, .34)): c = .06 * (1 if i in (1, 2) else 0); q = placa(f"to{i}", [(-.095, 2.60 - c, 1), (.095, 2.60 - c, 1), (.10, 3.34 + c, 1), (0, 3.42 + c, 1), (-.10, 3.34 + c, 1)], .11, centro=False, bisel=.028, tinta=LC if i in (1, 2) else PT, grupo=A); mover(q, rot=(0, 0, 90), pos=(cx + .605 + (.02 if i in (1, 2) else 0), y, 0))
    for s in (-1, 1):
        for i, x in enumerate((-.28, .0, .28)): placa(f"tf{s}{i}", [(-.115, 2.64, 1), (.115, 2.64, 1), (.12, 3.30, 1), (0, 3.38, 1), (-.12, 3.30, 1)], .10, centro=False, bisel=.028, pos=(cx + x, s * .595, 0), tinta=LC if i == 1 else PT, grupo=A)
    for i, z in enumerate((2.72, 3.22)): manga(f"co{i}", "LeftLowerArm", [(z - .045, .524, .70, .67, .665), (z + .045, .524, .70, .67, .665)], r=.14, bisel=.015, tinta=CRE)
    # cotoveleira em flor de ferro com espinhos
    q = [torno("cf", [(.26, 0), (.24, .07), (.12, .14), (.02, .16)], 10, tinta=PT, grupo=A), aro("cfa", .265, .07, .04, lados=10, pos=(0, 0, .02), tinta=OU, grupo=A), garra("cfe", (0, 0, .12), (0, 0, .46), .09, lados=7, tinta=OU, grupo=A)] + [garra(f"cg{k}", graus(72 * k + 90, .16, .07), graus(72 * k + 90, .32, .22), .055, lados=5, tinta=OU, grupo=A) for k in range(5)]; mover(q, rot=(0, 78, 0), pos=(cx + .60, 0, 3.44))
    # mao de oni: pele vermelha, chapa preta com crista e garras de ouro
    manga("mao", "LeftHand", [(2.10, .49, .50, .52, .52), (2.18, .498, .53, .55, .545), (2.50, .498, .53, .55, .545)], r=.14, bisel=.025, tinta=PELE)
    organico("nos", [bola((cx + .38, y, 2.12), (.15, .13, .13)) for y in (-.39, -.13, .13, .39)] + [bloco((cx + .34, 0, 2.20), (.26, .98, .14), .06)], mistura=.04, triangulos=380, tinta=PELE, grupo=M)
    for i, y in enumerate((-.39, -.13, .13, .39)): garra(f"ga{i}", (cx + .44, y, 2.06), (cx + .50, y * 1.06, 1.70), .075, (.10, 0, .0), n=5, lados=6, tinta=OU, grupo=M)
    q = placa("tek", [(-.42, -.02, 1), (.42, -.02, 1), (.46, .16), (.30, .34), (0, .42, 1), (-.30, .34), (-.46, .16)], .10, centro=False, suave=2, bisel=.03, miolo=.025, miolo_borda=.06, tinta=tinta("pintura", "#2a2530", fio="#e9b649", miolo="#3a3346"), grupo=M); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -6, 0), pos=(cx + .575, 0, 2.18))
    for s in (1, -1): garra(f"cr{s}", (cx + .63, s * .06, 2.28), (cx + .66, s * .16, 2.50), .04, (.0, s * .05, 0), lados=5, tinta=OU, grupo=M)
    torno("crg", [(.07, 0), (.06, .04), (.01, .05)], 7, pos=(cx + .62, 0, 2.28), rot=(0, 90, 0), tinta=OU, grupo=M)
    manga("pu", "LeftLowerArm", [(2.53, .524, .60, .60, .595), (2.64, .524, .62, .62, .615)], r=.16, bisel=.025, tinta=OU)
E_, D_ = dois(lado)
# rosario de contas so no pulso direito; no esquerdo, um selo de papel
CC = cantos(.52, .66, .65, .65, .18, .12, 4); R_ = [(-cx - x, y, 2.50 + .03 * math.sin(i)) for i, (x, y) in enumerate(CC)]; P_ = [Vector(p) for p in espiral([(0, 0, 0), (0, 0, 1)], .1, voltas=1, n=4)] if False else None
for k in range(20): p = Vector(trilho(R_ + [R_[0]], k / 20)[0]); torno(f"ct{k}", [(.02, -.07), (.075, 0), (.02, .07)], 7, pos=p[:], tinta=OU if k % 5 == 0 else tinta("gema", "#7a2f22", aceso=0), grupo=N + "_RightLowerArm")
for k in range(4): torno(f"cp{k}", [(.02, -.065), (.07, 0), (.02, .065)], 7, pos=(-cx - .30 - .02 * k, -.70 - .01 * k, 2.38 - .125 * k), tinta=OU if k == 3 else tinta("gema", "#7a2f22", aceso=0), grupo=N + "_RightLowerArm")
torno("cb", [(.02, -.34), (.07, -.30), (.05, -.03), (.02, 0)], 7, pos=(-cx - .36, -.73, 1.96), tinta=tinta("pelo", "#f0e2c0", cor2="#ffffff"), grupo=N + "_RightLowerArm")
q = placa("sel", [(-.11, 0, 1), (.11, 0, 1), (.10, -.52, 1), (.02, -.46, 1), (-.10, -.54, 1)], .025, centro=False, bisel=.005, tinta=tinta("tecido", "#fbf3dd"), grupo=A); mover(q, rot=(4, 0, 0), pos=(cx + .04, -.69, 3.20)); [placa(f"sek{k}", p, .02, centro=False, bisel=.003, pos=(cx + .04, -.712, 3.18), rot=(4, 0, 0), tinta=tinta("liso", "#a8242c"), grupo=A) for k, p in enumerate(([(-.065, -.13, 1), (.065, -.12, 1), (.065, -.09, 1), (-.065, -.10, 1)], [(-.018, -.36, 1), (.018, -.36, 1), (.016, -.13, 1), (-.016, -.13, 1)], [(-.06, -.27, 1), (.06, -.22, 1), (.06, -.19, 1), (-.06, -.235, 1)]))]
veste(N, "LeftLowerArm", "RightLowerArm", "LeftHand", "RightHand")
fecha(PASTA, "corpo", [(cx + .2, 0, 2.7, 2.3), (-cx - .2, 0, 2.6, 2.4, (-.8, -1, .1))], textura=1024, clarao=.05, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
