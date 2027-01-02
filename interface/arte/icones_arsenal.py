"""Folha 1: armas, escudos, armaduras e acessorios."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estojo import *
novo("IconesArsenal", "fantasia", 5)

with icone("GladioRecruta", 42) as p:                      # gladio curto e largo, cabo de madeira torneada, ja gasto
    lamina(p + "l", 3.3, 1.02, .34, "folha", fio=.30, sulco=.24, lascas=3, pos=(0, 0, 1.25), tinta=ACO)
    caixa(p + "g", (1.55, .62, .34), (0, 0, 1.0), bisel=.10, afinar=(.82, .9), tinta=BRONZE); caixa(p + "g2", (1.05, .70, .16), (0, 0, .92), bisel=.05, tinta=MADEIRA2)
    torno(p + "c", [(.24, 0), (.30, .18), (.22, .34), (.29, .52), (.22, .70), (.28, .92)], 14, suave=5, pos=(0, 0, .02), tinta=MADEIRA); bola_ = torno(p + "p", [(.05, 0), (.36, .16), (.44, .38), (.34, .60), (.1, .72)], 16, suave=6, pos=(0, 0, -.62), tinta=BRONZE)
    gema(p + "j", .17, .14, 8, pos=(0, -.33, 1.17), tinta=gem("#c8503c", .2))
with icone("MachadoCrescente", 34) as p:                   # meia-lua nordica, haste de freixo, bico atras
    tubo(p + "h", [(0, 0, -.6), (.08, 0, 1.2), (-.05, 0, 3.0), (0, 0, 4.9)], [.20, .17, .17, .21], n=14, lados=10, tinta=MADEIRA); enrolar(p + "e", .21, .0, 1.3, 6, .24, tinta=COURO)
    placa(p + "a", [(.1, .42, 1), (.75, .55), (1.25, 1.55, 1), (2.05, .9), (2.25, -.1), (2.0, -1.15), (1.15, -1.75, 1), (.85, -.55), (.1, -.42, 1)], .36, centro=False, suave=4, fio=.42, fio_onde=lambda x, z: (x - 1.25) / .3, miolo=.07, miolo_borda=.16, pos=(0, 0, 3.9), tinta=FERRO)
    chifre(p + "b", (-.1, 0, 3.9), 1.0, .26, (-.9, 0), 0, tinta=FERRO); caixa(p + "o", (.62, .60, .95), (0, 0, 3.42), bisel=.12, tinta=BRONZE); aro(p + "a1", .23, .18, .09, lados=12, pos=(0, 0, 1.42), tinta=BRONZE); chifre(p + "t", (0, 0, 4.75), .55, .2, (0, 0), 0, tinta=BRONZE)
    for i, z in enumerate((3.62, 3.9, 4.18)): rebites(p + f"r{i}", [(0, -.32, z)], .08, tinta=OURO)
with icone("KatanaLunar", 38) as p:                        # lua na guarda, fio claro azulado, cordao lilas
    lamina(p + "l", 4.9, .52, .20, "katana", fio=.36, sulco=0, arquear=.42, pos=(0, 0, 1.55), tinta=tinta("metal", "#7f8fb4", fio="#eef6ff"))
    torno(p + "t", [(.62, 0), (.66, .08), (.62, .16)], 18, pos=(0, 0, 1.40), tinta=BRONZE); aro(p + "t2", .68, .16, .06, lados=18, pos=(0, 0, 1.48), tinta=ESCURO)
    torno(p + "c", [(.21, 0), (.24, .7), (.21, 1.45)], 12, pos=(0, 0, 0), tinta=tinta("tecido", "#e7dfee")); enrolar(p + "e", [.24, .27, .24], .05, 1.38, 7, .12, .06, tinta=tinta("couro", "#4b3f78")); torno(p + "p", [(.26, 0), (.28, .2), (.24, .3)], 12, pos=(0, 0, -.25), tinta=BRONZE)
    placa(p + "lua", CONTORNOS["lua"], .10, tam=(.5, None), bisel=.03, pos=(.0, -.72, 1.42), rot=(-20, 0, 0), tinta=acesa("#bfe9ff"), grupo="luz")
    corda(p + "k", [(.1, -.2, -.1), (.55, -.3, -.3), (.75, -.3, -.9)], .07, tinta=tinta("corda", "#9a7bd6")); torno(p + "f", [(.05, 0), (.2, -.1), (.26, -.6), (.1, -.7)][::-1], 10, pos=(.76, -.3, -.85), tinta=tinta("pelo", "#8d6fd0"))
with icone("LancaTempestade", 40) as p:                    # ponta que se abre em raio, com nervo aceso
    tubo(p + "h", [(0, 0, -1.6), (.04, 0, .6), (-.04, 0, 2.2), (0, 0, 3.4)], [.13, .15, .14, .18], n=12, lados=9, tinta=tinta("madeira", "#4c4a66")); enrolar(p + "e", .17, .3, 1.5, 6, .2, tinta=tinta("couro", "#3d5f8a"))
    lamina(p + "l", 2.5, 1.0, .32, [(0, .30, .30), (.16, .95, .95), (.30, .55, .55), (.55, .72, .72), (1, .02, .02)], fio=.32, sulco=.26, pos=(0, 0, 3.5), tinta=tinta("metal", "#7c8fc4", fio="#eaf4ff", miolo="#3d4a7c"))
    for s in (1, -1): placa(p + f"r{s}", CONTORNOS["raio"], .16, tam=(.62, None), bisel=.03, fio=.12, pos=(s * .78, 0, 3.95), rot=(0, s * 24, 0), tinta=BRONZE)
    placa(p + "n", CONTORNOS["raio"], .46, tam=(.34, None), bisel=.03, pos=(0, 0, 4.35), tinta=acesa("#9fd4ff"), grupo="luz")
    torno(p + "c", [(.2, 0), (.36, .1), (.30, .4), (.22, .6)], 12, pos=(0, 0, 3.05), tinta=BRONZE); torno(p + "b", [(.05, 0), (.2, .3), (.16, .5)], 10, pos=(0, 0, -2.0), tinta=BRONZE)
    for i, (x, c) in enumerate(((.3, 1.1), (.42, .8))): faixa(p + f"f{i}", [(.1, -.1, 3.1), (.35 + x, -.2, 2.9 - i * .15), (.6 + x, -.1, 2.3), (.5 + x + c * .3, -.15, 1.9 - c * .3)], .22, .04, lado=(0, 1, .2), tinta=tinta("tecido", "#4d83c9"))
with icone("MarteloColosso", 36) as p:                     # bloco de pedra lavanda trincado, aceso por dentro
    tubo(p + "h", [(0, 0, -.9), (.05, 0, 1), (0, 0, 2.9)], [.22, .2, .24], n=10, lados=10, tinta=MADEIRA2); enrolar(p + "e", .25, -.5, .9, 6, .25, tinta=COURO); torno(p + "p", [(.2, 0), (.42, .15), (.34, .42), (.2, .5)], 10, pos=(0, 0, -1.25), tinta=BRONZE)
    b = pedra(p + "m", (3.2, 1.55, 1.6), (0, 0, 2.7), cortes=22, quadrada=.75, bisel=.09, tinta=LAVANDA)
    for s in (1, -1): caixa(p + f"q{s}", (.42, 1.75, 1.78), (s * 1.02, 0, 2.62), bisel=.10, tinta=BRONZE); rebites(p + f"r{s}", [(s * 1.02, -.88, z) for z in (2.85, 3.5, 4.15)], .10, tinta=OURO); chifre(p + f"c{s}", (s * .55, 0, 4.2), .6, .2, (s * .35, 0), 0, tinta=OSSO)
    rachadura(p + "x", b, [(-.5, 4.0), (-.1, 3.5), (.25, 3.3), (.45, 2.9)], .22, 4, cor="#2b2140", brilho="#ffb347", grupo_brilho="luz"); rachadura(p + "x2", b, [(-.55, 2.95), (-.2, 3.1), (.0, 3.5)], .14, 2, cor="#2b2140", brilho="#ffb347", grupo_brilho="luz")
with icone("ArcoEspiritual", 28) as p:                     # galhada clara, corda de luz, flecha pronta
    P = [(1.5, 0, -2.9), (.95, 0, -2.5), (.25, 0, -1.5), (-.25, 0, -.45), (-.25, 0, .45), (.25, 0, 1.5), (.95, 0, 2.5), (1.5, 0, 2.9)]; tubo(p + "a", P, [.05, .13, .20, .24, .24, .20, .13, .05], n=26, lados=9, achatar=.8, tinta=tinta("madeira", "#d9cfe4"))
    for s in (1, -1):
        for i, (z, c) in enumerate(((1.35, .95), (2.1, .7))): chifre(p + f"g{s}{i}", (.15 + i * .5, 0, s * z), .05, .12, (0, 0), 0, tinta=OSSO); tubo(p + f"k{s}{i}", [(.15 + i * .45, 0, s * z), (-.25 + i * .4, 0, s * (z + c * .5)), (-.3 + i * .5, 0, s * (z + c))], [.13, .09, .02], n=8, lados=7, tinta=tinta("madeira", "#e9e1f0"))
        cristal(p + f"cr{s}", .75, .17, 6, pos=(1.0, -.05, s * 2.35 - .3), rot=(0, s * 50, 0), tinta=tinta("cristal", LILAS_, aceso=.6))
    enrolar(p + "e", .27, -.55, .55, 6, .17, pos=(-.25, 0, 0), tinta=tinta("couro", "#5a4a8c")); tubo(p + "s", [(1.5, 0, -2.85), (1.5, 0, 0), (1.5, 0, 2.85)], .045, n=4, lados=6, tinta=acesa("#d9c2ff"), grupo="luz")
    tubo(p + "f", [(1.75, -.12, 0), (-1.5, -.12, 0)], .07, n=3, lados=7, tinta=MADEIRA); cristal(p + "pt", .95, .24, 5, ponta=.6, pos=(-1.35, -.12, 0), rot=(0, -90, 0), tinta=tinta("cristal", LILAS_, aceso=.7))
    for s in (1, -1): placa(p + f"pn{s}", [(0, 0, 1), (.7, 0, 1), (.95, .36, 1), (.25, .32, 1)], .05, centro=False, bisel=.01, pos=(1.05, -.12, 0), rot=(0 if s > 0 else 180, 0, 0), tinta=tinta("pena", "#cdb6f2"))
with icone("LaminaPrimeiro", 40) as p:                     # a espada do primeiro gladiador: asas de ouro e sulco de luz
    lamina(p + "l", 4.5, 1.1, .36, "heroi", fio=.32, sulco=.30, pos=(0, 0, 1.55), tinta=tinta("metal", "#e9e2d0", fio="#ffffff", miolo="#8a6a36")); placa(p + "s", [(-.11, 0, 1), (.11, 0, 1), (.05, 2.9, 1), (-.05, 2.9, 1)], .40, centro=False, bisel=.02, pos=(0, 0, 1.75), tinta=acesa("#7ff3ff"), grupo="luz")
    for s in (1, -1):
        for i, (c, a, z) in enumerate(((1.75, 62, 1.35), (1.45, 82, 1.2), (1.05, 102, 1.05))): placa(p + f"a{s}{i}", [(-.2, 0, 1), (.2, 0, 1), (.24, c * .6), (.04, c, 1), (-.16, c * .7)], .20 - .03 * i, centro=False, suave=3, bisel=.04, fio=.08, pos=(s * .15, -.02 * i, z), rot=(0, s * a, 0), tinta=OURO)
    caixa(p + "g", (.9, .66, .66), (0, 0, .98), bisel=.14, tinta=OURO); gema(p + "j", .30, .22, 8, pos=(0, -.34, 1.3), tinta=gem(CIANO)); torno(p + "c", [(.2, 0), (.25, .5), (.2, 1.05)], 12, pos=(0, 0, 0), tinta=tinta("couro", "#f0e6d2")); enrolar(p + "e", [.23, .27, .23], .05, 1.0, 5, .10, .05, tinta=OURO)
    torno(p + "p", [(.12, 0), (.40, .2), (.44, .42), (.2, .66)], 8, pos=(0, 0, -.6), facetado=True, tinta=OURO); cristal(p + "k", .5, .16, 6, pos=(0, 0, -.55), rot=(0, 180, 0), tinta=tinta("cristal", CIANO, aceso=.6))

with icone("EscudoStonehaven", 0, (.30, -1, .10)) as p:    # escudo redondo nordico: tabuas pintadas, umbo de ferro
    for i in range(6): x = -1.75 + .7 * i; h = math.sqrt(max(.2, 2.02 ** 2 - x * x)); caixa(p + f"t{i}", (.69, .22, 2 * h), (x, .02 * (i % 2), -h), bisel=.05, tinta=tinta("madeira", "#a54a3c" if i in (0, 1, 4, 5) else "#d9c49a"))
    aro(p + "b", 2.05, .36, .16, lados=36, pos=(0, 0, 0), rot=(90, 0, 0), bisel=.05, tinta=FERRO); torno(p + "u", [(.02, .62), (.34, .54), (.60, .28), (.72, .06), (.92, .0)][::-1], 20, suave=5, pos=(0, -.1, 0), rot=(90, 0, 0), tinta=FERRO); rebites(p + "ru", [(math.cos(math.radians(a)) * .84, -.18, math.sin(math.radians(a)) * .84) for a in range(0, 360, 60)], .09, tinta=OURO)
    rebites(p + "rb", [(math.cos(math.radians(a)) * 2.05, -.2, math.sin(math.radians(a)) * 2.05) for a in range(0, 360, 30)], .10, tinta=OURO)
    for a in (45, 135, 225, 315): q = placa(p + f"f{a}", [(-.14, 0, 1), (.14, 0, 1), (.24, .7), (0, 1.05, 1), (-.24, .7)], .10, centro=False, suave=2, bisel=.03, pos=(0, 0, 0), tinta=FERRO); mover(q, pos=(0, -.16, .82)); mover(q, rot=(0, a, 0))
with icone("EscudoDraconico", 0, (.34, -1, .12)) as p:     # escamas verdes, chifres e um olho que ainda olha
    E = placa(p + "e", "escudo", .50, tam=(3.3, None), bisel=.10, suave=3, tinta=tinta("escama", "#3f7d6a", tamanho=.42, cor2="#a8e0b0")); placa(p + "b", "escudo", .34, tam=(3.75, None), bisel=.10, suave=3, pos=(0, .14, 0), tinta=BRONZE)
    for s in (1, -1): chifre(p + f"c{s}", (s * 1.35, 0, 1.45), 1.5, .32, (s * .75, 0), 5, tinta=OSSO); chifre(p + f"d{s}", (s * 1.6, -.05, .2), .5, .2, (s * .5, 0), 0, tinta=OSSO)
    decalque(p + "o", [(-.62, 0, 1), (0, .34), (.62, 0, 1), (0, -.34)], E, (0, .35), esp=.14, suave=3, tinta=BRONZE); gema(p + "j", .36, .24, 10, (1, .8), pos=(0, -.38, .35), tinta=gem(DOURADA, .7)); placa(p + "pu", [(-.07, 0, 1), (0, .28, 1), (.07, 0, 1), (0, -.28, 1)], .1, pos=(0, -.62, .35), bisel=.01, tinta=tinta("olho", "#2a1420"))
    for i, (z, r) in enumerate(((1.25, .30), (-.5, .26), (-1.1, .22), (-1.6, .17))): chifre(p + f"s{i}", (0, -.2, z), .1, r, (0, -.55), 0, tinta=OSSO)

with icone("ElmoGladiador", 0, (.55, -1, .16)) as p:       # elmo de arena: viseira em T, aba e crista vermelha
    H = casco(p + "h", [(-1.28, 1.5, 2.3, -.15, 2.6), (-1.05, 2.05, 2.7, .0, 2.5), (-.3, 2.35, 3.0, .12, 2.3), (.5, 2.25, 2.9, .16, 2.3), (1.1, 1.5, 2.2, .2, 2.2)], "y", 24, tinta=BRONZE)
    escavar(H, [(-.78, .62, 1), (.78, .62, 1), (.78, .18), (.22, .02, 1), (.17, -1.3, 1), (-.17, -1.3, 1), (-.22, .02, 1), (-.78, .18)], (0, .1), fundo=.35, buraco="#1a1220")
    for s in (1, -1): placa(p + f"b{s}", [(.0, 0, 1), (.95, .28), (1.0, .1), (.1, -.28, 1)], .16, centro=False, suave=3, bisel=.04, pos=(s * .08, -1.27, .86), rot=(0, 0 if s > 0 else 180, 0) if s > 0 else (0, 0, 0), tinta=OURO) if s > 0 else placa(p + "b-", [(0, 0, 1), (-.95, .28), (-1.0, .1), (-.1, -.28, 1)], .16, centro=False, suave=3, bisel=.04, pos=(-.08, -1.27, .86), tinta=OURO)
    aro(p + "aba", 1.13, .22, .18, lados=24, pos=(0, .02, -1.16), tinta=OURO); faixa(p + "fx", [(0, -1.24, .95), (0, -1.02, 1.42), (0, -.2, 1.68), (0, .6, 1.62), (0, 1.22, 1.0)], .42, .14, tinta=OURO)
    placa(p + "cr", [(-1.35, 1.15, 1), (-1.75, 1.75), (-1.2, 2.45), (-.2, 2.95), (.9, 2.8), (1.75, 2.0), (2.05, .9), (1.95, -.3, 1), (1.5, .6), (1.0, 1.3), (.3, 1.62), (-.6, 1.55)], .46, centro=False, suave=4, bisel=.09, rot=(0, 0, 90), tinta=tinta("pelo", "#c03a36", cor2="#f08a5c", eixo="z"))
    gema(p + "j", .2, .16, 8, pos=(0, -1.3, 1.16), tinta=gem("#d8503c", .3)); rebites(p + "r", [(s * 1.0, -.72, z) for s in (1, -1) for z in (-.35, -.8)], .09, normal=[(s * .8, -.6, 0) for s in (1, -1) for z in (0, 1)], tinta=OURO)
with icone("PeitoralBronze", 0, (.40, -1, .12)) as p:      # couraca de musculos com saiote de couro
    organico(p + "t", [bola((0, 0, 1.55), (1.25, .68, 1.0)), bola((0, 0, .55), (.98, .58, .85)), par(bola((.56, -.38, 1.72), (.60, .36, .46))), par(bola((.30, -.50, .95), (.26, .16, .20))), par(bola((.30, -.50, .52), (.25, .15, .20))), par(bola((1.05, .02, 2.15), (.42, .46, .34))), tirar(bola((0, -.05, 2.75), (.62, .6, .55))), par(tirar(bola((1.62, 0, 1.55), (.48, .6, .72))))], mistura=.14, triangulos=1900, tinta=BRONZE)
    aro(p + "c", 1.06, .32, .12, lados=22, pos=(0, 0, .0), tinta=COURO2); gema(p + "j", .2, .15, 8, pos=(0, -.76, 2.02), tinta=gem("#d8503c", .3)); placa(p + "fi", "escudo", .14, tam=(.55, None), bisel=.04, pos=(0, -1.16, .0), tinta=OURO)
    for i in range(7):
        a = math.radians(-165 + 25 * i); x, y = math.cos(a) * 1.02, math.sin(a) * .72; q = placa(p + f"s{i}", [(-.19, 0, 1), (.19, 0, 1), (.20, -.95, 1), (0, -1.2, 1), (-.20, -.95, 1)], .10, centro=False, bisel=.03, tinta=COURO); mover(q, rot=(0, 0, math.degrees(a) + 90), pos=(x, y, -.05)); rebites(p + f"r{i}", [(x * 1.07, y * 1.10 - .03, -.95)], .08, normal=(math.cos(a), math.sin(a), 0), tinta=OURO)
    for s in (1, -1): torno(p + f"o{s}", [(.02, .46), (.36, .36), (.55, .06), (.56, -.08)][::-1], 14, suave=4, pos=(s * 1.18, 0, 2.05), rot=(0, s * 38, 0), tinta=FERRO)
with icone("BracadeirasCouro", 0, (.5, -1, .35)) as p:     # par de bracadeiras, uma de pe e outra deitada
    def braco(k, pos, rot):
        L = [torno(p + k, [(.52, 0), (.62, .5), (.78, 1.5), (.86, 1.9)], 18, suave=4, oco=True, tinta=COURO), aro(p + k + "a", .56, .24, .08, lados=18, pos=(0, 0, .12), tinta=FERRO), aro(p + k + "b", .87, .26, .09, lados=18, pos=(0, 0, 1.78), tinta=FERRO)]
        L += [aro(p + k + f"c{i}", .60 + .07 * i, .16, .07, lados=18, pos=(0, 0, .55 + .42 * i), tinta=COURO2) for i in range(3)] + [caixa(p + k + f"f{i}", (.30, .12, .26), (0, -.68 - .07 * i, .42 + .42 * i), bisel=.04, tinta=BRONZE) for i in range(3)]; mover(L, rot=rot, pos=pos)
    braco("A", (-.75, 0, 0), (0, -6, 0)); braco("B", (.55, -.55, .78), (0, 66, -24))
with icone("GrevasFerro", 0, (.6, -1, .18)) as p:          # botas de ferro com joelheira pontuda
    for s in (1, -1):
        L = [organico(p + f"g{s}", [capsula((0, 0, .1), (0, .05, 2.0), .44, .60), capsula((0, -.05, -.25), (0, -.95, -.38), .42, .34), apoiar(-.72)], mistura=.18, triangulos=700, tinta=COURO2)]
        L += [chapa(p + f"c{s}", lambda u, v: ((.56 + .12 * v) * math.sin((u - .5) * 3.3), -(.58 + .12 * v) * math.cos((u - .5) * 3.3) + .02, .15 + 1.75 * v + .22 * math.cos((u - .5) * 3.3) * v), 12, 4, .13, tinta=FERRO), placa(p + f"j{s}", [(0, 1.0, 1), (.42, .45), (.36, -.2), (0, -.5, 1), (-.36, -.2), (-.42, .45)], .26, suave=3, bisel=.10, pos=(0, -.74, 2.1), rot=(-8, 0, 0), tinta=ACO)]
        L += [faixa(p + f"q{s}", [(0, -.66, .25), (0, -.70, .9), (0, -.76, 1.5)], .16, .12, tinta=BRONZE)] + [chapa(p + f"p{s}{i}", lambda u, v, i=i: ((.44 - .03 * i) * math.sin((u - .5) * 3.0), -.35 - .30 * i - .26 * v, -.30 + (.36 - .05 * i) * math.cos((u - .5) * 3.0) - .10 * v - .03 * i), 8, 2, .09, tinta=FERRO) for i in range(3)] + [aro(p + f"a{s}{i}", r, .17, .08, lados=16, pos=(0, .03, z), tinta=COURO) for i, (z, r) in enumerate(((.45, .56), (1.35, .64)))]
        mover(L, rot=(0, 0, s * 9), pos=(s * .78, .30 * s, 0))
with icone("MantoBrumas", 0, (.55, -1, .12)) as p:         # capa que se abre com o vento, capuz e broche de lua
    def f(u, v): a = (u - .5) * 2; w = .62 + 1.25 * v ** .9; return (a * w + .55 * v * v, .42 - .62 * (1 - a * a) * (1 - .5 * v) + .16 * math.cos(a * 8 + 1) * v + .5 * v * v, 2.3 - 3.5 * v + .25 * math.cos(a * 8) * v ** 3 + .25 * a * v)
    chapa(p + "c", f, 36, 9, .11, tinta=tinta("tecido", "#56659f", fio="#e2c477")); organico(p + "cz", [bola((0, .1, 2.85), (.80, .78, .86)), capsula((0, .35, 3.3), (0, .95, 3.15), .42, .08), bola((0, 0, 2.25), (.98, .72, .42)), tirar(bola((0, -.72, 2.85), (.56, .75, .66)), cor="#231c38")], mistura=.14, triangulos=1100, tinta=tinta("pele", "#4b588f", manchas=[]))
    rosca_ = aro(p + "g", .96, .34, .20, lados=20, pos=(0, -.02, 2.0), tinta=tinta("pelo", "#d9d3e6")); pelagem(p + "pl", rosca_, 34, para=(0, 0, -1), comp=.52, larg=.34, levantar=.22, tinta=tinta("pelo", "#cfc8de", cor2="#ffffff"))
    torno(p + "b", [(.05, .2), (.34, .18), (.42, .08), (.38, 0)][::-1], 16, pos=(0, -1.02, 2.0), rot=(90, 0, 0), tinta=OURO); placa(p + "l", CONTORNOS["lua"], .10, tam=(.36, None), bisel=.02, pos=(0, -1.25, 2.0), tinta=acesa("#bfe9ff"), grupo="luz")
with icone("AnelCobre", 0, (.55, -1, .55)) as p:           # aro martelado com garra e pedra
    argola(p + "a", 1.25, .24, pos=(0, 0, 0), lados=30, sec=10, tinta=tinta("ouro", "#c8764a")); torno(p + "s", [(.34, 0), (.60, .22), (.66, .42), (.52, .5)], 10, pos=(0, 0, 1.28), tinta=tinta("ouro", "#c8764a"))
    for a in range(0, 360, 60): q = graus(a, .52); chifre(p + f"g{a}", (q.x, q.y, 1.62), .42, .10, (-q.x * .35, -q.y * .35), 0, lados=6, tinta=tinta("ouro", "#e0965f"))
    g1 = gema(p + "j", .56, .60, 8, pos=(0, 0, 0), tinta=gem("#4fb7a0", .4)); mover(g1, rot=(-90, 0, 0), pos=(0, 0, 1.72))
    for s in (1, -1): gema(p + f"k{s}", .15, .12, 6, pos=(s * .82, -.24, .98), rot=(0, s * 40, 0), tinta=gem("#f0d9a0", .3))
with icone("AmuletoLunar", 0, (.25, -1, .08)) as p:        # lua de prata que segura uma gota acesa
    corrente(p + "c", [(-1.5, .1, 2.3), (-1.2, 0, 1.2), (-.55, -.05, .35), (0, -.1, .1), (.55, -.05, .35), (1.2, 0, 1.2), (1.5, .1, 2.3)], .40, .075, tinta=ACO); argola(p + "a", .24, .08, (0, -.1, -.1), tinta=ACO)
    placa(p + "l", [(.55, 1.15, 1), (-.45, 1.05), (-1.15, .2), (-1.05, -.75), (-.3, -1.25), (.75, -1.0, 1), (.05, -.72), (-.38, -.1), (-.2, .62)], .30, centro=False, suave=5, bisel=.08, fio=.14, pos=(.18, 0, -1.55), tinta=tinta("metal", "#c3cbe4", fio="#ffffff")); torno(p + "h", [(.1, 0), (.2, .1), (.1, .26)], 8, pos=(0, -.05, -.55), tinta=ACO)
    g2 = torno(p + "g", [(.02, 0), (.34, .30), (.42, .58), (.26, .95), (.03, 1.3)], 10, facetado=True, pos=(.38, -.1, -2.15), tinta=tinta("cristal", CIANO, aceso=.7)); tubo(p + "f", [(.1, -.08, -.55), (.3, -.1, -.7), (.38, -.1, -.9)], .05, n=5, lados=6, tinta=ACO)
    for i, (x, z) in enumerate(((-.62, -1.05), (-.72, -1.55), (-.52, -2.05))): gema(p + f"s{i}", .11, .08, 6, pos=(x, -.16, z), tinta=gem("#bfe9ff", .5))
revela(PASTA)
