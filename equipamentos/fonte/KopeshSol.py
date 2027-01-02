"""Kopesh do Sol Alado: espada curva dos templos do deserto."""
# IDEIA     um escaravelho de ouro abriu as asas para virar guarda e empurra um sol aceso lamina acima
# SILHUETA  lamina em foice, asas abertas na guarda, cobra subindo pelas costas do corte
# CORES     60 ouro #e7b04a | 30 lapis #2c4f9e, turquesa #3fb9ae | 10 sol aceso #ffd36a
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("KopeshSol", "fantasia", 5); N = "KopeshSol"; Z = 1.34
LAPIS = tinta("pintura", "#2b4d9c"); TURQ = tinta("pintura", "#35b3a8"); OURO_V = metal("#d99a3a", "#ffe9a8", "#8a5a1e"); CORAL = tinta("pintura", "#cf5a3c")
fora = [(.15, 0, 1), (.15, .70), (.26, 1.02), (.60, 1.42), (.80, 1.92), (.70, 2.42), (.34, 2.78), (-.10, 2.92, 1)]; dentro = [(.02, 2.62), (.26, 2.32), (.33, 1.92), (.20, 1.58), (-.06, 1.24), (-.16, .90), (-.15, 0, 1)]
L = placa("lam", fora + dentro, .22, centro=False, suave=4, bisel=.03, fio=.20, fio_onde=lambda x, z: (z - 1.0) / .25 if x > .30 or z > 2.5 else 0, pos=(0, 0, Z), tinta=OURO_V)
placa("emb", [(.07, .18, 1), (.07, .74), (.17, 1.08), (.42, 1.46), (.56, 1.92), (.48, 2.32), (.22, 2.58, 1), (.38, 2.26), (.42, 1.92), (.28, 1.52), (.02, 1.18), (-.07, .88), (-.07, .18, 1)], .255, centro=False, suave=3, bisel=.015, pos=(0, 0, Z), tinta=LAPIS)
for i, (x, z, a) in enumerate([(0, .36, 0), (0, .60, 0), (.02, .86, 8), (.16, 1.16, 38), (.38, 1.52, 32), (.50, 1.90, 4), (.42, 2.24, -28)]): placa(f"h{i}", [(-.045, -.07, 1), (.045, -.07, 1), (.045, .07, 1), (-.045, .07, 1)] if i % 2 else "losango", .29, tam=(.11, None) if i % 2 == 0 else None, bisel=.008, pos=(x, 0, Z + z), rot=(0, a, 0), tinta=TURQ if i % 2 else OURO)
# cobra de ouro nas costas da lamina: sobe e levanta a cabeca
P = [(-.17, 0, Z + .10), (-.25, 0, Z + .45), (-.17, 0, Z + .82), (-.28, 0, Z + 1.16), (-.16, 0, Z + 1.50), (-.34, 0, Z + 1.78)]; tubo("cobra", P, [.05, .075, .08, .08, .085, .07], n=22, lados=7, tinta=tinta("escama", "#e2a63c", tamanho=.12, cor2="#ffe9a8"))
placa("capuz", [(0, -.24, 1), (.13, -.12), (.17, .04), (.08, .17), (-.08, .17), (-.17, .04), (-.13, -.12)], .11, centro=False, suave=3, bisel=.03, pos=(-.36, 0, Z + 1.86), rot=(0, 0, 90), tinta=OURO); organico("cabc", [capsula((-.34, 0, Z + 1.98), (-.54, 0, Z + 1.96), .085, .05)], mistura=.02, triangulos=160, tinta=OURO)
for s in (1, -1): gema(f"oc{s}", .028, .03, 6, pos=(-.44, s * -.07, Z + 2.0), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#ff5a3c", .6))
# guarda: escaravelho com tres fileiras de pena esmaltada de cada lado
for s in (1, -1):
    for i, (c, a, t, e) in enumerate(((.98, 78, TURQ, .17), (.80, 96, LAPIS, .21), (.60, 114, CORAL, .25))): placa(f"asa{s}{i}", [(-.10, 0, 1), (.10, 0, 1), (.15, c * .55), (.06, c, 1), (-.12, c * .8)], e, centro=False, suave=3, bisel=.03, pos=(s * .10, 0, Z - .04 - .07 * i), rot=(0, s * a, 0), tinta=t)
    placa(f"osso{s}", [(-.07, 0, 1), (.07, 0, 1), (.07, .8), (0, 1.06, 1), (-.06, .8)], .29, centro=False, suave=3, bisel=.03, pos=(s * .08, 0, Z + .06), rot=(0, s * 74, 0), tinta=OURO)
E_ = organico("esc", [bola((0, -.16, Z - .10), (.20, .12, .25)), bola((0, -.17, Z + .15), (.13, .09, .09)), bola((0, .16, Z - .10), (.20, .12, .25)), bola((0, .17, Z + .15), (.13, .09, .09)), bola((0, 0, Z - .02), (.17, .20, .24))], mistura=.03, triangulos=620, tinta=tinta("pintura", "#2fa79d"))
verso(placa("linha", [(-.013, -.22, 1), (.013, -.22, 1), (.013, .12, 1), (-.013, .12, 1)], .03, bisel=.006, pos=(0, -.275, Z - .11), tinta=OURO))
for s in (1, -1): verso(garra(f"pata{s}", (s * .12, -.20, Z + .12), (s * .15, -.15, Z + .44), .035, (s * .10, -.02, 0), lados=5, tinta=OURO))
torno("sol", [(.02, 0), (.20, 0), (.225, .17), (.20, .34), (.02, .34)], 16, pos=(0, .17, Z + .42), rot=(90, 0, 0), bisel=.03, tinta=tinta("gema", "#ffc94a", aceso=.75)); argola("halo", .235, .045, pos=(0, 0, Z + .42), lados=16, sec=6, tinta=OURO)
# cabo de lapis com aneis e pomo de lotus
torno("cab", [(.15, .30), (.175, .55), (.17, .85), (.14, 1.16)], 12, suave=2, tinta=LAPIS)
for i, z in enumerate((.36, .56, .76, .96, 1.13)): aro(f"an{i}", .168 if i in (1, 2) else .158, .07, .04, lados=12, pos=(0, 0, z), tinta=OURO if i % 2 == 0 else TURQ)
for k in range(6): a = 60 * k; q = placa(f"pet{k}", [(-.07, 0, 1), (.07, 0, 1), (.10, .18), (0, .36, 1), (-.10, .18)], .05, centro=False, suave=2, bisel=.012, tinta=OURO if k % 2 else TURQ); mover(q, rot=(158, 0, a), pos=graus(a + 90, .10, .34))
torno("pom", [(.02, 0), (.13, .05), (.16, .18), (.12, .32)], 10, suave=3, pos=(0, 0, 0), tinta=OURO)
pegada(N, .76); rastro(N, (.2, 0, Z + 1.0), (.1, 0, Z + 2.9)); efeito(N, "Sol", (0, -.2, Z + .42)); pivo(N, (0, 0, .76))
fecha(PASTA, "alto", [(0, 0, Z + .05, 2.0), (.1, 0, Z + 1.7, 2.0)])
