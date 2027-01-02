"""Hakama do Oni Carmesim."""
# IDEIA     a seda foi tingida com a mare vermelha da costa oriental; as ondas do bordado sobem quando chove
# SILHUETA  calca larga em pregas que abre no joelho, placas de coxa lacadas, laco grande atras
# CORES     60 seda preta-azulada #2f2c42 | 30 vermelho, creme | 10 ouro
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("HakamaOni", "fantasia", 211); N = "HakamaOni"; L, LE = N + "_LowerTorso", N + "_LeftUpperLeg"; cx = .498
SE = tinta("tecido", "#33304a"); SE2 = tinta("tecido", "#272439"); LC = tinta("pintura", "#a8242c", fio="#f08a6a"); PT = tinta("pintura", "#2a2530", fio="#7b6f92"); OU = tinta("ouro", "#e9b649"); CRE = tinta("tecido", "#f0e2c0"); VM = tinta("tecido", "#b02a30")
# faixa larga (obi) com no na frente e laco atras
for i, (z, h, t_) in enumerate(((2.30, .10, VM), (2.44, .09, CRE), (2.55, .07, VM))): manga(f"ob{i}", "LowerTorso", [(z - h, 1.0, 1.0, .535, .535), (z, 1.006, 1.006, .56, .56), (z + h * .8, 1.0, 1.0, .535, .535)], r=.12, ri=.12, bisel=.015, tinta=t_)
placa("esc", [(-.52, -.10, 1), (.52, -.10, 1), (.38, .20, 1), (-.38, .20, 1)], .07, centro=False, bisel=.02, pos=(0, .58, 2.46), tinta=SE2, grupo=L)
for s in (1, -1): q = placa(f"la{s}", [(0, -.05, 1), (s * .30, -.17), (s * .44, .0), (s * .30, .19), (0, .05, 1)][::s], .13, centro=False, suave=3, bisel=.04, miolo=.03, miolo_borda=.05, tinta=CRE, grupo=L); mover(q, rot=(0, s * 12, 0), pos=(0, .68, 2.42)); faixa(f"lf{s}", [(s * .04, .66, 2.40), (s * .12, .72, 2.14), (s * .18, .70, 1.84)], .15, .035, lado=(1, 0, s * .2), tinta=CRE, grupo=L)
torno("lan", [(.01, -.10), (.10, 0), (.01, .10)], 8, pos=(0, .74, 2.42), tinta=VM, grupo=L)
# painel da frente com crista da familia
chapa("pai", lambda u, v: ((2 * u - 1) * (.27 + .05 * v), -.60 - .07 * v - .02 * math.cos(u * 6.28) * v, 2.24 - .92 * v), 6, 3, .05, tinta=VM, grupo=L); mover(aro("cr1", .17, .03, .035, lados=14, tinta=OU, grupo=L), rot=(90, 0, 0), pos=(0, -.675, 1.86)); q = garra("cr2", (-.07, -.70, 1.78), (-.085, -.70, 1.98), .04, (-.04, 0, .02), lados=5, tinta=OU, grupo=L); garra("cr3", (.07, -.70, 1.78), (.085, -.70, 1.98), .04, (.04, 0, .02), lados=5, tinta=OU, grupo=L); placa("cr4", [(-.07, .03, 1), (.07, .03, 1), (.04, -.05), (-.04, -.05)], .035, centro=False, bisel=.008, pos=(0, -.69, 1.80), tinta=OU, grupo=L)
for i, x in enumerate((-.24, -.08, .08, .24)): torno(f"pf{i}", [(.012, -.20), (.035, -.17), (.03, 0)], 6, pos=(x, -.67, 1.33), tinta=OU, grupo=L)
# pernas em pregas que abrem para baixo
def perna():
    k = 5
    def anel(z, d, a):
        P = []
        for i, (x, y) in enumerate(cantos(.497, .53 + d, .52 + d, .52 + d, .17, .05, 4)): P.append((cx + x + (0 if x < 0 and abs(y) < .46 else 0), y, z))
        R = []                                          # mais pontos na frente, no lado e atras, com vinco alternado
        for p, q in zip(P, P[1:] + P[:1]):
            n_ = 6 if (Vector(q) - Vector(p)).length > .4 else 1
            for j in range(n_): R.append((Vector(p).lerp(Vector(q), j / n_), n_ > 1 and j % 2 == 1))
        o = []
        for v, fundo in R:
            w = v - Vector((cx, 0, z)); f = (1 - a / max(.3, w.length)) if fundo and w.x > -.45 else 1; o.append((cx + w.x * (f if w.x > 0 else 1), w.y * f, z))
        return o
    loft("sed", [anel(1.02, .22, .17), anel(1.10, .225, .17), anel(1.55, .15, .12), anel(2.05, .07, .05), anel(2.37, .0, .0)], bisel=.015, tinta=SE, grupo=LE)
    loft("bar", [anel(.985, .237, .17), anel(1.085, .242, .17)], bisel=.01, tinta=VM, grupo=LE)
    # haidate: avental de placas na coxa
    for i in range(3):
        for j, x in ((1, .14), (2, .48)): q = placa(f"ha{i}{j}", [(-.155, 0, 1), (.155, 0, 1), (.16, -.24, 1), (-.16, -.24, 1)], .07, centro=False, bisel=.02, tinta=LC if (i + j) % 2 == 0 else PT, grupo=LE); mover(q, rot=(-8, 0, 0), pos=(cx + x - .04, -.60 - .035 * i, 2.16 - .25 * i))
        for j, x in ((1, .14), (2, .48)): mover(torno(f"hb{i}{j}", [(.035, 0), (.03, .03), (.008, .035)], 6, tinta=OU, grupo=LE), rot=(90, 0, 0), pos=(cx + x - .04, -.645 - .035 * i, 2.07 - .25 * i))
    # ondas bordadas do lado de fora
    for i, (y, z, r) in enumerate(((-.16, 1.42, .17), (.20, 1.34, .14), (.02, 1.68, .13))): w = .66 + .13 * (1.55 - z) + (.02 if i < 2 else -.03); tubo(f"on{i}", [(cx + w - .0, y + r * (1 - .11 * k) * math.cos(math.radians(200 + 48 * k)), z + r * (1 - .11 * k) * math.sin(math.radians(200 + 48 * k))) for k in range(8)], [.03, .032, .03, .028, .026, .024, .02, .01], n=14, lados=5, tinta=CRE, grupo=LE)
dois(perna); veste(N, "LowerTorso", "LeftUpperLeg", "RightUpperLeg")
fecha(PASTA, "corpo", [(.1, 0, 1.75, 2.6), (.1, 0, 1.75, 2.6, (.9, .8, .1))], textura=1024, clarao=.05)
