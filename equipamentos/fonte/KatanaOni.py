"""Katana do Oni Selado: a lamina sai da boca de um demonio amarrado."""
# IDEIA     um oni engoliu a espada do monge; selaram a boca dele com corda sagrada e papeis, mas a raiva racha o aco por dentro
# SILHUETA  lamina larga com dentes nas costas, mascara com chifres tortos na guarda, papeis voando para tras
# CORES     60 aco queimado #3d3644 | 30 laca vermelha #b3302f, ouro velho | 10 brasa #ff7a2e
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("KatanaOni", "fantasia", 11); N = "KatanaOni"; Z = 1.95
LACA = tinta("pintura", "#b4302f"); ACO_Q = metal("#453d4d", "#d8c4c0", "#2a2430"); CHI = tinta("osso", "#ecd8b0", cor2="#4a2f2a"); BR = "#ff7a2e"; VELHO = metal("#a97a3a", "#f4d490")
# fio no lado de fora da curva, dentes nas costas
c = [(.16, 0, 1), (.15, .9), (.0, 1.9), (-.24, 2.9), (-.44, 3.45), (-.82, 3.97, 1), (-.68, 3.50), (-.64, 3.0, 1), (-.50, 2.86), (-.50, 2.45, 1), (-.34, 2.30), (-.38, 1.85, 1), (-.22, 1.70), (-.29, 1.20, 1), (-.13, 1.05), (-.24, .55), (-.18, 0, 1)]
L = placa("lam", c, .20, centro=False, suave=2, bisel=.03, fio=.20, fio_onde=lambda x, z: 1 if x > .05 - .047 * z * z else 0, pos=(0, 0, Z), tinta=ACO_Q)
for i, q in enumerate(([(-.1, Z + .40), (.25, Z + .80), (-.05, Z + 1.15), (.2, Z + 1.50)], [(-.1, Z + 1.95), (.25, Z + 2.2), (0, Z + 2.6)], [(.0, Z + 2.95), (-.1, Z + 3.2)])): trinca(f"vr{i}", L, q, .075, 2, brilho=BR, luz=N + "Luz")
# a mascara: testa, bochecha, nariz e queixo, nos dois lados da guarda
def cara():
    f = organico("cara", [bola((0, -.10, Z - .20), (.40, .24, .40)), par(capsula((.05, -.33, Z + .02), (.32, -.24, Z + .13), .075, .055)), bola((0, -.36, Z - .17), (.09, .10, .09)), par(bola((.075, -.34, Z - .19), (.05, .06, .05))), par(bola((.23, -.27, Z - .24), (.11, .09, .10))), capsula((-.16, -.25, Z - .50), (.16, -.25, Z - .50), .10, .10), par(tirar(bola((.16, -.35, Z - .07), (.075, .07, .042)), cor="#1a0f16")), tirar(bola((0, -.36, Z - .375), (.20, .12, .07)), cor="#2a0d14")], mistura=.03, triangulos=900, tinta=LACA)
    for s in (1, -1):
        gema(f"ol{s}", .05, .05, 6, (1.2, .7), pos=(s * .155, -.285, Z - .075), tinta=gem("#ffc04a", .9)); garra(f"pr{s}", (s * .12, -.33, Z - .46), (s * .15, -.40, Z - .22), .045, (s * .03, -.03, 0), tinta=CHI); garra(f"dc{s}", (s * .055, -.32, Z - .33), (s * .05, -.35, Z - .43), .03, lados=5, tinta=CHI)
        garra(f"sb{s}", (s * .04, -.37, Z + .03), (s * .38, -.24, Z + .22), .05, (0, -.02, .03), lados=5, tinta=tinta("pelo", "#e9d9bd"))
verso(nova(cara))
for s, t in ((1, 1.0), (-1, .72)): P = [(s * .22, 0, Z + .05), (s * .58, 0, Z + .20), (s * (.82 if s > 0 else .74), 0, Z + .20 + .52 * t), (s * (.64 if s > 0 else .80), 0, Z + .20 + 1.0 * t)]; tubo(f"chi{s}", P, [.14, .125, .09, .015], n=11, lados=8, aneis=4, fundo_anel=.14, ponta="fina", tinta=CHI)
aro("quebra", .115, .12, .05, lados=8, pos=(-.76, 0, Z + .46), rot=(0, -6, 0), tinta=VELHO)
for s in (1, -1): garra(f"or{s}", (s * .34, 0, Z - .16), (s * .66, 0, Z - .02), .10, (0, 0, -.06), tinta=LACA)
# corda sagrada, nos e papeis de selo
mover(argola("shi", .34, .075, lados=14, sec=7, tinta=tinta("corda", "#e2cf9f")), rot=(90, 0, 0), pos=(0, 0, Z + .20), esc=(1, .62, 1))
for i, (x, y, r, d) in enumerate(((.82, -.03, -8, -1), (-.76, .02, 7, -1), (.60, .05, 4, 1))):
    zz = [(-.07, 0, 1), (.07, 0, 1), (.07, -.16, 1), (.14, -.16, 1), (.14, -.34, 1), (.07, -.34, 1), (.07, -.52, 1), (-.06, -.52, 1), (-.06, -.30, 1), (.0, -.30, 1), (.0, -.20, 1), (-.07, -.20, 1)]; placa(f"pap{i}", zz, .03, centro=False, bisel=.006, pos=(x, y, Z + (.42 if i < 2 else .20)), rot=(d * 10, r, 0), tinta=tinta("tecido", "#f6efdd")); placa(f"sel{i}", [(-.02, -.10, 1), (.02, -.10, 1), (.02, .05, 1), (-.02, .05, 1)], .036, bisel=.004, pos=(x + .02, y + d * .012, Z + (.35 if i < 2 else .13)), rot=(d * 10, r, 0), tinta=tinta("pintura", "#b4302f"))
# cabo com trancado preto sobre laca, e contas de oracao
tubo("cab", [(0, 0, .26), (.02, 0, .85), (0, 0, 1.56)], [.155, .175, .165], n=5, lados=10, ponta="reta", tinta=LACA)
trancado("tr", [.168, .186, .178], .30, 1.48, 4, .12, lados=8, tinta=tinta("couro", "#2e2731"))
torno("fuc", [(.17, 0), (.24, .05), (.22, .14)], 10, pos=(0, 0, 1.46), tinta=VELHO); torno("kas", [(.05, 0), (.20, .04), (.22, .16), (.17, .24)], 8, pos=(0, 0, .06), facetado=True, tinta=VELHO)
K = curva([(.14, -.06, .16), (.34, -.16, .06), (.44, -.16, -.16), (.34, -.14, -.40), (.16, -.12, -.44), (.08, -.12, -.24), (.10, -.10, .0), (.10, -.06, .12)], 12)
tubo("lin", [q[:] for q in K[:-1]], .016, n=12, lados=4, fechado=True, tinta=tinta("corda", "#3a2a24"))
for i, p in enumerate(K[:-1]): torno(f"ct{i}", [(.01, -.06), (.06, 0), (.01, .06)], 6, pos=p, tinta=tinta("gema", "#7a2b2b", aceso=0) if i % 4 else OURO)
pegada(N, 1.12); pegada(N, .56, "Esquerda"); rastro(N, (.05, 0, Z + .7), (-.78, 0, Z + 3.9)); efeito(N, "Brasa", (-.08, 0, Z + 1.6)); efeito(N, "Boca", (0, -.35, Z - .35), (0, -1, .3)); pivo(N, (0, 0, 1.12)); pivo(N + "Luz", (0, 0, 1.12))
fecha(PASTA, "alto", [(0, 0, Z - .1, 2.1), (-.3, 0, Z + 2.4, 2.2)], clarao=.3, neons={N + "Luz": BR})
