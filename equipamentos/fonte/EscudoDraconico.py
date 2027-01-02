"""Escudo Dracônico: o olho no centro acompanha quem ataca primeiro."""
# IDEIA     um dragao fechou uma palpebra para dormir e um ferreiro achou que era uma porta; agora e um escudo que abre o olho
# SILHUETA  brasao com chifres, garras abracando as bordas por tras e um olho enorme no meio
# CORES     60 escama verde-azulada #3f7d6a | 30 bronze, osso | 10 iris dourada acesa
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("EscudoDraconico", "fantasia", 167); N = "EscudoDraconico"; Z = 2.0; DO = "#ffc53d"
ESC = tinta("escama", "#34705f", tamanho=.20, cor2="#9fe0b4"); ES2 = tinta("pintura", "#3d7f6b", fio="#a9e6b8"); BZ = metal("#a9713f", "#f5cf98", "#5f3b24"); OS = tinta("osso", "#f1e5c8", cor2="#8a7356"); PEL = tinta("pele", "#4b8f78")
# corpo abaulado: grade do brasao empurrada para a frente
C_ = lambda u, v: None
def meia(z): t = max(0, (z + 1.75) / 3.15); return 1.30 * min(1, (t * 1.75) ** .62) * (1 - .10 * max(0, t - .75) / .25)
def corpo(u, v): z = -1.70 + 3.05 * v; w = meia(z); x = (2 * u - 1) * w; return (x, -.34 * (1 - (x / 1.42) ** 2) * (1 - (z / 2.3) ** 2) + .05, Z + z + .10 * (1 - abs(2 * u - 1)) * (v > .99))
chapa("cor", corpo, 14, 12, .12, tinta=ESC)
def frente(x, z): w = meia(z); return -.34 * (1 - (x / 1.42) ** 2) * (1 - (z / 2.3) ** 2) + .05 - .05
# moldura de bronze em volta
B = [(-meia(z) * 1.0, z) for z in np.linspace(1.35, -1.55, 12)] + [(0, -1.86)] + [(meia(z), z) for z in np.linspace(-1.55, 1.35, 12)]; tubo("mol", [(x, frente(x, z) + .03, Z + z) for x, z in B], .125, n=44, lados=7, achatar=1.0, ponta="reta", tinta=BZ)
tubo("mot", [(-1.20, .0, Z + 1.36), (-.60, -.12, Z + 1.56), (0, -.22, Z + 1.50), (.60, -.12, Z + 1.56), (1.20, .0, Z + 1.36)], .12, n=16, lados=7, ponta="reta", tinta=BZ)
rebites("rb", [(s * meia(z), frente(s * meia(z), z) - .10, Z + z) for s in (1, -1) for z in (.95, .30, -.35, -.95)], .06, tinta=OURO)
# chifres que saem dos cantos, um deles quebrado, e testa com cristas
garra("ch1", (.92, -.05, Z + 1.36), (1.50, -.12, Z + 2.30), .22, (.26, 0, -.05), n=8, lados=8, tinta=OS); tubo("ch2", [(-.92, -.05, Z + 1.36), (-1.28, -.08, Z + 1.62), (-1.42, -.10, Z + 1.92)], [.22, .19, .15], n=6, lados=8, ponta="reta", tinta=OS); aro("ch2a", .190, .13, .06, lados=8, pos=(-1.36, -.092, Z + 1.77), rot=(0, -22, 0), tinta=BZ)
for s in (1, -1): garra(f"cb{s}", (s * .48, -.14, Z + 1.50), (s * .66, -.22, Z + 1.98), .13, (s * .06, 0, 0), n=6, lados=7, tinta=OS); aro(f"ca{s}", .235, .12, .05, lados=9, pos=(s * 1.0, -.055, Z + 1.47), rot=(0, s * 40, 0), tinta=BZ)
# o olho: globo, iris acesa, pupila em fenda e palpebras de placas
OY = -.30; torno("glo", [(.60, 0), (.55, .12), (.36, .26), (.01, .34)], 16, suave=1, pos=(0, OY, Z + .28), rot=(90, 0, 0), tinta=tinta("osso", "#f6e2a0", cor2="#d9813f"))
torno("iri", [(.33, 0), (.30, .05), (.01, .08)], 16, pos=(.05, OY - .26, Z + .29), rot=(90, 0, 0), bisel=.01, tinta=acesa(DO), grupo=N + "Luz"); placa("pup", [(0, .27, 1), (.07, .0), (0, -.27, 1), (-.07, .0)], .06, centro=False, suave=3, bisel=.01, pos=(.06, OY - .345, Z + .29), tinta=tinta("olho", "#1c1016")); torno("bri", [(.05, 0), (.045, .02), (.005, .025)], 8, pos=(.14, OY - .36, Z + .42), rot=(90, 0, 0), bisel=.005, tinta=tinta("liso", "#ffffff"))
for s, h, g in ((1, .42, .17), (-1, -.42, .14)): tubo(f"pal{s}", [(-.92, OY + .12, Z + .28 + .03 * s), (-.50, OY - .12, Z + .28 + h * .86), (0, OY - .22, Z + .28 + h), (.50, OY - .12, Z + .28 + h * .80), (.96, OY + .12, Z + .34 + .02 * s)], [.06, g, g * 1.25, g, .05], n=14, lados=8, tinta=PEL)
for i, x in enumerate((-.56, -.28, .02, .32, .60)): a = 1 - (x / 1.1) ** 2; q = placa(f"pl{i}", [(-.17, 0, 1), (.17, 0, 1), (.15, .20), (0, .34, 1), (-.15, .20)], .10, centro=False, suave=2, bisel=.03, tinta=ES2); mover(q, rot=(24, x * 34, 0), pos=(x, OY + .00 - .16 * a, Z + .40 + .36 * a))
# focinho abaixo do olho: crista de espinhos descendo ate a ponta
for i, (z, r, c) in enumerate(((-.48, .17, .40), (-.86, .15, .34), (-1.20, .12, .28), (-1.50, .09, .22))): garra(f"sp{i}", (0, frente(0, z) + .02, Z + z), (0, frente(0, z) - c, Z + z - .10), r, (0, -.02, .06), lados=6, tinta=OS)
for s in (1, -1):
    for i, (x, z, g) in enumerate(((.42, -.50, 20), (.36, -.90, 14), (.78, -.34, 36))): q = placa(f"pb{s}{i}", [(-.15, 0, 1), (.15, 0, 1), (.13, -.18), (0, -.34, 1), (-.13, -.18)], .09, centro=False, suave=2, bisel=.03, tinta=ES2); mover(q, rot=(-8, s * g * .5, 0), pos=(s * x, frente(x, z) - .03, Z + z + .12))
# garras de bronze e osso que abracam por tras
for s in (1, -1):
    for i, (z, l) in enumerate(((.62, 1), (.18, 1.06), (-.26, .96))): w = meia(z); tubo(f"de{s}{i}", [(s * (w - .30), .22, Z + z), (s * (w + .10), .24, Z + z + .03), (s * (w + .24), .0, Z + z + .02), (s * (w + .08), -.20, Z + z - .02)], [.11, .125, .12, .10], n=9, lados=7, tinta=PEL); garra(f"ga{s}{i}", (s * (w + .11), -.17, Z + z - .01), (s * (w - .26 * l), -.30, Z + z - .10), .085, (.0, -.07, .02), lados=6, tinta=OS)
    organico(f"ma{s}", [bola((s * .78, .26, Z + .18), (.34, .13, .46)), capsula((s * .62, .26, Z + .02), (s * .34, .22, Z - .46), .15, .11)], mistura=.06, triangulos=200, tinta=PEL)
# costas: forro de couro, alca e cabo
placa("for", [(x * .80, z * .84) for x, z in [(-meia(z), z) for z in (1.30, .5, -.3, -1.0)] + [(0, -1.75)] + [(meia(z), z) for z in (-1.0, -.3, .5, 1.30)]], .08, centro=False, suave=2, bisel=.03, pos=(0, .10, Z), tinta=COURO2)
tubo("cab", [(-.50, .12, Z), (-.40, .46, Z), (.40, .46, Z), (.50, .12, Z)], .075, n=8, lados=7, suave=False, ponta="reta", tinta=BZ); torno("cabc", [(.10, -.28), (.11, 0), (.10, .28)], 8, pos=(0, .46, Z), rot=(0, 90, 0), tinta=COURO)
encaixe(N, "PegadaEsquerda", (0, .46, Z), y=(-1, 0, 0), frente=(0, 0, -1)); efeito(N, "Olho", (.05, -.75, Z + .29), (0, -1, 0)); pivo(N, (0, .46, Z)); pivo(N + "Luz", (.05, OY - .26, Z + .29))
fecha(PASTA, "largo", [(0, 0, Z + .4, 2.9), (0, 0, Z, 3.6, (.3, 1, .15))], clarao=.35, neons={N + "Luz": DO}, solto=("iri",))
