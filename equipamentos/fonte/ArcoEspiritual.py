"""Arco Espiritual: a galhada de um cervo que escolheu virar arco."""
# IDEIA     o cervo da mata de Eldoria ofereceu a galhada; o rosto dele ficou no punho e a corda e o ultimo folego
# SILHUETA  dois galhos com pontas de galhada abrindo para a frente, cristais nas pontas, cabeca de cervo no meio
# CORES     60 galhada clara #d9cfe4 | 30 couro violeta, folhas | 10 corda e cristal lilas
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("ArcoEspiritual", "fantasia", 89); N = "ArcoEspiritual"; Z = 2.75; LU = "#d2b4ff"
GA = tinta("osso", "#ded2ea", cor2="#8f7fb0"); CR = tinta("cristal", "#b58cff", aceso=.55); FO = tinta("folha", "#6f9a8c", cor2="#cfeedd", nervura=2)
P = [(-1.25, 0, -2.62), (-.98, 0, -2.38), (-.34, 0, -1.55), (.20, 0, -.55), (.20, 0, .55), (-.34, 0, 1.55), (-.98, 0, 2.38), (-1.25, 0, 2.62)]; P = [(x, y, z + Z) for x, y, z in P]
tubo("arc", P, [.06, .11, .155, .17, .17, .155, .11, .06], n=26, lados=9, achatar=.85, ponta="fina", tinta=GA)
# pontas de galhada: cada uma diferente, crescendo para a frente
for i, (s, t, q, c) in enumerate(((1, (-.02, 1.05), (.55, 1.25), (.62, 1.95)), (1, (-.42, 1.68), (.05, 2.02), (-.08, 2.72)), (1, (-.80, 2.18), (-.62, 2.60), (-.86, 3.02)), (-1, (-.02, 1.05), (.52, 1.18), (.72, 1.74)), (-1, (-.42, 1.68), (.06, 1.95), (.10, 2.52)))): tubo(f"ga{i}", [(t[0], 0, Z + s * t[1]), (q[0], 0, Z + s * q[1]), (c[0], 0, Z + s * c[1])], [.125, .10, .02], n=9, lados=7, ponta="fina", tinta=GA)
for i, (s, a, b) in enumerate(((1, (.50, 1.30), (.98, 1.50)), (-1, (.48, 1.24), (.95, 1.22)))): garra(f"gb{i}", (a[0], 0, Z + s * a[1]), (b[0], 0, Z + s * b[1]), .07, (0, 0, -.04 * s), lados=6, tinta=GA)
# cristais presos por garras nas pontas
for s in (1, -1): q = cristal(f"cr{s}", .62, .12, 6, tinta=CR); apontar(q, (-1.16, 0, Z + s * 2.44), (-1.42, 0, Z + s * 3.1)); aro(f"ca{s}", .115, .09, .04, lados=8, pos=(-1.08, 0, Z + s * 2.47), rot=(0, -s * 50, 0), tinta=tinta("ouro", "#d9c48a"))
# punho de couro e a cabeca do cervo, que olha para onde a flecha vai
trancado("pu", .185, Z - .42, Z + .36, 3, .15, .045, lados=8, tinta=tinta("couro", "#5b4a92"), pos=(.20, 0, 0))
organico("cab", [bola((.34, 0, Z + .70), (.20, .19, .20)), capsula((.42, 0, Z + .66), (.82, 0, Z + .52), .145, .085), bola((.84, 0, Z + .52), (.075, .085, .07)), tirar(bola((.58, -.145, Z + .70), (.07, .05, .045)), cor="#2c2145"), tirar(bola((.58, .145, Z + .70), (.07, .05, .045)), cor="#2c2145")], mistura=.06, triangulos=420, tinta=tinta("pele", "#a890cc", manchas=[mancha((.80, 0, Z + .50), (.26, .2, .16), "#f0e6fa"), mancha((.34, 0, Z + .88), (.3, .11, .12), "#6f59a6")]))
for s in (1, -1): gema(f"ol{s}", .04, .03, 6, pos=(.575, -s * .135, Z + .70), rot=(0, 0, 0 if s > 0 else 180), tinta=CR); q = folha(f"or{s}", .34, .17, .04, cair=.2, tinta=FO); mover(q, rot=(0, 20, 30 if s > 0 else 150), pos=(.30, -s * .15, Z + .84)); tubo(f"ch{s}", [(.34, -s * .09, Z + .84), (.40, -s * .24, Z + 1.06), (.56, -s * .25, Z + 1.20)], [.045, .035, .01], n=6, lados=5, ponta="fina", tinta=GA)
# folhas que brotam e fitas de oracao
for i, (x, y, z, r, g) in enumerate(((.02, -.10, 1.15, 20, 60), (-.02, -.10, 1.20, 50, -20), (-.52, -.08, -1.80, 30, 120), (.02, .10, -1.12, 20, -110), (-.50, .08, 1.82, 35, -70))): q = folha(f"fo{i}", .36, .17, .035, cair=.3, tinta=FO); mover(q, rot=(r, 0, g), pos=(x, y, Z + z))
faixa("ft", [(.20, -.18, Z - .50), (.30, -.24, Z - .78), (.20, -.20, Z - 1.10), (.34, -.24, Z - 1.42)], .13, .03, lado=(1, .2, 0), tinta=tinta("tecido", "#7b63c4", fio="#e9d79a"))
aro("a1", .215, .09, .05, lados=9, pos=(.20, 0, Z - .48), tinta=tinta("ouro", "#d9c48a")); aro("a2", .215, .09, .05, lados=9, pos=(.20, 0, Z + .42), tinta=tinta("ouro", "#d9c48a"))
for s in (1, -1):                                        # tiras de seda violeta e ouro no meio dos galhos
    for i, t in enumerate((.245, .275)): p, d = trilho(P, t if s < 0 else 1 - t)[:2]; q = aro(f"ts{s}{i}", .165, .10, .035, lados=9, tinta=tinta("couro", "#5b4a92") if i else tinta("ouro", "#d9c48a")); apontar(q, p, Vector(p) + Vector(d))
# corda de luz e flecha pronta (grupos proprios: a corda pode ser puxada depois)
tubo("cor", [(-1.20, 0, Z - 2.56), (-1.20, 0, Z + .55), (-1.20, 0, Z + 2.56)], .028, n=3, lados=5, ponta="reta", tinta=acesa(LU), grupo=N + "Corda")
def flecha():
    tubo("fh", [(-1.20, -.25, Z + .46), (1.55, -.25, Z + .46)], .035, n=2, lados=6, ponta="reta", tinta=tinta("madeira", "#8a6f9a"), grupo=N + "Flecha"); cristal("fp", .48, .10, 5, ponta=.6, pos=(1.45, -.25, Z + .46), rot=(0, 90, 0), tinta=CR, grupo=N + "Flecha")
    for k in range(3): q = placa(f"fn{k}", [(0, .02, 1), (.42, .02, 1), (.34, .13), (-.08, .15, 1)], .025, centro=False, bisel=.006, tinta=tinta("pena", "#a98fe0", cor2="#efe6ff"), grupo=N + "Flecha"); mover(q, rot=(120 * k, 0, 0), pos=(-1.12, -.25, Z + .46))
flecha()
pegada(N, Z, "Esquerda", x=.20); encaixe(N, "Flecha", (-1.20, -.25, Z + .46), (1, 0, 0), (0, 0, -1)); efeito(N, "Corda", (-1.20, 0, Z)); efeito(N, "Cristal", (-1.3, 0, Z + 2.8)); pivo(N, (.20, 0, Z)); pivo(N + "Corda", (-1.20, 0, Z + .46)); pivo(N + "Flecha", (-1.20, -.25, Z + .46))
fecha(PASTA, "alto", [(.25, 0, Z + .45, 1.9), (-.4, 0, Z + 2.1, 2.1)], clarao=.3, neons={N + "Corda": LU}, solto=("cor", "fh", "fp", "fn0", "fn1", "fn2"))
