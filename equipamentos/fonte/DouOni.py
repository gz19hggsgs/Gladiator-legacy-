"""Dou do Oni Carmesim: a barriga também morde."""
# IDEIA     a armadura do general tinha fome; o ferreiro desistiu de fechar a boca e so colocou dentes melhores
# SILHUETA  ombreiras retangulares enormes em laminas, boca com presas na barriga, corda sagrada na cintura
# CORES     60 laca carmesim | 30 preto, cordao creme | 10 ouro, presas
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("DouOni", "fantasia", 199); N = "DouOni"; T, L = N + "_UpperTorso", N + "_LowerTorso"
LC = tinta("pintura", "#a8242c", fio="#f08a6a"); PT = tinta("pintura", "#2a2530", fio="#7b6f92"); OU = tinta("ouro", "#e9b649"); CH = tinta("osso", "#f4e8cc", cor2="#8a5f4a"); CDA = tinta("corda", "#f0e2c0"); CRE = tinta("tecido", "#f0e2c0")
manga("bas", "UpperTorso", [(2.61, 1.0, 1.0, .56, .56), (3.0, 1.0, 1.0, .575, .575), (3.95, 1.0, 1.0, .575, .575), (4.24, .98, .98, .54, .54), (4.335, .92, .92, .49, .49)], r=.14, ri=.14, bisel=.02, tinta=PT)
# laminas do peito e das costas, com costura creme
for s in (-1, 1):
    for i in range(4): z = 2.70 + .22 * i; placa(f"la{s}{i}", [(-.92, 0, 1), (.92, 0, 1), (.90, .24, 1), (-.90, .24, 1)], .10, centro=False, bisel=.025, pos=(0, s * (.60 - .012 * i), z), rot=(-s * 5 * 0, 0, 0), tinta=LC) if s > 0 or i < 1 else None
    for i in range(3 if s > 0 else 0):
        for k, x in enumerate((-.72, -.43, -.14, .14, .43, .72)): placa(f"ct{s}{i}{k}", [(-.035, -.07, 1), (.035, -.07, 1), (.035, .07, 1), (-.035, .07, 1)], .03, centro=False, bisel=.004, pos=(x, s * .655, 2.92 + .22 * i), tinta=CRE, grupo=T)
pl = placa("pei", [(-.84, 0, 1), (.84, 0, 1), (.92, .30), (.78, .56, 1), (.40, .62), (.26, .50), (-.26, .50), (-.40, .62), (-.78, .56, 1), (-.92, .30)], .16, centro=False, suave=2, bisel=.045, pos=(0, -.60, 3.62), tinta=LC, grupo=T)
placa("peo", [(-.84, 0, 1), (.84, 0, 1), (.84, .07, 1), (-.84, .07, 1)], .20, centro=False, bisel=.02, pos=(0, -.60, 3.60), tinta=OU, grupo=T)
# tres ondas de ouro no peito
esp = lambda cx, cz, r, g: [(cx + r * (1 - .11 * k) * math.cos(math.radians(g + 48 * k)), -.70, cz + r * (1 - .11 * k) * math.sin(math.radians(g + 48 * k))) for k in range(8)]
for i, (x, z, r, g) in enumerate(((-.48, 3.90, .17, 200), (0.0, 3.86, .15, 200), (.48, 3.90, .17, 200))): tubo(f"on{i}", esp(x, z, r, g), [.04, .042, .04, .038, .034, .03, .024, .012], n=14, lados=5, tinta=OU, grupo=T)
# boca do oni na barriga
organico("boc", [capsula((-.62, -.60, 3.30), (.62, -.60, 3.30), .13, .13), capsula((-.58, -.60, 2.82), (.58, -.60, 2.82), .14, .14), capsula((-.72, -.58, 3.22), (-.66, -.58, 2.90), .13, .13), capsula((.72, -.58, 3.22), (.66, -.58, 2.90), .13, .13), bola((-.13, -.68, 3.42), (.12, .11, .09)), bola((.13, -.68, 3.42), (.12, .11, .09)), bola((0, -.68, 2.74), (.22, .12, .10)), bloco((0, -.56, 3.06), (1.2, .10, .5), .04)], mistura=.06, triangulos=760, tinta=tinta("pele", "#a8242c", manchas=[mancha((0, -.60, 3.06), (.60, .12, .17), "#3a0d14")]), grupo=T)
for s in (1, -1):
    garra(f"pa{s}", (s * .46, -.64, 2.84), (s * .52, -.80, 3.36), .10, (s * .05, -.03, 0), n=6, lados=7, tinta=CH, grupo=T); garra(f"pb{s}", (s * .28, -.66, 3.24), (s * .28, -.74, 2.94), .07, lados=6, tinta=CH, grupo=T); garra(f"pc{s}", (s * .10, -.66, 3.24), (s * .10, -.72, 3.06), .055, lados=6, tinta=CH, grupo=T); garra(f"pd{s}", (s * .17, -.66, 2.88), (s * .17, -.72, 3.05), .055, lados=6, tinta=CH, grupo=T)
faixa("lin", [(-.02, -.58, 2.98), (.02, -.76, 2.96), (.05, -.86, 2.80), (.08, -.84, 2.58)], .20, .06, lado=(1, 0, 0), tinta=tinta("pele", "#e0607c"), grupo=T)
# gola, alcas e no de cordao atras
cupula("gol", "UpperTorso", [(4.25, .70, .54, .54, 3), (4.35, .74, .58, .60, 3), (4.46, .66, .50, .52, 3), (4.38, .58, .42, .44, 3)], n=18, bisel=.015, tinta=LC)
for s in (1, -1): faixa(f"al{s}", [(s * .68, .58, 3.72), (s * .68, .46, 4.28), (s * .68, 0, 4.39), (s * .68, -.46, 4.28), (s * .66, -.62, 4.08)], .28, .08, lado=(1, 0, 0), bisel=.02, tinta=PT, grupo=T); torno(f"to{s}", [(.01, -.16), (.07, -.10), (.07, .10), (.01, .16)], 8, pos=(s * .66, -.70, 4.06), rot=(0, 90, 0), tinta=OU, grupo=T); tubo(f"lc{s}", [(0, .68, 3.66), (s * .22, .74, 3.80), (s * .30, .72, 3.64), (s * .12, .72, 3.58), (0, .70, 3.64)], .035, n=12, lados=5, tinta=CDA, grupo=T); torno(f"bo{s}", [(.03, -.36), (.075, -.32), (.05, -.03), (.03, 0)], 7, pos=(s * .10, .72, 3.56), rot=(0, s * 12, 0), tinta=tinta("pelo", "#f0e2c0", cor2="#ffffff"), grupo=T)
torno("no", [(.01, -.09), (.09, 0), (.01, .09)], 8, pos=(0, .72, 3.66), tinta=OU, grupo=T)
# ombreiras (sode) em laminas, uma delas com uma flecha quebrada
def sode():
    g = N + "_LeftUpperArm"; cx = 1.472; manga("sb", "LeftUpperArm", [(3.56, .50, .54, .54, .54), (4.20, .50, .555, .55, .55), (4.28, .46, .49, .49, .49)], r=.15, bisel=.025, tinta=PT)
    for i in range(5): z = 4.24 - .26 * i; q = placa(f"so{i}", [(-.62, 0, 1), (.62, 0, 1), (.66, -.30, 1), (-.66, -.30, 1)], .09, centro=False, bisel=.025, tinta=LC if i % 2 == 0 else PT, grupo=g); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -12, 0), pos=(cx + .60 + .045 * i, 0, z))
    for i in range(4):
        for k, y in enumerate((-.45, -.15, .15, .45)): q = placa(f"sc{i}{k}", [(-.04, -.07, 1), (.04, -.07, 1), (.04, .07, 1), (-.04, .07, 1)], .03, centro=False, bisel=.004, tinta=CRE, grupo=g); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -12, 0), pos=(cx + .695 + .05 * i, y, 4.00 - .26 * i))
    q = placa("st", [(-.64, -.06, 1), (.64, -.06, 1), (.58, .12), (0, .17), (-.58, .12)], .12, centro=False, suave=2, bisel=.03, tinta=OU, grupo=g); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -12, 0), pos=(cx + .585, 0, 4.25))
    tubo("sl", [(cx + .58, 0, 4.36), (cx + .30, 0, 4.44), (cx - .10, 0, 4.36), (cx - .30, 0, 4.26)], .045, n=8, lados=6, tinta=CDA, grupo=g); q = placa("se", "lua", .05, tam=(.30, None), bisel=.012, tinta=OU, grupo=g); mover(q, rot=(0, -90, 0)); mover(q, rot=(0, 0, 90)); mover(q, rot=(0, -12, 0), pos=(cx + .70, 0, 4.10))
dois(sode)
g = N + "_RightUpperArm"; d = Vector((-1, -.30, .35)).normalized(); p = Vector((-1.472 - .70, .26, 3.52)); tubo("fl", [(p - d * .05)[:], (p + d * .50)[:]], .03, n=2, lados=6, ponta="reta", tinta=MADEIRA, grupo=g); garra("fk", p + d * .48, p + d * .60 + Vector((0, 0, .03)), .03, lados=5, tinta=MADEIRA, grupo=g)
# corda sagrada, guizos e saia de placas (kusazuri)
manga("cin", "LowerTorso", [(2.42, 1.005, 1.005, .57, .57), (2.62, 1.005, 1.005, .57, .57)], r=.13, ri=.13, bisel=.02, tinta=PT); CC = cantos(1.0, 1.0, .62, .62, .16, .16, 3); tubo("shi", [(x, y, 2.50 + .0 * i) for i, (x, y) in enumerate(CC)], .10, n=48, lados=7, fechado=True, aneis=40, fundo_anel=.16, tinta=CDA, grupo=L)
for i, (x, y) in enumerate(((-.50, -.72), (.50, -.72), (0, .72))): torno(f"gu{i}", [(.01, -.11), (.09, -.05), (.10, .02), (.05, .09), (.02, .12)], 9, pos=(x, y, 2.34), tinta=OU, grupo=L)
for s in (-1, 1):
    for i, x in enumerate((-.68, 0, .68)):
        for j in range(2): q = placa(f"ku{s}{i}{j}", [(-.29, 0, 1), (.29, 0, 1), (.31, -.26, 1), (-.31, -.26, 1)], .07, centro=False, bisel=.02, tinta=LC if j == 0 else PT, grupo=L); mover(q, rot=(s * 9, 0, 0), pos=(x, s * (.58 + .035 * j), 2.42 - .23 * j))
        for k in (-1, 1): q = placa(f"kc{s}{i}{k}", [(-.035, -.07, 1), (.035, -.07, 1), (.035, .07, 1), (-.035, .07, 1)], .03, centro=False, bisel=.004, tinta=CRE, grupo=L); mover(q, rot=(s * 9, 0, 0), pos=(x + .16 * k, s * .672, 2.20))
veste(N, "UpperTorso", "LowerTorso", "LeftUpperArm", "RightUpperArm")
fecha(PASTA, "corpo", [(0, 0, 3.3, 3.3), (.4, 0, 3.4, 3.4, (1, .9, .2))], textura=1024, clarao=.05, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
