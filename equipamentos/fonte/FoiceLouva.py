"""Foice Louva-a-Deus Orquídea: a pata cacadora de um inseto que finge ser flor."""
# IDEIA     a rainha louva-a-deus fingiu ser orquidea por cem anos; esta e a pata dela, que ainda fecha quando sente medo
# SILHUETA  pata dobrada com serra de espinhos por dentro, petalas abrindo no joelho, olhos enormes e antenas
# CORES     60 quitina branca rosada #f0d9e2 | 30 magenta #c0407e | 10 olho verde-limao
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("FoiceLouva", "fantasia", 47); N = "FoiceLouva"; Z = 5.95
QT = tinta("pintura", "#f1dfe6"); MG = tinta("pintura", "#b93a78"); PET = tinta("petala", "#e48bb4", cor2="#fff1f6"); CORTE = metal("#e9c9da", "#ffffff", "#b0457f"); HASTE = tinta("pintura", "#7f9a5a")
H = [(0, 0, .25), (.06, 0, 1.5), (-.06, 0, 3.0), (.03, 0, 4.4), (-.02, 0, Z)]; tubo("has", H, [.10, .13, .12, .13, .19], n=30, lados=9, dobras=9, fundo_dobra=.14, tinta=tinta("pintura", "#86a35e", fio="#d7e6a4"))
# pata: femur grosso para cima, tibia-lamina dobrada para a frente e para baixo
organico("fem", [capsula((-.02, 0, Z - .10), (.28, 0, Z + .66), .22, .25), bola((.36, 0, Z + .78), (.25, .20, .22))], mistura=.08, triangulos=420, tinta=QT); placa("femr", [(-.05, 0, 1), (.08, .0, 1), (.16, .40), (.06, .74, 1), (-.02, .40)], .46, centro=False, suave=2, bisel=.03, pos=(.05, 0, Z - .02), rot=(0, 20, 0), tinta=MG)
c = [(.20, .92, 1), (.80, 1.12), (1.50, .98), (2.15, .48), (2.62, -.30), (2.80, -1.10, 1), (2.36, -.44), (1.86, .10), (1.28, .46), (.74, .58), (.22, .56, 1)]
L = placa("lam", c, .19, centro=False, suave=4, bisel=.03, fio=.15, fio_onde=lambda x, z: 1 if z < .96 - .17 * x * x + .14 * x and x > .5 else 0, pos=(0, 0, Z), tinta=CORTE)
placa("cst", [(.24, 1.02, 1), (.80, 1.20), (1.52, 1.05), (2.20, .54), (2.50, .06, 1), (2.06, .48), (1.44, .88), (.80, 1.0), (.26, .84, 1)], .26, centro=False, suave=3, bisel=.03, pos=(0, 0, Z), tinta=MG)
for i, (x, z, c_, a) in enumerate(((.86, .56, .34, -8), (1.20, .46, .24, -14), (1.50, .30, .40, -22), (1.80, .08, .26, -30), (2.06, -.18, .32, -38))): d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); garra(f"se{i}", (x, 0, Z + z + .04), Vector((x, 0, Z + z)) + d * c_, .065, (-.03, 0, 0), lados=5, tinta=MG)
# petalas que fazem o disfarce no joelho e na haste
for i, (a, c_, e) in enumerate(((-64, .78, .07), (-28, .98, .09), (10, .86, .07), (46, .58, .06))): placa(f"pt{i}", [(-.06, 0, 1), (.06, 0, 1), (.25, c_ * .45), (.16, c_ * .85), (0, c_, 1), (-.16, c_ * .85), (-.25, c_ * .45)], e, centro=False, suave=3, bisel=.02, pos=(.14, .0, Z + .72 + .01 * i), rot=(0, a - 12, 0), tinta=PET)
for s in (1, -1):
    for i, a in enumerate((-50, 10, 70)): q = placa(f"lb{s}{i}", [(-.03, 0, 1), (.03, 0, 1), (.13, .20), (0, .42, 1), (-.13, .20)], .035, centro=False, suave=2, bisel=.01, tinta=PET); apontar(q, (.34, -s * .15, Z + .78), (.34 + math.sin(math.radians(a)), -s * .75, Z + .78 + math.cos(math.radians(a))))
    gema(f"ol{s}", .15, .13, 10, (1, 1.15), pos=(.37, -s * .24, Z + .80), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#c8f05a", .7)); tubo(f"at{s}", [(.24, -s * .10, Z + .92), (.05, -s * .22, Z + 1.35), (-.35, -s * .30, Z + 1.62), (-.62, -s * .28, Z + 1.56)], [.03, .025, .02, .012], n=8, lados=5, ponta="fina", tinta=MG)
# asas dobradas nas costas da haste
for i, (a, c_, cor) in enumerate(((196, 1.55, "#d98fb8"), (208, 1.20, "#f2c6da"))): placa(f"as{i}", [(-.03, 0, 1), (.05, 0, 1), (.20, c_ * .5), (.15, c_ * .85), (0, c_, 1), (-.10, c_ * .8), (-.10, c_ * .4)], .05, centro=False, suave=3, bisel=.012, pos=(-.10, .03 * i, Z - .16), rot=(0, a, 0), tinta=tinta("membrana", cor))
aro("gola", .20, .16, .06, lados=12, pos=(-.02, 0, Z - .24), tinta=MG); aro("gola2", .165, .08, .04, lados=12, pos=(0, 0, 4.9), tinta=MG)
# punhos de seda e ponta de orquidea fechada
for n_, z0, z1 in (("p1", 2.95, 3.75), ("p2", 1.55, 2.25)): enrolar(n_, .15, z0, z1, 6, .10, .045, lados=8, tinta=tinta("tecido", "#f4e6d4"))
for k in range(5): q = placa(f"bo{k}", [(-.04, 0, 1), (.04, 0, 1), (.13, .20), (0, .46, 1), (-.13, .20)], .04, centro=False, suave=2, bisel=.012, tinta=PET); mover(q, rot=(164, 0, 72 * k), pos=graus(72 * k + 90, .07, .36))
cristal("mel", .42, .07, 6, pos=(0, 0, .34), rot=(0, 180, 0), tinta=tinta("cristal", "#c8f05a", aceso=.5))
pegada(N, 3.35); pegada(N, 1.9, "Esquerda"); rastro(N, (.9, 0, Z + .55), (2.8, 0, Z - 1.1)); efeito(N, "Polen", (.3, 0, Z + .8)); pivo(N, (0, 0, 3.35))
fecha(PASTA, "alto", [(.9, 0, Z + .3, 2.9), (.2, 0, Z + .6, 1.7)], clarao=.2)
