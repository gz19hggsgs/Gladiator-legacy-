"""Cajado do Ninho do Dragonete: galho vivo com um inquilino."""
# IDEIA     um dragonete fez ninho no cajado de um druida que dormiu demais; agora ele choca o ovo e ninguem tem coragem de tirar
# SILHUETA  galho que abre em forquilha, ninho torto, dragao enrolado com a asa aberta e a cauda descendo pelo cabo
# CORES     60 madeira viva #7a5a43 | 30 dragao laranja-queimado, musgo | 10 ovo verde-agua aceso
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("CajadoDragonete", "fantasia", 109); N = "CajadoDragonete"; Z = 5.35; OV = "#7dffd0"
MA = tinta("madeira", "#7d5d45", veio=1.4, cor2="#4b382d"); MU = tinta("grama", "#6f9144"); DR = tinta("pele", "#d8642e", manchas=[mancha((0, 0, 0), .001, "#ffd28a")]); DRE = tinta("escama", "#d8642e", tamanho=.10, cor2="#ffc274"); BAR = tinta("osso", "#ffe0a6"); ESP = tinta("pintura", "#8c2f35")
H = [(.08, 0, .10), (-.10, 0, 1.3), (.12, 0, 2.7), (-.06, 0, 4.0), (0, 0, 4.95)]; tubo("gal", H, [.10, .14, .13, .15, .20], n=22, lados=9, ponta="reta", tinta=MA)
# forquilha que segura o ninho, mais um galho seco com folhas
for i, q in enumerate((((0, 0, 4.75), (.55, .05, 5.05), (.78, .05, 5.60), (.66, .02, 6.05)), ((0, 0, 4.75), (-.50, -.10, 5.0), (-.80, -.08, 5.55), (-1.02, 0, 6.25), (-.90, 0, 6.75)), ((0, 0, 4.8), (.05, .50, 5.08), (.02, .74, 5.52)), ((0, 0, 4.8), (.08, -.46, 5.02), (.02, -.68, 5.36)))): tubo(f"fo{i}", q, [.16, .12, .085, .05, .02][:len(q) - 1] + [.025], n=12, lados=7, ponta="fina", tinta=MA)
garra("gs", (-.86, -.04, 5.72), (-1.34, .0, 6.02), .06, (0, 0, -.05), lados=6, tinta=MA)
for i, (p, r, g, c) in enumerate((((-.91, 0, 6.72), 10, 200, .36), ((-.91, 0, 6.70), -35, 20, .34), ((-1.32, 0, 6.02), 20, 250, .32), ((-1.30, 0, 6.02), 0, 160, .28), ((.66, 0, 6.02), -20, 60, .30), ((.66, 0, 6.02), 15, 330, .26), ((-.02, -.13, 1.9), 30, 20, .28))): q = folha(f"fl{i}", c, .17, .035, cair=.25, tinta=tinta("folha", "#7fa043", cor2="#dbe88c", nervura=2)); mover(q, rot=(r, 0, g), pos=p)
# ninho: aneis de gravetos tortos e musgo
for i, (r, z, g, n_) in enumerate(((.50, -.10, .085, 11), (.60, .04, .10, 12), (.66, .18, .085, 12))): tubo(f"ni{i}", [(r * math.cos(a) * (1 + .05 * math.sin(a * 3 + i)), r * math.sin(a), Z + z + .04 * math.sin(a * 2 + i * 2)) for a in np.linspace(0, math.tau, n_, endpoint=False)], g, n=18, lados=6, fechado=True, tinta=tinta("madeira", ("#9b7a50", "#b08d5c", "#8d6d48")[i]))
torno("nif", [(.02, -.24), (.36, -.20), (.54, .02), (.02, .06)], 12, pos=(0, 0, Z), tinta=MU)
R_ = random_ = np.random.default_rng(5)
for i in range(13): a = 360 / 13 * i + R_.uniform(-9, 9); p = graus(a, .60, Z + R_.uniform(-.02, .2)); t = graus(a + 90 * (1 if i % 2 else -1) + R_.uniform(-25, 25), 1, R_.uniform(-.1, .55)); tubo(f"gv{i}", [(p - t * .22)[:], (p + t * .30)[:]], [.035, .018], n=2, lados=5, ponta="fina", tinta=tinta("madeira", "#a8855a" if i % 3 else "#6f5440"))
# ovo aceso com pintas
q = torno("ovo", [(.01, 0), (.20, .06), (.30, .24), (.25, .46), (.12, .62), (.01, .67)], 12, suave=2, pos=(.10, -.08, Z + .02), rot=(-6, 10, 0), tinta=acesa(OV), grupo=N + "Luz")
# dragonete: corpo enrolado em volta do ovo, cabeca apoiada na beira, cauda descendo
C_ = [(-.06, .30, Z + .30), (-.38, .10, Z + .30), (-.44, -.22, Z + .28), (-.16, -.50, Z + .30), (.22, -.56, Z + .36)]
organico("cor", [cadeia(C_, [.20, .235, .225, .175, .13], n=12), bola((.38, -.56, Z + .46), (.19, .17, .15)), capsula((.46, -.58, Z + .43), (.66, -.60, Z + .36), .105, .08), bola((.36, -.44, Z + .54), (.07, .06, .06)), bola((.36, -.68, Z + .54), (.07, .06, .06)), capsula((-.38, -.34, Z + .18), (-.30, -.62, Z + .06), .09, .065)], mistura=.06, triangulos=1000, tinta=tinta("pele", "#db6a31", manchas=[mancha((.62, -.60, Z + .33), (.22, .2, .09), "#ffdf9f")]))
for s, y in ((1, -.685), (-1, -.44)): gema(f"ol{s}", .05, .035, 7, (1, 1.2), pos=(.43, y, Z + .52), rot=(0, 0, 20 if s > 0 else 160), tinta=gem("#fff07a", .6)); garra(f"ch{s}", (.28, y * .98, Z + .58), (.04, y + (-.06 if s > 0 else .06), Z + .78), .05, (.0, 0, .05), lados=6, tinta=BAR); garra(f"or{s}", (.28, y, Z + .48), (.10, y + (-.20 if s > 0 else .12), Z + .50), .05, lados=5, tinta=ESP)
T_ = [(.02, .34, Z + .28), (.44, .40, Z + .26), (.72, .14, Z + .20), (.62, -.16, Z - .12), (.24, -.34, Z - .42), (-.20, -.18, Z - .72), (-.17, .16, Z - 1.02), (.12, .17, Z - 1.30), (.18, -.12, Z - 1.58), (.02, -.26, Z - 1.86)]; tubo("cau", T_, [.17, .145, .125, .11, .10, .09, .08, .065, .05, .03], n=34, lados=7, ponta="fina", tinta=DRE); q = placa("cap_", [(-.03, 0, 1), (.03, 0, 1), (.13, .14, 1), (0, .34, 1), (-.13, .14, 1)], .05, centro=False, bisel=.012, tinta=ESP); apontar(q, T_[-1], (-.16, -.34, Z - 2.2))
for i, t in enumerate((.06, .22, .40, .58, .74)): p = Vector(trilho(C_, t)[0]); d = (p - Vector((.06, -.10, Z + .28))).normalized(); garra(f"es{i}", p + Vector((0, 0, .14)) + d * .06, p + Vector((0, 0, .36)) + d * .16, .06, lados=5, tinta=ESP)
# asas: uma aberta para cima, outra dobrada sobre o ovo
ASA = [(0, 0, 1), (-.10, .42), (.0, 1.0, 1), (.16, .78), (.38, .74), (.72, 1.04, 1), (.70, .74), (.80, .52), (1.14, .52, 1), (.84, .30), (.46, .04)]; MEM = tinta("membrana", "#f0a24e")
def asa(n, e, rot, pos):
    q = [placa(n, [(x * e, z * e, *c) for x, z, *c in ASA], .045, centro=False, suave=2, bisel=.01, tinta=MEM)] + [tubo(f"{n}o{i}", [(0, 0, 0), (x * e * .55 + .02, 0, z * e * .55), (x * e, 0, z * e)], [.045, .032, .012], n=5, lados=5, ponta="fina", tinta=tinta("pintura", "#b84a2a")) for i, (x, z) in enumerate(((.0, 1.0), (.72, 1.04), (1.14, .52)))]; mover(q, rot=rot); mover(q, pos=pos)
asa("as1", 1.15, (-14, -46, 24), (-.44, .06, Z + .38)); asa("as2", .72, (18, 30, -30), (-.30, -.24, Z + .44))
# musgo, cogumelos, punho de cipo e cacos de casca presos
for i, (x, y, z, e) in enumerate(((-.05, -.12, 4.55, .15), (.10, .06, 4.25, .11), (.05, -.08, .62, .12), (-.11, .05, 1.15, .11))): organico(f"mu{i}", [bola((x, y, z), (e, e * .8, e * 1.1)), bola((x + e * .6, y, z - e * .6), (e * .7, e * .6, e * .7))], mistura=.04, triangulos=90, tinta=MU)
for i, (x, z, e, a) in enumerate(((.15, 3.66, 1, 62), (.14, 3.50, .75, 70), (-.20, 4.42, .9, -66))): torno(f"cg{i}", [(.02, 0), (.03, .09), (.14, .09), (.11, .17), (.02, .21)], 8, pos=(x - .05 * (1 if a > 0 else -1), -.04, z), rot=(0, a, 0), esc=e, tinta=tinta("pintura", "#e8b25c")) if False else mover(torno(f"cg{i}", [(.03, 0), (.035, .10), (.14, .09), (.12, .16), (.02, .22)], 8, tinta=tinta("pintura", "#e8b25c")), rot=(0, a, 0), esc=e, pos=(x - .09 * (1 if a > 0 else -1), -.04, z))
enrolar("pu", .135, 2.30, 3.05, 6, .10, .045, lados=8, tinta=tinta("corda", "#8fa85a"), pos=(.10, 0, 0)); enrolar("ci", .15, .55, 1.75, 2.2, .05, .035, lados=8, tinta=MU, pos=(-.06, 0, 0))
for i, a in enumerate((20, 140, 260)): garra(f"ra{i}", (.08, 0, .24), graus(a, .30, -.04) + Vector((.08, 0, 0)), .075, graus(a, .04, .05), lados=6, tinta=MA)
pegada(N, 2.68, x=.11); rastro(N, (0, 0, Z - .6), (0, 0, Z + 1.2)); efeito(N, "Ovo", (.10, -.08, Z + .4)); pivo(N, (.11, 0, 2.68)); pivo(N + "Luz", (.10, -.08, Z))
fecha(PASTA, "alto", [(0, 0, Z + .45, 2.9), (.1, -.1, Z + .3, 1.9, (.7, -1, .6))], clarao=.45, neons={N + "Luz": OV}, solto=("ovo",))
