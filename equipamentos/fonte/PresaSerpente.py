"""Presa da Serpente: a adaga e a propria vibora."""
# IDEIA     uma vibora se enrolou no cabo e nunca mais soltou; a lamina e a presa dela, que ainda pinga
# SILHUETA  presa curva saindo de uma boca aberta, corpo em espiral, cauda formando argola no fim
# CORES     60 escama verde escura #2f6b4f | 30 marfim | 10 veneno #b6ff4a
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("PresaSerpente", "fantasia", 37); N = "PresaSerpente"; Z = 1.02
ESC = tinta("escama", "#2f6f52", tamanho=.095, cor2="#9fd98a"); CAB = tinta("pele", "#2f6f52", manchas=[mancha((.02, 0, Z - .12), (.3, .3, .12), "#e9dfae")]); V = "#b6ff4a"
tubo("nuc", [(0, 0, .10), (0, 0, .95)], [.10, .115], n=3, lados=8, ponta="reta", tinta=tinta("couro", "#3a2b35"))
P = [(0, 0, .10), (0, 0, .95)]; E_ = [Vector(p) for p in espiral(P, .10, voltas=3.2, de=.02, ate=.98, folga=.07, n=40)]; C0 = [Vector((.30, .0, -.20)), Vector((.16, .05, -.36)), Vector((-.10, .06, -.26)), Vector((-.16, .0, -.04))]
tubo("corpo", [q[:] for q in C0 + E_ + [Vector((.02, 0, Z + .02))]], [.012, .03, .05, .065] + [.085] * 34 + [.10] * 7, n=64, lados=7, ponta="fina", tinta=ESC)
# cabeca aberta: cranio em cima, queixo embaixo, a presa sai do meio
organico("cran", [bola((-.10, 0, Z + .10), (.17, .20, .15)), capsula((-.05, 0, Z + .22), (-.18, 0, Z + .52), .13, .075), par(bola((0, 0, 0), .001)) if False else capsula((-.06, .12, Z + .06), (-.06, -.12, Z + .06), .12, .12)], mistura=.06, triangulos=420, tinta=CAB)
organico("queixo", [capsula((.08, 0, Z + .05), (.34, 0, Z + .30), .11, .055), bola((.05, 0, Z + .02), (.12, .15, .10))], mistura=.05, triangulos=240, tinta=tinta("pele", "#cfd39a", manchas=[mancha((.24, 0, Z + .12), (.3, .3, .07), "#2f6f52")]))
for s in (1, -1): gema(f"ol{s}", .042, .035, 6, pos=(-.15, -s * .15, Z + .23), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#ffcf4a", .9)); garra(f"ch{s}", (-.20, -s * .11, Z + .22), (-.34, -s * .16, Z + .46), .045, (-.03, 0, 0), lados=5, tinta=ESC); garra(f"df{s}", (-.10, -s * .06, Z + .40), (.03, -s * .05, Z + .58), .03, (.01, 0, .04), lados=5, tinta=OSSO); garra(f"dq{s}", (.28, -s * .05, Z + .26), (.20, -s * .05, Z + .42), .025, lados=5, tinta=OSSO)
# a presa-lamina, com canal de veneno aceso
placa("lam", [(-.05, 0, 1), (-.13, .45), (-.08, .90), (.14, 1.30), (.44, 1.60, 1), (.36, 1.22), (.24, .80), (.20, .40), (.16, 0, 1)], .17, centro=False, suave=4, bisel=.035, fio=.10, pos=(.02, 0, Z + .14), tinta=tinta("osso", "#f6ecd2", cor2="#a98a5c", fio="#ffffff"))
placa("canal", [(-.01, .20, 1), (.05, .20, 1), (.04, .62), (.12, .98), (.27, 1.30, 1), (.09, 1.08), (-.02, .70)], .185, centro=False, suave=3, bisel=.01, pos=(.02, 0, Z + .14), tinta=acesa(V), grupo=N + "Luz")
torno("gota", [(.005, -.13), (.045, -.05), (.035, .0), (.005, .06)], 7, suave=2, pos=(.40, 0, Z + 1.50), tinta=acesa(V), grupo=N + "Luz")
aro("an", .135, .07, .035, lados=10, pos=(0, 0, .14), tinta=OURO)
pegada(N, .55); rastro(N, (.05, 0, Z + .5), (.46, 0, Z + 1.7)); efeito(N, "Veneno", (.42, 0, Z + 1.55), (0, 0, -1)); pivo(N, (0, 0, .55)); pivo(N + "Luz", (0, 0, .55))
fecha(PASTA, "alto", [(.05, 0, Z + .25, 1.2), (0, 0, .2, 1.3)], clarao=.4, neons={N + "Luz": V}, solto=("gota",))
