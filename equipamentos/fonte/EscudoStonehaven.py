"""Escudo de Stonehaven: tábuas de barco, umbo de ferro e muita teimosia."""
# IDEIA     o barco de pesca do avô afundou; o neto fez um escudo com o casco, e as cracas vieram junto
# SILHUETA  redondo com proa de dragao passando da borda, mordida de machado embaixo, flechas espetadas
# CORES     60 tabuas vermelho gasto e creme | 30 ferro, corda | 10 ouro e estrela-do-mar laranja (sem luz)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("EscudoStonehaven", "fantasia", 163); N = "EscudoStonehaven"; Z = 1.85; R = 1.58
VE = tinta("madeira", "#a8483b", cor2="#5d2a2b", veio=1.2); CR = tinta("madeira", "#dcc79c", cor2="#9a7f58"); NOVA = tinta("madeira", "#8b6a47"); CDA = tinta("corda", "#d9bd86"); FE = metal("#68708a", "#e4ebfa", "#3f4459")
def borda(x, r): return math.sqrt(max(.05, r * r - x * x))
xs = [-1.56, -1.10, -.62, -.16, .30, .78, 1.20, 1.56]
for i, (a, b) in enumerate(zip(xs, xs[1:])):
    a += .012; b -= .012; n = 6; top = [(a + (b - a) * k / n, borda(a + (b - a) * k / n, R)) for k in range(n + 1)]; bot = [(x, -z) for x, z in top[::-1]]
    if i == 5: bot = [(b, -borda(b, R)), (1.06, -.98, 1), (1.00, -.62, 1), (.90, -.98, 1), (a, -borda(a, R))]        # mordida de machado
    placa(f"tb{i}", [(x, z, 1) if k in (0, n) else (x, z) for k, (x, z) in enumerate(top)] + [q if len(q) == 3 else (*q, 1) for q in ([bot[0]] + bot[1:-1] + [bot[-1]])], .17 + .03 * (i % 2), centro=False, bisel=.03, pos=(0, .02 * ((i * 7) % 3 - 1), Z), tinta=VE if i in (0, 1, 5, 6) else NOVA if i == 4 else CR)
# borda de corda com chapas de ferro
C_ = [graus(a, R + .02) for a in np.linspace(-38, 302, 30)]; tubo("cor", [(p.x, 0, Z + p.y) for p in C_], .105, n=34, lados=7, ponta="reta", aneis=34, fundo_anel=.16, tinta=CDA)
for i, a in enumerate((-36, 8, 52, 128, 172, 216, 262, 300)):
    q = placa(f"ch{i}", [(-.20, -.16, 1), (.20, -.16, 1), (.17, .15, 1), (-.17, .15, 1)], .36, centro=False, bisel=.03, tinta=FE); p = graus(a, R); mover(q, rot=(0, 90 - a, 0), pos=(p.x, 0, Z + p.y)); p = graus(a, R - .03); rebites(f"rc{i}", [(p.x, -.18, Z + p.y)], .055, tinta=OURO)
# umbo: cupula de ferro com espiral e quatro bracos
U = lambda o, y=0, g=0: mover(o, rot=(90, 0, 0), pos=(0, y, Z))
U(torno("umb", [(.64, 0), (.62, .07), (.46, .10), (.42, .24), (.30, .38), (.13, .46), (.02, .47)], 16, bisel=.03, tinta=FE), -.08); U(aro("uma", .53, .10, .05, lados=16, tinta=OURO), -.14); torno("ump", [(.15, 0), (.13, .06), (.06, .13), (.01, .34)], 8, pos=(0, -.53, Z), rot=(90, 0, 0), tinta=OURO)
for a in (45, 135, 225, 315):
    q = placa(f"br{a}", [(-.13, .50, 1), (.13, .50, 1), (.10, .78), (.24, .98), (.16, 1.12), (0, 1.02, 1), (-.16, 1.12), (-.24, .98), (-.10, .78)], .09, centro=False, suave=2, bisel=.025, tinta=FE); mover(q, rot=(0, 90 - a, 0), pos=(0, -.13, Z)); p = graus(a, .72); rebites(f"rd{a}", [(p.x, -.17, Z + p.y)], .05, tinta=OURO)
# proa de dragao no alto, passando da borda
P_ = [(0, -.10, Z + .98), (0, -.24, Z + 1.35), (0, -.30, Z + 1.70), (.02, -.28, Z + 2.00)]; organico("pro", [cadeia(P_, [.15, .17, .165, .15], n=8), capsula((.04, -.30, Z + 2.03), (.40, -.38, Z + 1.98), .155, .10), capsula((.10, -.30, Z + 1.88), (.34, -.36, Z + 1.80), .09, .06), tirar(capsula((.30, -.36, Z + 1.89), (.46, -.38, Z + 1.87), .03, .05), cor="#4a1f1c"), tirar(bola((.16, -.44, Z + 2.08), (.05, .05, .045)), cor="#2a1612"), tirar(bola((.16, -.15, Z + 2.08), (.05, .05, .045)), cor="#2a1612")], mistura=.05, triangulos=620, tinta=tinta("madeira", "#7c5236", veio=1.2))
for i, (x, z, c) in enumerate(((-.10, 2.14, .30), (-.15, 1.96, .26), (-.16, 1.76, .22), (-.15, 1.56, .18))): garra(f"cs{i}", (x + .05, -.27, Z + z), (x - c, -.27, Z + z + .12), .075, (.0, 0, .05), lados=5, tinta=OURO)
for s in (1, -1): gema(f"ol{s}", .035, .03, 6, pos=(.16, -.29 - s * .115, Z + 2.08), rot=(0, 0, 0 if s > 0 else 180), tinta=OURO); garra(f"or{s}", (.02, -.29 - s * .10, Z + 2.12), (-.10, -.29 - s * .22, Z + 2.38), .05, lados=5, tinta=OURO)
# duas flechas que ficaram, remendo com pregos, cracas e uma estrela-do-mar
for i, (x, z, d) in enumerate(((-.96, .62, (-.35, -1, .30)), (-.66, .88, (-.05, -1, .42)))):
    p = Vector((x, -.06, Z + z)); d = Vector(d).normalized(); tubo(f"fl{i}", [p[:], (p + d * .95)[:]], .032, n=2, lados=6, ponta="reta", tinta=MADEIRA)
    for k in range(3): q = placa(f"fp{i}{k}", [(.01, .62, 1), (.11, .70, 1), (.11, .94, 1), (.01, .88, 1)], .025, centro=False, bisel=.005, tinta=tinta("pena", "#e9e2d6" if i else "#4f7fb0", cor2="#ffffff")); mover(q, rot=(0, 0, 120 * k)); apontar(q, p, p + d)
placa("rem", [(-.30, -.13, 1), (.32, -.17, 1), (.30, .12, 1), (-.33, .16, 1)], .07, centro=False, bisel=.02, pos=(-1.0, -.13, Z - .46), rot=(0, 24, 0), tinta=NOVA); rebites("rr", [(-1.22, -.17, Z - .30), (-1.20, -.17, Z - .44), (-.80, -.17, Z - .50), (-.77, -.17, Z - .64)], .035, tinta=FE)
for i, (x, z, r) in enumerate(((-.42, -1.20, .13), (-.24, -1.32, .10), (-.56, -1.02, .09), (-.30, -1.08, .08), (-.66, -1.22, .09))): torno(f"ck{i}", [(r, 0), (r * .75, r * .75), (r * .5, r * .9), (r * .36, r * .55)], 7, pos=(x, -.10, Z + z), rot=(90, 0, 0), facetado=True, bisel=.01, tinta=tinta("osso", "#e9e3da", cor2="#8a8298"))
q = placa("est", [(r * math.sin(math.radians(36 * k)), r * math.cos(math.radians(36 * k))) for k in range(10) for r in [(.24 if k % 2 == 0 else .09)]], .09, centro=False, suave=2, bisel=.03, pos=(.56, -.15, Z + 1.04), rot=(0, 14, 0), tinta=tinta("pintura", "#e8813a", fio="#ffc98a"))
# costas: travessa, alca do braco e cabo
for i, z in enumerate((.62, -.70)): caixa(f"tv{i}", (2.5 - .2 * i, .13, .24), (0, .15, Z + z - .12), bisel=.03, tinta=MADEIRA2); rebites(f"rt{i}", [(x, .225, Z + z) for x in (-.95, -.32, .32, .95)], .04, normal=(0, 1, 0), tinta=FE)
tubo("cab", [(-.52, .12, Z), (-.42, .40, Z), (.42, .40, Z), (.52, .12, Z)], .075, n=8, lados=7, suave=False, ponta="reta", tinta=FE); torno("cabc", [(.10, -.30), (.11, 0), (.10, .30)], 8, pos=(0, .40, Z), rot=(0, 90, 0), tinta=COURO)
encaixe(N, "PegadaEsquerda", (0, .40, Z), y=(-1, 0, 0), frente=(0, 0, -1)); pivo(N, (0, .40, Z)); efeito(N, "Umbo", (0, -.9, Z), (0, -1, 0))
fecha(PASTA, "largo", [(0, 0, Z + .5, 3.0), (.1, 0, Z, 3.4, (.25, 1, .2))], clarao=.1)
