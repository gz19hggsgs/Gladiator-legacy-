"""Peitoral de Bronze: músculos de bronze, para os dias em que os seus faltarem."""
# IDEIA     a couraca foi do campeao da Arena; o escudo de ombro com o caranguejo e do pescador que ganhou dele
# SILHUETA  torso musculoso de bronze, um unico escudo alto no ombro esquerdo, franja de tiras na cintura
# CORES     60 bronze | 30 couro e vermelho | 10 ouro
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("PeitoralBronze", "fantasia", 179); N = "PeitoralBronze"; T, L = N + "_UpperTorso", N + "_LowerTorso"
BR = tinta("ouro", "#c9863c"); COU = tinta("couro", "#7d4a30"); VM = tinta("tecido", "#b23a34", fio="#f0c060")
BE = tinta("ouro", "#a9672c"); CL = tinta("ouro", "#d6953f")
# couraca: casco escuro, e por cima musculos recortados em bronze claro, cada um com a sua quina
manga("cas", "UpperTorso", [(2.62, 1.0, 1.0, .56, .56), (3.10, 1.0, 1.0, .575, .57), (3.70, 1.0, 1.0, .60, .59), (4.10, 1.0, 1.0, .59, .58), (4.25, .99, .99, .55, .55), (4.335, .93, .93, .50, .50)], r=.14, ri=.14, bisel=.02, tinta=BE)
par_ = lambda P, s: [(s * p[0], *p[1:]) for p in P][::s]
for s in (1, -1):
    placa(f"pt{s}", par_([(.03, 3.62, 1), (.03, 4.06), (.30, 4.20), (.78, 4.12), (.90, 3.84), (.78, 3.56), (.42, 3.46)], s), .26, centro=False, suave=3, bisel=.09, pos=(0, -.60, 0), tinta=CL, grupo=T)
    for i, (z0, z1, x) in enumerate(((3.20, 3.42, .40), (2.97, 3.18, .37), (2.72, 2.95, .33))): placa(f"ab{s}{i}", par_([(.025, z0, 1), (.025, z1, 1), (x, z1 + .03), (x + .03, (z0 + z1) / 2), (x - .01, z0 + .01)], s), .20, centro=False, suave=3, bisel=.065, pos=(0, -.59, 0), tinta=BR, grupo=T)
    for i, (x, z) in enumerate(((.62, 3.30), (.63, 3.08), (.61, 2.86))): placa(f"cv{s}{i}", par_([(-.14, -.13), (-.15, .0), (.20, .13, 1), (.24, .02), (.02, -.11)], s), .16, centro=False, suave=3, bisel=.05, pos=(s * x, -.585, z), tinta=BE if i == 1 else BR, grupo=T)
    placa(f"om{s}", par_([(.06, 3.72), (.14, 4.08), (.50, 4.20), (.84, 4.06), (.80, 3.70), (.40, 3.42)], s), .18, centro=False, suave=3, bisel=.06, pos=(0, .59, 0), tinta=BR, grupo=T); placa(f"ds{s}", par_([(.05, 2.72, 1), (.05, 3.62, 1), (.34, 3.40), (.52, 3.00), (.44, 2.72, 1)], s), .16, centro=False, suave=3, bisel=.055, pos=(0, .58, 0), tinta=BR, grupo=T)
# gola, costados e filetes de ouro
cupula("gol", "UpperTorso", [(4.27, .66, .50, .50, 3), (4.34, .70, .54, .54, 3), (4.40, .62, .46, .46, 3), (4.36, .56, .40, .40, 3)], n=18, bisel=.015, tinta=OURO); manga("bab", "UpperTorso", [(2.60, 1.01, 1.01, .68, .66), (2.72, 1.01, 1.01, .68, .66)], r=.14, ri=.14, bisel=.025, tinta=OURO)
for s in (1, -1):                       # alcas de ombro com placa e argola
    faixa(f"al{s}", [(s * .66, .50, 3.96), (s * .66, .40, 4.30), (s * .66, .0, 4.39), (s * .66, -.42, 4.28), (s * .62, -.64, 3.98)], .34, .09, lado=(1, 0, 0), bisel=.025, tinta=COU, grupo=T); placa(f"ap{s}", [(-.17, .12, 1), (.17, .12, 1), (.13, -.12), (0, -.24, 1), (-.13, -.12)], .08, centro=False, suave=2, bisel=.02, pos=(s * .62, -.68, 4.02), tinta=OURO, grupo=T); rebites(f"ar{s}", [(s * .62, -.73, 4.02)], .05, tinta=BR, grupo=T)
# sol de gladiador no peito, com a cara de um leao simples
mover(torno("so1", [(.27, 0), (.26, .05), (.20, .07), (.02, .07)], 16, bisel=.015, tinta=OURO, grupo=T), rot=(90, 0, 0), pos=(0, -.665, 3.78)); placa("so2", [(r * math.sin(math.radians(22.5 * k)), r * math.cos(math.radians(22.5 * k)), 1) for k in range(16) for r in [(.41 if k % 2 == 0 else .27)]], .07, centro=False, bisel=.015, pos=(0, -.655, 3.78), tinta=tinta("ouro", "#b8742e"), grupo=T)
organico("lea", [bola((0, -.74, 3.80), (.16, .07, .15)), capsula((0, -.80, 3.82), (0, -.83, 3.74), .045, .06), bola((-.05, -.81, 3.70), (.055, .05, .045)), bola((.05, -.81, 3.70), (.055, .05, .045)), tirar(bola((-.065, -.81, 3.83), (.03, .03, .025)), cor="#4a2a14"), tirar(bola((.065, -.81, 3.83), (.03, .03, .025)), cor="#4a2a14"), bola((-.13, -.73, 3.92), (.05, .04, .05)), bola((.13, -.73, 3.92), (.05, .04, .05))], mistura=.02, triangulos=260, tinta=OURO, grupo=T)
# remendo de batalha costurado com grampos, do lado direito da barriga
placa("rem", [(-.16, -.12, 1), (.17, -.15, 1), (.14, .13, 1), (-.18, .11, 1)], .06, centro=False, bisel=.015, pos=(-.58, -.63, 3.12), rot=(0, 14, 0), tinta=metal("#8f99ad", "#eaf0ff"), grupo=T); rebites("rer", [(-.72, -.67, 3.20), (-.45, -.67, 3.24), (-.47, -.67, 3.01), (-.70, -.67, 3.05)], .03, tinta=BR, grupo=T)
mover([o for o in pecas() if o.name.startswith(("so1", "so2", "lea", "ap", "ar", "rem", "rer"))], pos=(0, -.065, 0))
# cinturao e tiras de couro com pontas de bronze (parte de baixo do tronco)
manga("cin", "LowerTorso", [(2.36, 1.01, 1.01, .60, .60), (2.62, 1.01, 1.01, .60, .60)], r=.14, ri=.14, bisel=.03, tinta=COU); mover(torno("fiv", [(.20, 0), (.19, .06), (.11, .08), (.02, .10)], 12, bisel=.015, tinta=OURO, grupo=L), rot=(90, 0, 0), pos=(0, -.60, 2.49)); verso(rebites("ric", [(x, -.60, 2.49) for x in (-.80, -.55, -.32, .32, .55, .80)], .05, tinta=OURO, grupo=L))
for s in (-1, 1):
    for i, x in enumerate((-.84, -.50, -.17, .17, .50, .84)):
        c = .44 + .05 * (1 - abs(x)); q = placa(f"ti{s}{i}", [(-.14, 0, 1), (.14, 0, 1), (.14, -c + .08), (0, -c, 1), (-.14, -c + .08)], .07, centro=False, bisel=.02, tinta=COU if i % 2 else VM, grupo=L); mover(q, rot=(s * 7, 0, 0), pos=(x, s * .585, 2.40)); q = placa(f"tp{s}{i}", [(-.10, .10, 1), (.10, .10, 1), (.10, .0), (0, -.10, 1), (-.10, .0)], .05, centro=False, bisel=.012, tinta=OURO, grupo=L); mover(q, rot=(s * 7, 0, 0), pos=(x, s * (.60 + .04 * 1.0) + s * .025, 2.40 - c + .16))
# galerus: o escudo de ombro do reciario, so na esquerda, com um caranguejo em relevo
GA = N + "_LeftUpperArm"; cx = 1.472
chapa("gal", lambda u, v: (cx + .60 + .16 * v - .55 * (2 * u - 1) ** 2 * .55, (2 * u - 1) * .74 * (1 - .18 * v), 3.42 + 1.28 * v + .0 * u), 8, 5, .10, tinta=BR, grupo=GA); tubo("gab", [(cx + .60 + .16 * v - .3025 * (2 * u - 1) ** 2, (2 * u - 1) * .74 * (1 - .18 * v), 3.42 + 1.28 * v) for u, v in ((0, 0), (0, .5), (0, 1), (.25, 1), (.5, 1), (.75, 1), (1, 1), (1, .5), (1, 0))], .055, n=24, lados=6, ponta="reta", suave=False, tinta=OURO, grupo=GA)
def crab(o): mover(o, rot=(0, 0, 90)); mover(o, rot=(0, 7, 0), pos=(cx + .76, 0, 4.06)); return o
crab(placa("cca", [(-.24, .02), (-.12, .15), (.12, .15), (.24, .02), (.13, -.12), (-.13, -.12)], .12, centro=False, suave=3, bisel=.04, tinta=OURO, grupo=GA))
for s in (1, -1):
    crab(placa(f"cpi{s}", [(s * .18, .06, 1), (s * .30, .18), (s * .28, .34, 1), (s * .36, .26), (s * .44, .36, 1), (s * .46, .18), (s * .30, .02, 1)][::s], .09, centro=False, suave=2, bisel=.02, tinta=OURO, grupo=GA))
    for k in range(3): crab(tubo(f"cpe{s}{k}", [(s * .16, 0, -.02 - .05 * k), (s * (.34 - .03 * k), -.03, -.03 - .09 * k), (s * (.40 - .05 * k), .0, -.14 - .09 * k)], [.03, .028, .012], n=4, lados=5, ponta="fina", tinta=OURO, grupo=GA))
for i, z in enumerate((3.50, 3.22)): manga(f"gt{i}", "LeftUpperArm", [(z - .06, .505, .565 - .0 * i, .56, .56), (z + .06, .505, .565, .56, .56)], r=.13, bisel=.02, tinta=COU)
manga("gt2", "LeftUpperArm", [(3.60, .49, .54, .54, .54), (4.18, .49, .56, .55, .55), (4.27, .44, .48, .48, .48)], r=.16, bisel=.03, tinta=VM); rebites("gr", [(cx + .60, y, 3.50) for y in (-.3, .3)], .05, normal=(1, 0, 0), tinta=OURO, grupo=GA)
# braco direito: manica, tiras de couro sobrepostas
for i in range(4): z = 4.10 - .21 * i; manga(f"ma{i}", "RightUpperArm", [(z - .13, .565 + .0 * i, .50, .565, .565), (z, .55, .50, .55, .55), (z + .11, .50, .47, .50, .50)], r=.06, ri=.16, bisel=.02, tinta=COU if i % 2 else VM, grupo=N + "_RightUpperArm")
veste(N, "UpperTorso", "LowerTorso", "LeftUpperArm", "RightUpperArm")
fecha(PASTA, "corpo", [(0, 0, 3.4, 3.3), (.6, 0, 3.6, 3.0, (1, -.5, .15))], textura=1024, clarao=.05)
