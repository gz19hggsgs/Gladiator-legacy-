"""Besta de Serket: o escorpiao da deusa nao solta o que pica."""
# IDEIA     um escorpiao imperador morreu abracado na arma do guarda da tumba; as pincas viraram os bracos da besta
# SILHUETA  duas pincas abertas dos lados, cauda em arco por cima com o ferrao aceso, pernas agarradas na madeira
# CORES     60 quitina ambar escura #5b3044 | 30 ouro e turquesa | 10 veneno magenta
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("BestaEscorpiao", "fantasia", 103); N = "BestaEscorpiao"; H = 1.10; VE = "#ff5ccf"
QU = tinta("pintura", "#40305a", fio="#c98bd0"); QU2 = tinta("pintura", "#b2523a", fio="#ffc07a"); MAD = tinta("madeira", "#4a3550", cor2="#2c2036"); OU = tinta("ouro", "#e6ad45"); TQ = tinta("pintura", "#27a39b")
placa("cro", [(-.10, .16, 1), (-.10, -.18, 1), (-.60, -.20), (-1.00, -.46, 1), (-1.55, -.50, 1), (-1.66, .10, 1), (-1.10, .16), (-.60, .18)], .34, centro=False, suave=3, bisel=.05, pos=(0, 0, H), tinta=MAD); caixa("cor", (1.9, .36, .34), (.80, 0, H - .18), bisel=.05, tinta=MAD); placa("sol", [(-1.56, -.55, 1), (-1.68, -.53, 1), (-1.80, .13, 1), (-1.64, .15, 1)], .40, centro=False, bisel=.03, pos=(0, 0, H), tinta=OU); caixa("tri", (1.5, .14, .08), (.55, 0, H + .15), bisel=.02, tinta=OU)
tubo("cab", [(-.30, 0, H - .12), (-.38, 0, H - .50), (-.50, 0, H - .92)], [.13, .135, .15], n=6, lados=8, achatar=.85, ponta="reta", tinta=MAD)
for i, t in enumerate((.12, .34, .56, .78)): aro(f"cb{i}", .155, .11, .03, lados=8, pos=(-.33 - .15 * t, 0, H - .22 - .64 * t), rot=(0, 10, 0), tinta=TQ if i % 2 else tinta("couro", "#d8bd8a"))
torno("cbp", [(.11, 0), (.18, .05), (.15, .13)], 8, pos=(-.51, 0, H - 1.02), rot=(0, 10, 0), tinta=OU); tubo("gua", [(-.26, 0, H - .54), (-.02, 0, H - .58), (.16, 0, H - .44), (.14, 0, H - .14)], .032, n=8, lados=6, tinta=OU); garra("gat", (-.04, 0, H - .16), (-.10, 0, H - .44), .04, (.06, 0, 0), lados=5, fim=.025, tinta=OU)
# corpo: placas sobrepostas do cefalotorax ate a cauda
for i, (x, l, a) in enumerate(((.98, .48, .30), (.62, .46, .29), (.28, .42, .26), (-.04, .36, .23), (-.34, .29, .20))): casco(f"pl{i}", [(x - .22, l * 1.35, a * 1.05, H + .18, 2.6), (x - .04, l * 1.75, a * 1.6, H + .22, 2.6), (x + .18, l * 1.55, a * 1.15, H + .17, 2.6)], "x", 12, tinta=QU if i % 2 else QU2)
organico("cab_", [bola((1.52, 0, H + .20), (.42, .40, .22)), bola((1.28, 0, H + .24), (.28, .42, .20)), par(bola((0, 0, 0), .001)) if False else bola((1.80, 0, H + .12), (.18, .26, .14))], mistura=.08, triangulos=420, tinta=QU2)
for s in (1, -1):
    gema(f"ol{s}", .085, .07, 8, pos=(1.58, -s * .13, H + .40), rot=(-70, 0, 0) if s > 0 else (-70, 0, 180), tinta=gem("#ffe27a", .8)); garra(f"qu{s}", (1.86, -s * .11, H + .06), (2.12, -s * .05, H - .10), .075, (.05, -s * .03, .02), lados=6, tinta=OU)
    for i, (x, r) in enumerate(((1.72, .035), (1.66, .03))): gema(f"oj{s}{i}", r, .03, 6, pos=(x, -s * (.28 + .03 * i), H + .30), rot=(0, 0, 25 if s > 0 else 155), tinta=gem("#ffd25a", .5))
    # braco e pinca: sao os bracos da besta
    tubo(f"br{s}", [(1.42, -s * .30, H + .12), (1.20, -s * .62, H + .16), (1.34, -s * .98, H + .14)], [.14, .125, .15], n=7, lados=8, tinta=QU); torno(f"ju{s}", [(.10, -.10), (.19, -.03), (.19, .03), (.10, .10)], 8, pos=(1.20, -s * .64, H + .16), rot=(70, 0, 20 * s), tinta=OU)
    organico(f"pi{s}", [bola((1.52, -s * 1.14, H + .14), (.30, .21, .17)), capsula((1.66, -s * 1.20, H + .14), (2.02, -s * 1.40, H + .14), .14, .09), capsula((2.02, -s * 1.40, H + .14), (2.34, -s * 1.28, H + .14), .09, .03)], mistura=.06, triangulos=320, tinta=QU2); tubo(f"pd{s}", [(1.66, -s * 1.02, H + .14), (1.94, -s * .98, H + .14), (2.26, -s * 1.14, H + .14)], [.10, .08, .015], n=7, lados=7, ponta="fina", tinta=QU)
    for i, (x, y) in enumerate(((1.92, 1.27), (2.08, 1.30))): garra(f"pq{s}{i}", (x, -s * (y + .02), H + .14), (x + .01, -s * (y - .12), H + .14), .04, lados=5, tinta=OU)
    garra(f"cp{s}", (1.34, -s * 1.22, H + .14), (.98, -s * 1.62, H + .16), .12, (.0, -s * .05, 0), n=6, lados=7, fim=.05, tinta=OU); aro(f"ca{s}", .09, .08, .035, lados=8, pos=(1.03, -s * 1.57, H + .157), rot=(90, 0, -42 * s), tinta=TQ)
    for i, (x, f) in enumerate(((.92, .16), (.58, .04), (.24, -.08))): tubo(f"pe{s}{i}", [(x, -s * .30, H + .18), (x + f * .5, -s * .60, H + .30), (x + f, -s * .52, H - .04), (x + f * .9, -s * .17, H - .17)], [.065, .06, .05, .03], n=9, lados=6, tinta=QU)
    verso(placa(f"olho{s}", [(0, 0), (0, 0), (0, 0)], .1)) if False else None
# colar da deusa e escaravelho no alto
for i, (r, c) in enumerate(((.345, OU), (.325, TQ))): mover(aro(f"cl{i}", r + .09, .10, .04, lados=12, tinta=c), rot=(0, 90, 0), pos=(1.20 - .11 * i, 0, H + .07))
gema("esc", .15, .10, 8, (1, 1.25), pos=(.62, 0, H + .46), rot=(-90, 0, 0), tinta=gem("#38c9bd", .3)); aro("esa", .17, .05, .05, lados=10, pos=(.62, 0, H + .46), tinta=OU)
# cauda em gomos que passa por cima, com o ferrao aceso
C_ = [(-.52, 0, H + .20), (-1.02, 0, H + .42), (-1.28, 0, H + .98), (-1.06, 0, H + 1.62), (-.48, 0, H + 1.98), (.18, 0, H + 1.90)]
for i in range(8):
    t = (i + .5) / 8.1; p, d = trilho(C_, t)[:2]; r = .262 - .012 * i; q = torno(f"ta{i}", [(r * .62, -.25), (r * .92, -.15), (r, .02), (r * .84, .17), (r * .5, .25)], 9, tinta=QU if i % 2 else QU2); apontar(q, p, Vector(p) + Vector(d))
    if i % 2: garra(f"te{i}", Vector(p) + Vector(d).cross(Vector((0, 1, 0))) * r * .7, Vector(p) + Vector(d).cross(Vector((0, 1, 0))) * (r + .22), .06, lados=5, tinta=OU)
organico("bul", [bola((.24, 0, H + 1.84), (.25, .21, .21)), capsula((.38, 0, H + 1.76), (.52, 0, H + 1.60), .12, .07)], mistura=.05, triangulos=240, tinta=QU2); garra("fer", (.48, 0, H + 1.66), (.60, 0, H + 1.16), .085, (.14, 0, .0), n=7, lados=7, tinta=acesa(VE), grupo=N + "Luz"); aro("fra", .11, .08, .04, lados=8, pos=(.50, 0, H + 1.62), rot=(0, 140, 0), tinta=OU)
# corda e virote
tubo("cda", [(1.02, -1.58, H + .16), (.02, -.05, H + .24), (.02, .05, H + .24), (1.02, 1.58, H + .16)], .028, n=4, lados=5, ponta="reta", suave=False, tinta=tinta("corda", "#e9dcb6"), grupo=N + "Corda")
na_mao_deitada(N, "Direita", (-.41, 0, H - .54)); encaixe(N, "Flecha", (.05, 0, H + .24), (1, 0, 0), (0, 0, -1)); efeito(N, "Ferrao", (.60, 0, H + 1.18), (0, 0, -1)); pivo(N, (-.41, 0, H - .54)); pivo(N + "Corda", (.02, 0, H + .24)); pivo(N + "Luz", (.48, 0, H + 1.66))
fecha(PASTA, "largo", [(1.5, 0, H + .2, 2.6, (1, -.5, .55)), (-.3, 0, H + 1.1, 2.6, (-.3, -1, .25))], clarao=.4, neons={N + "Luz": VE}, solto=("cda",))
