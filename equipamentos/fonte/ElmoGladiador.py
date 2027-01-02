"""Elmo do Gladiador: a crista vermelha é para a última fileira também enxergar você."""
# IDEIA     elmo de murmilo que ja caiu na areia mil vezes; cada lasca na crista e uma plateia que gritou
# SILHUETA  aba larga, viseira em T mostrando o rosto, crista alta com um pedaco faltando, pena branca de um lado so
# CORES     60 bronze #b57f48 | 30 crista vermelha | 10 ouro e rubi (sem luz)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("ElmoGladiador", "fantasia", 173); N = "ElmoGladiador"; H = "Head"; G = N + "_Head"; Z = 4.867
BR = tinta("ouro", "#c9863c"); PEL = tinta("pelo", "#a81f27", cor2="#e0452f", eixo="z"); RU = gem("#e0384a", .4)
casca("par", H, [(Z - .68, .69, .69, .68, 6), (Z - .56, .73, .77, .70, 3.2), (Z - .16, .73, .76, .71, 2.2), (Z - .14, .73, .76, .71, 27), (Z + .12, .72, .74, .71, 30), (Z + .14, .72, .74, .71, .3), (Z + .30, .70, .70, .70, .3)], e=.10, n=22, bisel=.02, tinta=BR)
cupula("cup", H, [(Z + .22, .715, .72, .72), (Z + .42, .71, .71, .72), (Z + .60, .62, .62, .64, 3.4), (Z + .74, .42, .42, .44, 3), (Z + .80, .16, .16, .18, 2.4)], bisel=.02, tinta=BR)
cupula("aba", H, [(Z + .10, .99, 1.02, .98, 2.8), (Z + .155, 1.01, 1.04, 1.0, 2.8), (Z + .30, .74, .74, .74, 3.6), (Z + .24, .70, .70, .70, 3.6)][::1], n=22, bisel=.02, tinta=tinta("ouro", "#d99a4a"))
# sobrancelhas, nariz e bochechas
for s in (1, -1):
    q = placa(f"sb{s}", [(.0, -.03, 1), (.0, .10, 1), (.34, .20), (.66, .12, 1), (.36, .04)] if s > 0 else [(-.66, .12, 1), (-.34, .20), (.0, .10, 1), (.0, -.03, 1), (-.36, .04)], .10, centro=False, suave=2, bisel=.025, pos=(0, -.745, Z + .28), rot=(-14, 0, 0), tinta=OURO, grupo=G)
    em_arco(f"bo{s}", H, -83 if s > 0 else -133, -47 if s > 0 else -97, Z - .58, Z - .22, .785, .825, .77, .05, n=5, bisel=.015, tinta=OURO)
    for i, z in enumerate((-.52, -.28)): rebites(f"rb{s}{i}", [(s * .715, -.28, Z + z), (s * .725, .24, Z + z)], .045, normal=(s, 0, 0), tinta=OURO, grupo=G)
placa("nar", [(-.055, .22, 1), (.055, .22, 1), (.06, -.02), (.095, -.20, 1), (0, -.30, 1), (-.095, -.20, 1), (-.06, -.02)], .13, centro=False, bisel=.025, pos=(0, -.735, Z + .06), tinta=OURO, grupo=G)
gema("gem", .10, .08, 8, pos=(0, -.80, Z + .40), rot=(-12, 0, 0), tinta=RU, grupo=G); mover(aro("gma", .115, .06, .04, lados=10, tinta=OURO, grupo=G), rot=(78, 0, 0), pos=(0, -.78, Z + .40))
# porta-crista e crista com falhas
def arco_(f, a0=-62, a1=128, r=.0): return [(f * math.sin(math.radians(a)) * (.98 if a < 0 else 1.0), f * math.cos(math.radians(a)) * .98) for a in np.linspace(a0, a1, 15)]
I_ = arco_(.74); placa("por", arco_(.90, -66, 132) + arco_(.66, -66, 132)[::-1], .20, centro=False, bisel=.03, rot=(0, 0, 90), pos=(0, .02, Z + .06), tinta=OURO, grupo=G)
E_ = []
for k, a in enumerate(np.linspace(-58, 122, 19)): f = 1.34 + .24 * math.sin(math.radians((a + 60) * .95)) - (.05 if k % 2 else 0) - (.26 if k in (7, 8) else 0); E_.append((f * math.sin(math.radians(a)), f * math.cos(math.radians(a)), 1))
placa("cri", E_ + arco_(.84, -58, 122)[::-1], .30, centro=False, bisel=.05, rot=(0, 0, 90), pos=(0, .02, Z + .06), tinta=PEL, grupo=G)
for s in (1, -1):
    for k, a in enumerate(range(-45, 118, 20)): r = math.radians(a); u = Vector((0, math.sin(r), math.cos(r))); tubo(f"ms{s}{k}", [(Vector((s * .135, .02, Z + .06)) + u * .90)[:], (Vector((s * .175, .02, Z + .06)) + u * 1.10)[:], (Vector((s * .15, .02, Z + .06)) + u * (1.28 if k != 3 else 1.14))[:]], [.045, .05, .015], n=4, lados=5, ponta="fina", tinta=PEL, grupo=G)
# pena branca so do lado esquerdo, marca de garra do outro
torno("pps", [(.07, 0), (.08, .06), (.05, .24)], 8, pos=(.72, .10, Z + .30), rot=(0, 12, 0), tinta=OURO, grupo=G)
for i, (a, c, cor) in enumerate(((14, 1.02, "#f2ece0"), (28, .78, "#d8ccba"))): q = placa(f"pn{i}", [(-.03, 0, 1), (.03, 0, 1), (.13, c * .4), (.12, c * .78), (0, c, 1), (-.13, c * .74), (-.12, c * .35)], .05, centro=False, suave=2, bisel=.012, tinta=tinta("pena", cor, cor2="#ffffff"), grupo=G); mover(q, rot=(-16 - 10 * i, 0, 90)); mover(q, rot=(0, a, 0), pos=(.76, .10 + .03 * i, Z + .46))
for i in range(3): garra(f"ar{i}", (-.735, -.12 + .16 * i, Z - .05), (-.755, -.24 + .16 * i, Z - .46), .03, lados=4, tinta=tinta("liso", "#4d3122"), grupo=G)
# protetor de nuca
em_arco("nu", H, 32, 148, Z - .78, Z - .54, .78, .78, .80, .06, n=8, abre=.14, bisel=.015, tinta=BR); em_arco("nub", H, 30, 150, Z - .82, Z - .75, .95, .95, .965, .07, n=8, bisel=.015, tinta=OURO)
veste(N, H)
fecha(PASTA, "corpo", [(0, 0, Z + .3, 2.9), (0, 0, Z + .3, 2.9, (.9, .5, .15))], clarao=.05, solto=[o.name for o in pecas() if o.name.startswith("ms")])
