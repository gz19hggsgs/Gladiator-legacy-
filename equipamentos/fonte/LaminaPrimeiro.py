"""Lâmina do Primeiro Gladiador: montante divino."""
# IDEIA     a lamina lembra todos os nomes: eles correm acesos pelo sulco; a guarda sao as asas da estatua que caiu na Arena
# SILHUETA  montante largo com dois ganchos perto da guarda, asas de tres penas varridas para cima, louro em volta da base
# CORES     60 marfim #e9e2d0 | 30 ouro | 10 ciano aceso
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("LaminaPrimeiro", "fantasia", 7); N = "LaminaPrimeiro"; Z = 1.98
MARFIM = metal("#ddd6c6", "#ffffff", "#8a6a36"); OURO2 = tinta("ouro", "#f8d070")
lamina("lam", 4.35, 1.34, .30, [(0, .30, .30), (.05, .33, .33), (.10, .28, .28), (.16, .27, .27), (.60, .34, .34), (.78, .47, .47), (.86, .42, .42), (1, .01, .01)], fio=.30, sulco=.34, sulco_ate=.80, prof_sulco=.36, pos=(0, 0, Z), tinta=MARFIM)
placa("veia", [(-.095, 0, 1), (.095, 0, 1), (.07, 2.1), (.12, 2.9), (0, 3.45, 1), (-.12, 2.9), (-.07, 2.1)], .215, centro=False, bisel=.02, pos=(0, 0, Z + .42), tinta=acesa("#6fe9f5"), grupo=N + "Luz")
runas("nomes", 5, .30, 1.9, .17, .05, pos=(0, -.11, Z + .95), tinta=OURO, frente_e_tras=.22)
for s in (1, -1):                                                 # ganchos da base
    placa(f"gan{s}", [(0, 0, 1), (.20, .02), (.44, .26), (.56, .62, 1), (.30, .46), (0, .44, 1)] if s > 0 else [(0, 0, 1), (0, .44, 1), (-.30, .46), (-.56, .62, 1), (-.44, .26), (-.20, .02)], .24, centro=False, suave=3, bisel=.03, fio=.10, pos=(s * .22, 0, Z + .46), tinta=OURO2)
    for i, (c, a, z, e) in enumerate(((1.62, 50, .10, .17), (1.34, 70, -.02, .22), (1.02, 92, -.14, .27), (.66, 116, -.24, .31))):      # asas
        placa(f"asa{s}{i}", [(-.15, 0, 1), (.15, 0, 1), (.20, c * .55), (.05, c, 1), (-.08, c * .86, 1), (-.12, c * .66), (-.17, c * .62, 1), (-.16, c * .35)] if s > 0 else [(-.15, 0, 1), (.15, 0, 1), (.16, c * .35), (.17, c * .62, 1), (.12, c * .66), (.08, c * .86, 1), (-.05, c, 1), (-.20, c * .55)], e, centro=False, suave=2, bisel=.035, pos=(s * .14, 0, Z + z), rot=(0, s * a, 0), tinta=OURO if i % 2 else OURO2)
caixa("g", (.66, .52, .60), (0, 0, Z - .36), bisel=.10, afinar=(.74, .86), tinta=OURO); placa("esc", "escudo", .60, tam=(.44, None), bisel=.03, pos=(0, 0, Z - .04), tinta=MARFIM)
for s in (1, -1): gema(f"j{s}", .20, .16, 8, pos=(0, -s * .29, Z - .02), rot=(0, 0, 0 if s > 0 else 180), tinta=gem(CIANO, .6)); argola(f"ja{s}", .205, .045, pos=(0, -s * .29, Z - .02), lados=12, sec=6, tinta=OURO)
# coroa de louro abracando a base da lamina
for s in (1, -1):
    for v in (1, -1):
        for i in range(5): a = 14 + 15 * i; c = Vector((s * math.sin(math.radians(a)) * .42, -v * (.20 - .012 * i), Z + .34 + .52 * (1 - math.cos(math.radians(a)))  + .05 * i)); q = placa(f"lo{s}{v}{i}", [(-.005, 0, 1), (.065, .11), (0, .27, 1), (-.065, .11)], .045, centro=False, suave=2, bisel=.01, tinta=tinta("folha", "#c9b24a", cor2="#fff0a8", nervura=3)); mover(q, rot=(0, s * (68 - 15 * i), 0), pos=c)
# cabo para duas maos
torno("cab", [(.15, .46), (.185, .78), (.155, 1.06), (.18, 1.34), (.155, 1.64)], 12, suave=3, tinta=tinta("couro", "#efe4cf")); enrolar("fio1", [.165, .20, .17, .195, .17], .50, 1.60, 9, .05, .03, lados=8, tinta=OURO); aro("am", .185, .10, .05, lados=12, pos=(0, 0, 1.06), tinta=OURO)
torno("gola", [(.16, 0), (.26, .05), (.24, .14), (.18, .18)], 10, pos=(0, 0, 1.50), tinta=OURO); torno("pom", [(.14, 0), (.27, .08), (.31, .22), (.24, .38), (.16, .46)], 8, pos=(0, 0, .04), facetado=True, tinta=OURO); cristal("pk", .44, .12, 6, pos=(0, 0, .16), rot=(0, 180, 0), tinta=tinta("cristal", CIANO, aceso=.6))
for k in range(4): garra(f"pg{k}", graus(45 + 90 * k, .22, .16), graus(45 + 90 * k, .06, -.16), .05, graus(45 + 90 * k, .08), lados=5, tinta=OURO)
pegada(N, 1.36); pegada(N, .74, "Esquerda"); rastro(N, (0, 0, Z + .9), (0, 0, Z + 4.3)); efeito(N, "Veia", (0, 0, Z + 2.0)); pivo(N, (0, 0, 1.36)); pivo(N + "Luz", (0, 0, 1.36))
fecha(PASTA, "alto", clarao=.25, perto=[(0, 0, Z + .1, 2.6), (0, 0, Z + 2.9, 2.4)], neons={N + "Luz": "#6fe9f5"})
