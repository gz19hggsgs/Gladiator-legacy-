"""Lança do Dragão de Bambu: o dragao da festa que aprendeu a morder."""
# IDEIA     a cabeca do dragao de desfile foi presa num bambu que ainda brota; a lingua dele e a lamina
# SILHUETA  cabeca de dragao de boca aberta, lamina em labareda, juba vermelha em volta, brotos no cabo
# CORES     60 bambu #a9b45c | 30 vermelho laca, ouro | 10 perola de jade
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("LancaBambu", "fantasia", 59); N = "LancaBambu"; Z = 5.35
LACA = tinta("pintura", "#c23327"); BAM = tinta("pintura", "#a3ae55", fio="#dfe3a0"); FO = tinta("folha", "#5f9a48", cor2="#c7e07f", nervura=3); JUBA = tinta("pelo", "#d8402c", cor2="#ffb05a"); CRE = tinta("osso", "#fbf0d8")
# bambu com nos
NOS = [.28, 1.12, 2.02, 2.96, 3.92, 4.82]
for i, (a, b) in enumerate(zip(NOS, NOS[1:] + [5.32])): torno(f"bm{i}", [(.125, 0), (.108, .10), (.108, b - a - .10), (.125, b - a)], 9, pos=(.02 * math.sin(i * 1.7), 0, a), tinta=tinta("pintura", ("#a3ae55", "#96a54e", "#aeb660")[i % 3])); aro(f"no{i}", .125, .06, .03, lados=9, pos=(.02 * math.sin(i * 1.7), 0, a), tinta=BAM)
for i, (z, g, c) in enumerate(((3.92, 200, .55), (3.94, 168, .42), (1.12, 20, .44), (1.13, -14, .34), (2.96, 190, .36))): p = (.10 * math.copysign(1, math.cos(math.radians(g))), 0, z); q = folha(f"fo{i}", c, .13, .025, cair=.35, tinta=FO); mover(q, rot=(38, 0, g + 90), pos=p)
# cabeca do dragao virada para cima
organico("cab", [bola((0, 0, Z + .12), (.30, .28, .30)), capsula((-.10, 0, Z + .30), (-.24, 0, Z + .86), .22, .13), bola((-.25, 0, Z + .90), (.13, .17, .11)), par(bola((0, 0, 0), .001)) if False else bola((-.20, 0, Z + .46), (.18, .24, .14)), tirar(capsula((.10, 0, Z + .60), (.05, 0, Z + .95), .14, .12), cor="#5a1414")], mistura=.07, triangulos=760, tinta=LACA)
organico("qxo", [capsula((.14, 0, Z + .22), (.42, 0, Z + .62), .17, .09), bola((.44, 0, Z + .66), (.09, .12, .07))], mistura=.05, triangulos=300, tinta=LACA)
for s in (1, -1):
    gema(f"ol{s}", .095, .08, 8, pos=(-.10, -s * .235, Z + .40), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#ffe08a", .6)); gema(f"pu{s}", .04, .05, 6, (.6, 1.3), pos=(-.10, -s * .30, Z + .41), rot=(0, 0, 0 if s > 0 else 180), tinta=tinta("olho", "#201018"))
    tubo(f"sb{s}", [(.06, -s * .24, Z + .36), (-.12, -s * .30, Z + .54), (-.34, -s * .26, Z + .50)], [.05, .07, .02], n=6, lados=6, ponta="fina", tinta=OURO)
    tubo(f"ch{s}", [(-.16, -s * .16, Z + .24), (-.42, -s * .26, Z + .16), (-.66, -s * .24, Z + .34), (-.86, -s * .30, Z + .26)], [.07, .055, .04, .012], n=9, lados=6, ponta="fina", tinta=OURO); garra(f"ch2{s}", (-.48, -s * .255, Z + .20), (-.58, -s * .32, Z - .04), .035, lados=5, tinta=OURO)
    tubo(f"bg{s}", [(-.24, -s * .13, Z + .92), (-.44, -s * .28, Z + 1.06), (-.52, -s * .34, Z + .82), (-.74, -s * .40, Z + .76)], [.03, .027, .02, .008], n=9, lados=5, ponta="fina", tinta=OURO)
    garra(f"df{s}", (-.13, -s * .10, Z + .84), (.03, -s * .11, Z + .93), .04, (.0, 0, .03), lados=5, tinta=CRE); garra(f"dq{s}", (.38, -s * .075, Z + .64), (.27, -s * .07, Z + .80), .035, lados=5, tinta=CRE)
# lingua-lamina em labareda e perola de jade
lamina("lam", 1.85, .62, .17, "chama", fio=.34, sulco=.24, pos=(.06, 0, Z + .42), rot=(0, 2, 0), tinta=metal("#b9c3cf", "#ffffff", "#8a3a2a")); torno("prl", [(.01, -.13), (.10, -.08), (.13, 0), (.10, .08), (.01, .13)], 10, pos=(.13, 0, Z + .58), tinta=gem("#8ff0c0", .5))
# juba: gola de mechas em duas camadas
for k in range(11):
    a = 360 / 11 * k; d = graus(a); mecha(f"jb{k}", [(d * .16 + Vector((0, 0, Z + .02)))[:], (d * .40 + Vector((0, 0, Z + .02)))[:], (d * .50 + Vector((0, 0, Z - .24)))[:], (d * (.38 + .08 * (k % 2)) + Vector((0, 0, Z - .58 - .14 * (k % 3))))[:]], .20, .5, n=5, tinta=JUBA)
for i, z in enumerate((.30, .52, .76)): garra(f"cr{i}", (-.18 - .05 * i, 0, Z + z), (-.48 - .03 * i, 0, Z + z + .20), .08, (0, 0, -.03), lados=5, tinta=JUBA)
torno("gol", [(.13, 0), (.20, .05), (.22, .16), (.15, .22)], 10, pos=(0, 0, Z - .24), tinta=OURO)
# punhos, sininho e ponteira
for n_, z0, z1 in (("p1", 3.15, 3.80), ("p2", 1.35, 1.92)): enrolar(n_, .115, z0, z1, 5, .11, .04, lados=8, tinta=tinta("tecido", "#a62c26"))
corda("cs", [(.12, -.06, 4.82), (.24, -.12, 4.62), (.23, -.12, 4.46)], .022, tinta=tinta("corda", "#d8483c")); torno("sino", [(.10, 0), (.085, .03), (.07, .11), (.02, .15)], 9, pos=(.23, -.12, 4.31), tinta=OURO)
torno("pt", [(.03, 0), (.13, .10), (.15, .30)], 9, pos=(0, 0, 0), tinta=OURO)
pegada(N, 3.45); pegada(N, 1.64, "Esquerda"); rastro(N, (.06, 0, Z + .9), (.1, 0, Z + 2.25)); efeito(N, "Perola", (.13, 0, Z + .6)); pivo(N, (0, 0, 3.45))
fecha(PASTA, "alto", [(-.1, 0, Z + .55, 2.2), (-.05, 0, Z + .2, 1.9, (.9, -1, .1))], clarao=.2)
