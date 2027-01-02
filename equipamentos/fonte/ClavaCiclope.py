"""Clava do Ciclope: ela enxerga quem vai apanhar."""
# IDEIA     o olho do ciclope foi parar dentro da oliveira em que ele se apoiava; a arvore criou palpebra
# SILHUETA  clava torta e barriguda com um olho gigante, galhos cortados e um prego de bronze atravessado
# CORES     60 oliveira #84684a | 30 palpebra de casca, bronze | 10 iris amarela-laranja
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("ClavaCiclope", "fantasia", 83); N = "ClavaCiclope"; Z = 3.05
OL = tinta("madeira", "#8a6c4c", veio=1.5, cor2="#57422f"); CASCA = tinta("madeira", "#6a5140", veio=1.2); BRZ = metal("#b57f48", "#f6d79c")
B = [(0, 0, .12), (.07, 0, .9), (-.04, 0, 1.7), (.05, 0, 2.5), (.10, 0, 3.15), (.02, 0, 3.72)]; RB = [.13, .12, .17, .36, .52, .34]
T_ = organico("cla", [cadeia(B, RB, n=18), bola((-.30, .08, 2.72), (.26, .24, .24)), bola((.44, .10, 3.34), (.22, .22, .20)), capsula((-.22, .0, 3.34), (-.56, .02, 3.66), .17, .12), capsula((.30, .16, 2.55), (.56, .24, 2.72), .12, .09), bola((.04, .36, 2.95), (.30, .24, .34)), tirar(bola((.08, -.46, Z + .02), (.34, .24, .27)), cor="#3b2420")], mistura=.10, triangulos=1300, tinta=OL)
# olho, palpebras de casca e sobrancelha
torno("olh", [(.01, .30), (.17, .25), (.28, .11), (.30, 0), (.25, -.14), (.01, -.22)][::-1], 16, suave=3, pos=(.08, -.30, Z + .02), rot=(90, 0, 0), tinta=tinta("osso", "#f3ead6", cor2="#d98a72"))
def disco(n, r, y, t, dx=.0, dz=.0, e=.03): torno(n, [(r, 0), (r * .9, e), (.005, e * 1.3)], 14, pos=(.08 + dx, y, Z + .02 + dz), rot=(90, 0, 0), bisel=.006, tinta=t)
disco("iri", .165, -.555, tinta("gema", "#f0a02c", aceso=.45), .02, .0); disco("pup", .075, -.592, tinta("olho", "#1d1016"), .025, .0, .02); disco("bri", .03, -.612, tinta("liso", "#ffffff"), .06, .05, .015)
for i, (a, b) in enumerate((((-.20, .02), (-.11, .04)), ((-.17, -.10), (-.09, -.07)), ((.25, .10), (.17, .06)))): tubo(f"ve{i}", [(.08 + a[0], -.47 + abs(a[0]) * .55, Z + .02 + a[1]), (.08 + b[0], -.55, Z + .02 + b[1])], [.012, .006], n=3, lados=5, tinta=tinta("pintura", "#b8342f"))
for s, (h, e) in ((1, (.20, .11)), (-1, (-.24, .09))): tubo(f"pa{s}", [(-.28, -.38, Z + .02 + h * .15), (-.12, -.55, Z + .02 + h * .78), (.10, -.60, Z + .02 + h), (.30, -.53, Z + .02 + h * .70), (.44, -.36, Z + .02 + h * .10)], [.05, e, e * 1.25, e, .05], n=10, lados=7, tinta=CASCA)
tubo("sob", [(-.30, -.42, Z + .36), (-.08, -.58, Z + .44), (.16, -.60, Z + .36), (.46, -.44, Z + .46)], [.05, .11, .11, .03], n=9, lados=7, ponta="fina", tinta=tinta("grama", "#7d8a4c"))
# pregos e ponta de lanca quebrada que ficaram
for i, (p, d, c) in enumerate((((-.28, .0, 3.05), (-1, .1, .2), .36), ((.54, .05, 3.05), (1, .0, .1), .34), ((-.05, .42, 3.25), (-.2, 1, .25), .34), ((.34, .30, 2.85), (.7, .9, 0), .32), ((.02, 0, 3.92), (.05, 0, 1), .40), ((-.16, -.22, 3.64), (-.5, -.6, .8), .30), ((.34, -.18, 3.66), (.6, -.5, .7), .30))): d = Vector(d).normalized(); p = Vector(p); garra(f"pr{i}", p - d * .06, p + d * c, .085, lados=6, tinta=BRZ); q = torno(f"pc{i}", [(.13, 0), (.13, .035), (.08, .06)], 7, tinta=BRZ); apontar(q, p - d * .03, p + d)
tubo("lq", [(-.66, .18, 2.42), (-.1, .05, 2.62), (.50, -.08, 2.82)], [.035, .035, .035], n=2, lados=6, ponta="reta", tinta=MADEIRA2) if False else None
# folhas de oliva que ainda nascem
for i, (p, r, g) in enumerate((((-.56, .0, 3.68), 30, 200), ((-.58, .0, 3.70), 62, 130), ((-.54, -.04, 3.66), 20, 280), ((.58, .24, 2.72), 30, 20), ((.57, .24, 2.74), 60, -40))): q = folha(f"fo{i}", .30, .12, .03, cair=.2, tinta=tinta("folha", "#77894f", cor2="#c9d79a", nervura=2)); mover(q, rot=(r, 0, g + 90), pos=p)
for i, (x, z) in enumerate(((-.60, 3.50), (-.50, 3.50))): torno(f"az{i}", [(.01, -.07), (.05, -.02), (.05, .03), (.01, .07)], 7, suave=1, pos=(x, -.02 - .04 * i, z), tinta=tinta("gema", "#4f5a34", aceso=0))
# amarra de tendao, punho de couro e argola de prisioneiro
for i, z in enumerate((2.02, 2.11, 2.20)): mover(argola(f"am{i}", .235 + .035 * i, .045, lados=11, sec=5, tinta=tinta("corda", "#d2b27c")), rot=(90, 0, 0), pos=(.01 + .015 * i, 0, z))
enrolar("co", [.135, .145, .16], .36, 1.25, 6, .15, .045, lados=8, tinta=tinta("couro", "#7c3f30"), pos=(.02, 0, 0)); aro("gr", .165, .16, .05, lados=9, pos=(0, 0, .18), tinta=FERRO); corrente("gc", [(.16, -.04, .18), (.28, -.07, .02), (.27, -.07, -.28)], .17, .032, tinta=FERRO)
pegada(N, .82, x=.04); rastro(N, (.3, 0, Z - .5), (.2, 0, Z + .9)); efeito(N, "Olho", (.08, -.65, Z), (0, -1, 0)); pivo(N, (.04, 0, .82))
fecha(PASTA, "alto", [(.05, 0, Z + .1, 2.0), (.05, 0, Z + .1, 2.0, (-.8, -1, .2))], clarao=.2)
