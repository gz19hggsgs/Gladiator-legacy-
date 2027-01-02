"""Cajado Astrolábio: quem segura sabe onde o ceu esta."""
# IDEIA     o astronomo de Silverbrook prendeu uma estrela cadente dentro do proprio astrolabio; os aneis nunca param sozinhos
# SILHUETA  esfera de aneis cruzados aberta em lua crescente, planetas pendurados em alturas diferentes
# CORES     60 latao polido #d9a452 | 30 madeira azul-noite, esmalte | 10 estrela branca-azulada
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("CajadoAstrolabio", "fantasia", 107); N = "CajadoAstrolabio"; Z = 5.95; LZ = "#a8ecff"
LAT = metal("#d09a48", "#ffe9b4", "#7d5426"); NOI = tinta("madeira", "#33406f", cor2="#1f2748"); ESM = tinta("pintura", "#2b3a80"); PR = metal("#b9c4da", "#ffffff")
H = [(0, 0, .22), (.06, 0, 1.6), (-.05, 0, 3.1), (.03, 0, 4.3), (0, 0, 4.95)]; tubo("has", H, [.10, .125, .12, .12, .15], n=18, lados=8, ponta="reta", tinta=NOI)
# lua crescente que segura a esfera
L_ = [(1.06 * math.cos(math.radians(a)), 1.06 * math.sin(math.radians(a))) for a in np.linspace(118, 418, 17)]; I_ = [(.10 + .93 * math.cos(math.radians(a)), .06 + .90 * math.sin(math.radians(a))) for a in np.linspace(400, 136, 15)]
placa("lua", [(L_[0][0], L_[0][1], 1)] + L_[1:-1] + [(L_[-1][0], L_[-1][1], 1)] + I_, .22, centro=False, bisel=.04, pos=(0, 0, Z), tinta=LAT)
for i, a in enumerate((176, 212, 248, 292, 328, 4)): verso(mover(torno(f"fu{i}", [(.055, 0), (.055, .03), (.015, .035)], 7, bisel=.008, tinta=ESM), rot=(90, 0, 0), pos=(1.0 * math.cos(math.radians(a)) + .01, -.11, Z + .99 * math.sin(math.radians(a)))))
# aneis da esfera: cada um num eixo, com graus marcados; o grupo gira no jogo
G = N + "Aneis"
def anel(n, r, l, rx, rz, c): q = aro(n, r, l, .05, lados=22, tinta=c, grupo=G); mover(q, rot=(rx, 0, rz), pos=(0, 0, Z + .02))
anel("an1", .78, .13, 0, 0, LAT); anel("an2", .72, .09, 62, 25, PR); anel("an3", .66, .09, -58, -30, LAT)
for k in range(12): p = graus(30 * k, .80); mover(caixa(f"gr{k}", (.03, .035, .13 if k % 3 else .20), (0, 0, -.065 if k % 3 else -.10), bisel=.006, tinta=ESM, grupo=G), rot=(0, 0, 30 * k + 90), pos=(p.x, p.y, Z + .02))
tubo("eix", [(0, 0, Z - .84), (0, 0, Z + .90)], .028, n=2, lados=6, ponta="reta", tinta=LAT, grupo=G)
# planetas nos aneis, um com anel proprio
for i, (r, a, rx, rz, t, c) in enumerate(((.72, 40, 62, 25, .135, tinta("pintura", "#d8734a", cor2="#f0b27a")), (.66, 200, -58, -30, .11, tinta("pintura", "#3f9f9a")), (.78, 150, 0, 0, .09, PR))): v = Matrix.Rotation(math.radians(rz), 3, "Z") @ Matrix.Rotation(math.radians(rx), 3, "X") @ graus(a, r); torno(f"pl{i}", [(.01, -t), (t * .75, -t * .68), (t, 0), (t * .75, t * .68), (.01, t)], 9, pos=(v + Vector((0, 0, Z + .02)))[:], tinta=c, grupo=G); mover(aro("ap", .20, .03, .05, lados=12, tinta=LAT, grupo=G), rot=(24, 12, 0), pos=(v + Vector((0, 0, Z + .02)))[:]) if i == 0 else None
# a estrela presa
for k, (a, b, c) in enumerate(((0, 0, .44), (90, 0, .34), (0, 90, .34))): q = loft(f"es{k}", [[(x * r, y * r, z) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))] for r, z in ((.012, -c), (.10, 0), (.012, c))], bisel=.01, tinta=acesa(LZ), grupo=N + "Luz"); mover(q, rot=(b, a, 20), pos=(0, 0, Z + .02))
torno("nu", [(.02, -.15), (.14, -.05), (.14, .05), (.02, .15)], 8, pos=(0, 0, Z + .02), facetado=True, tinta=acesa(LZ), grupo=N + "Luz")
# remate de cima: sextante com ponteiro, e remate de baixo em flor
torno("top", [(.10, 0), (.16, .06), (.09, .16), (.05, .22)], 8, pos=(0, 0, Z + .86), tinta=LAT); torno("sol", [(.01, -.14), (.13, 0), (.01, .22)], 6, pos=(0, 0, Z + 1.20), facetado=True, tinta=LAT)
torno("cap", [(.16, 0), (.25, .08), (.21, .20), (.30, .34), (.13, .44)], 10, pos=(0, 0, 4.72), tinta=LAT); aro("cae", .275, .08, .03, lados=10, pos=(0, 0, 5.02), tinta=ESM)
for s in (1, -1): tubo(f"vo{s}", [(s * .14, 0, 4.72), (s * .40, 0, 4.60), (s * .52, 0, 4.84), (s * .36, 0, 4.98), (s * .30, 0, 4.84)], [.06, .06, .05, .04, .02], n=12, lados=6, ponta="fina", tinta=LAT)
# planetas de mostruario pendurados
for i, (x, z0, z1, c) in enumerate(((-.50, 4.72, 4.20, tinta("pintura", "#8a6bd0")), (.50, 4.72, 4.38, tinta("pintura", "#d8734a")))): tubo(f"fi{i}", [(x, 0, z0), (x, 0, z1)], .014, n=2, lados=4, ponta="reta", tinta=LAT); torno(f"pe{i}", [(.01, -.11), (.085, -.07), (.11, 0), (.085, .07), (.01, .11)], 8, pos=(x, 0, z1 - .08), tinta=c)
# mapa do ceu enrolado e preso na haste
torno("map", [(.085, -.48), (.085, .48)], 9, pos=(-.19, -.06, 3.62), rot=(0, 7, 0), tinta=PERGA); [torno(f"mp{i}", [(.115, 0), (.115, .10)], 9, pos=(-.19 + .055 * (z - 0), -.06, 3.57 + z), rot=(0, 7, 0), tinta=tinta("couro", "#9a3f45")) for i, z in enumerate((-.30, .22))]
faixa("mpf", [(-.24, -.15, 3.24), (-.34, -.17, 3.02), (-.28, -.15, 2.80)], .09, .025, lado=(1, .1, 0), tinta=tinta("couro", "#9a3f45"))
# punho, aneis e ponteira
enrolar("pu", .13, 2.35, 3.05, 5, .14, .04, lados=8, tinta=tinta("couro", "#e6dac4"), pos=(-.03, 0, 0)); aro("a1", .145, .10, .045, lados=8, pos=(-.04, 0, 3.12), tinta=LAT); aro("a2", .145, .10, .045, lados=8, pos=(0, 0, 2.26), tinta=LAT); aro("a3", .14, .16, .045, lados=8, pos=(.055, 0, 1.5), tinta=LAT)
torno("pt", [(.01, -.22), (.10, .02), (.17, .12), (.13, .30)], 8, pos=(0, 0, .22), facetado=True, tinta=LAT)
pegada(N, 2.70, x=-.03); rastro(N, (0, 0, Z - .9), (0, 0, Z + 1.2)); efeito(N, "Estrela", (0, 0, Z)); pivo(N, (-.03, 0, 2.70)); pivo(N + "Luz", (0, 0, Z + .02)); pivo(G, (0, 0, Z + .02))
fecha(PASTA, "alto", [(0, 0, Z + .1, 2.8), (-.1, 0, 4.1, 2.5)], clarao=.4, neons={N + "Luz": LZ}, solto=tuple(o.name for o in pecas() if str(o.get("f_grupo")).startswith((G, N + "Luz"))))
