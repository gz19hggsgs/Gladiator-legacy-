"""Espinha do Wyrm: ainda tenta nadar."""
# IDEIA     a coluna de um dragao do lago gelado; a alma dele ficou presa entre as vertebras e puxa para a agua
# SILHUETA  fileira de vertebras com espinhos decrescentes, cranio mordendo o cabo, ponta em lanca de osso
# CORES     60 osso #e6dcc6 | 30 couro azul-petroleo, prata velha | 10 fogo de alma azul
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("EspinhaWyrm", "fantasia", 157); N = "EspinhaWyrm"; AL = "#5fd4ff"
OS = tinta("osso", "#e9dfca", cor2="#8b7d70"); OS2 = tinta("osso", "#d3c6ae", cor2="#75695f"); CO = tinta("couro", "#2f5360"); PR = metal("#8b93a8", "#eef3ff", "#4a5066")
tubo("cab", [(0, 0, .06), (.03, 0, .6), (0, 0, 1.15)], [.125, .13, .14], n=6, lados=8, ponta="reta", tinta=CO); trancado("pu", .14, .22, 1.02, 3, .09, .035, lados=8, tinta=tinta("couro", "#7c93a0"), pos=(.015, 0, 0))
torno("pom", [(.02, -.20), (.16, -.12), (.20, .0), (.14, .12)], 7, facetado=True, tinta=PR); cristal("pog", .30, .08, 5, pos=(0, 0, -.14), rot=(0, 180, 0), tinta=tinta("cristal", AL, aceso=.5)); aro("a1", .165, .11, .05, lados=8, pos=(0, 0, 1.08), tinta=PR); aro("a2", .155, .08, .045, lados=8, pos=(.01, 0, .18), tinta=PR)
# cranio do filhote que morde a saida
organico("cra", [bola((-.02, 0, 1.36), (.25, .24, .22)), capsula((.02, 0, 1.44), (.10, 0, 1.86), .19, .13), bola((.10, -.07, 1.92), (.08, .07, .07)), bola((.10, .07, 1.92), (.08, .07, .07)), capsula((-.14, 0, 1.30), (-.18, 0, 1.70), .10, .07), tirar(bola((.12, -.20, 1.50), (.10, .09, .11)), cor="#1c2a33"), tirar(bola((.12, .20, 1.50), (.10, .09, .11)), cor="#1c2a33"), tirar(bola((.20, -.06, 1.86), (.05, .03, .05)), cor="#1c2a33"), tirar(bola((.20, .06, 1.86), (.05, .03, .05)), cor="#1c2a33"), tirar(capsula((-.09, 0, 1.58), (-.06, 0, 2.05), .07, .09), cor="#2b2530")], mistura=.045, triangulos=760, tinta=OS)
for s in (1, -1): garra(f"ch{s}", (-.06, s * .18, 1.26), (-.12, s * .52, 1.06), .075, (.06, s * .05, .08), n=6, lados=6, tinta=OS2); gema(f"ol{s}", .05, .04, 7, pos=(.13, -s * .165, 1.50), rot=(0, 0, 0 if s > 0 else 180), tinta=acesa(AL), grupo=N + "Luz")
for s in (1, -1):
    for k in range(3): garra(f"dt{s}{k}", (.03 + .02 * k, -s * (.12 - .015 * k), 1.68 + .10 * k), (-.06 + .02 * k, -s * (.11 - .015 * k), 1.72 + .10 * k), .03, lados=5, tinta=OS)
# coluna: vertebras com alma acesa por dentro, em quatro trechos
P = [(-.02, 0, 1.55), (-.02, 0, 2.05), (.25, 0, 2.60), (.95, 0, 2.85), (1.62, -.05, 3.05), (1.95, -.28, 3.60), (1.78, -.05, 4.15), (1.95, .28, 4.70), (1.62, .10, 5.25), (1.05, 0, 5.50)]; NV = 15
def trecho(i, q, a, b, g):
    tubo(f"al{i}", q, .055 - .006 * i, n=9, lados=5, ponta="reta", tinta=acesa(AL), grupo=f"{N}Luz{i + 1}"); pivo(f"{N}Luz{i + 1}", q[0])
    for k in range(NV):
        t = (k + .5) / NV
        if not a <= t < b: continue
        p, d = map(Vector, trilho(P, t)[:2]); d.normalize(); e = 1.38 - .72 * t; lado = d.cross(Vector((0, 1, 0))).normalized(); q_ = [torno(f"ve{k}", [(.10 * e, -.13 * e), (.17 * e, -.11 * e), (.125 * e, 0), (.17 * e, .11 * e), (.10 * e, .13 * e)], 7, tinta=OS if k % 2 else OS2, grupo=g)]; apontar(q_[0], p, p + d)
        garra(f"ep{k}", p - lado * .10 * e, p - lado * .46 * e + d * .16 * e, .075 * e, lados=5, tinta=OS, grupo=g)
        for s in (1, -1): garra(f"cs{k}{s}", p + Vector((0, s * .10 * e, 0)), p + Vector((0, s * .32 * e, 0)) + lado * .12 * e + d * .10 * e, .05 * e, lados=5, tinta=OS2, grupo=g)
gomos(N, P, 4, trecho)
# ponta em lanca de osso com aneis de prata
T_ = N + "Ponta"; PO = Vector(P[-1]); D = (PO - Vector(trilho(P, .97)[0])).normalized(); q = [placa("pon", [(-.05, 0, 1), (.05, 0, 1), (.20, .26, 1), (.13, .34), (.0, .98, 1), (-.13, .34), (-.24, .20, 1)], .13, centro=False, bisel=.03, fio=.07, tinta=OS, grupo=T_), aro("pa", .10, .10, .04, lados=8, pos=(0, 0, .06), tinta=PR, grupo=T_), argola("pr", .08, .022, pos=(.20, 0, .14), lados=8, sec=5, tinta=PR, grupo=T_)]; mover(q, rot=(0, math.degrees(math.atan2(D.x, D.z)), 0), pos=(PO - D * .03)[:])
corda("fi", [(-.14, .05, 1.06), (-.30, .08, .84), (-.28, .06, .58)], .02, tinta=tinta("corda", "#8fb3c0")); garra("am", (-.28, .06, .62), (-.24, .05, .26), .065, (-.05, 0, 0), lados=6, tinta=OS)
pegada(N, .62, x=.015); pivo(N, (.015, 0, .62)); pivo(N + "Luz", (0, 0, 1.5)); pivo(T_, PO); encaixe(T_, "RastroPonta", PO + D * .95); encaixe(N, "RastroBase", (0, 0, 2.0)); encaixe(T_, "EfeitoAlma", PO)
fecha(PASTA, "largo", [(.1, 0, 1.5, 1.9), (PO.x + .3, 0, PO.z - .3, 2.4)], clarao=.4, neons={N + "Luz": AL, **{f"{N}Luz{i}": AL for i in range(1, 5)}}, solto=[f"al{i}" for i in range(4)] + ["ol1", "ol-1"])
