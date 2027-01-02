"""Martelo Taiko do Trovão: o tambor do deus do raio virou martelo."""
# IDEIA     Raijin esqueceu um tambor na montanha; cada pancada ainda chama trovao, e os tambores menores respondem
# SILHUETA  tambor deitado com arco de cinco tamborzinhos por cima, como a aureola do deus
# CORES     60 laca vermelha #b8322c | 30 couro creme, ouro, preto | 10 selo de raio aceso #ffe06a
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MarteloTaiko", "fantasia", 73); N = "MarteloTaiko"; Z = 4.0; RA = "#ffe372"
LACA = tinta("pintura", "#b4302a"); PELE = tinta("couro", "#efe0bd"); PRETO = tinta("pintura", "#2c2733"); NUV = tinta("pintura", "#3f4f86", fio="#a9bbe8")
tubo("has", [(0, 0, .28), (0, 0, 1.8), (0, 0, Z + .1)], [.135, .145, .15], n=5, lados=9, ponta="reta", tinta=tinta("madeira", "#3a2c33"))
# tambor deitado no eixo X
def deita(o, x=0): mover(o, rot=(0, 90, 0), pos=(x, 0, Z)); return o
deita(torno("cor", [(.62, -.92), (.76, -.55), (.80, 0), (.76, .55), (.62, .92)], 16, suave=2, tinta=LACA))
for s in (1, -1):
    deita(torno(f"pl{s}", [(.02, 0), (.60, 0), (.66, .05), (.655, .17), (.02, .17)] if s > 0 else [(.02, -.17), (.655, -.17), (.66, -.05), (.60, 0), (.02, 0)], 16, bisel=.02, tinta=PELE), s * .92 if s > 0 else -.92); deita(aro(f"ar{s}", .685, .16, .05, lados=16, tinta=OURO), s * .86)
    for k in range(3):                   # mitsudomoe: tres virgulas do trovao
        cab = [(.20 + .15 * math.cos(a), .02 + .15 * math.sin(a)) for a in np.linspace(math.radians(-150), math.radians(55), 8)]; fora = [(.43 * math.cos(a), .43 * math.sin(a)) for a in np.linspace(math.radians(38), math.radians(128), 7)]; dentro = [(r * math.cos(a), r * math.sin(a)) for r, a in zip((.35, .27, .20, .14), np.radians((112, 88, 62, 44)))]
        v = placa(f"tm{s}{k}", cab + fora + dentro, .05, centro=False, bisel=.012, tinta=tinta("pintura", ("#2c2733", "#b4302a", "#c8a23a")[k])); mover(v, rot=(0, 120 * k, 0)); mover(v, rot=(0, 0, 90 if s > 0 else -90), pos=(s * 1.09, 0, Z))
for s in (1, -1): deita(aro(f"cd{s}", .79, .09, .05, lados=16, tinta=tinta("corda", "#e5cf98")), s * .44)
rebites("tx", [(s * .68, .70 * math.cos(math.radians(a)), Z + .70 * math.sin(math.radians(a))) for s in (1, -1) for a in range(0, 360, 36)], .06, normal=[(0, math.cos(math.radians(a)), math.sin(math.radians(a))) for s in (1, -1) for a in range(0, 360, 36)], tinta=OURO)
# nuvens que abracam o tambor e prendem no cabo
esp = lambda cx, cz, r, g, n=9: [(cx + r * (1 - .55 * k / n) * math.cos(math.radians(g + 44 * k)), cz + r * (1 - .55 * k / n) * math.sin(math.radians(g + 44 * k))) for k in range(n)]
for s in (1, -1):
    verso(organico(f"nv{s}", [bola((s * .30, -.74, Z - .48), (.24, .13, .20)), bola((s * .54, -.68, Z - .34), (.18, .12, .16)), bola((s * .10, -.72, Z - .62), (.20, .14, .16)), bola((s * .68, -.60, Z - .50), (.13, .10, .11))], mistura=.05, triangulos=260, tinta=NUV)); verso(tubo(f"vo{s}", [(s * .18, -.86, Z - .46), (s * .30, -.88, Z - .36), (s * .40, -.87, Z - .46), (s * .32, -.875, Z - .54), (s * .26, -.88, Z - .47)], [.03, .03, .03, .025, .015], n=9, lados=5, tinta=OURO))
# selo de raio no meio do tambor
verso(torno("sel", [(.02, 0), (.25, 0), (.27, .07), (.02, .09)][::-1] if False else [(.27, 0), (.25, .07), (.02, .08)], 12, pos=(0, -.77, Z + .10), rot=(90, 0, 0), bisel=.02, tinta=OURO)); verso(placa("rai", "raio", .05, tam=(.21, None), bisel=.012, pos=(0, -.865, Z + .10), tinta=acesa(RA), grupo=N + "Luz"))
# aureola com cinco tamborzinhos
A = [(1.28 * math.cos(math.radians(a)), 0, Z + .12 + 1.28 * math.sin(math.radians(a))) for a in range(12, 169, 13)]; tubo("aur", A, .05, n=24, lados=6, ponta="reta", tinta=OURO)
for s in (1, -1): garra(f"su{s}", (s * .70, 0, Z + .30), (s * 1.255, 0, Z + .40), .07, (0, 0, .03), fim=.05, tinta=OURO)
for i, a in enumerate((20, 55, 90, 125, 160)):
    c = Vector((1.28 * math.cos(math.radians(a)), 0, Z + .12 + 1.28 * math.sin(math.radians(a)))); r = .23 if a == 90 else .19
    mover([torno(f"mt{i}", [(r * .82, -.17), (r, -.05), (r, .05), (r * .82, .17)], 10, tinta=LACA), torno(f"mp{i}", [(.01, -.19), (r * .80, -.19), (r * .86, -.14)], 10, tinta=PELE), torno(f"mq{i}", [(r * .86, .14), (r * .80, .19), (.01, .19)], 10, tinta=PELE)], rot=(90, 0, 0), pos=c[:]); mover(argola(f"ma{i}", r + .01, .025, lados=10, sec=5, tinta=OURO), pos=c[:])
garra("rt", (0, 0, Z + 1.56), (0, 0, Z + 2.0), .08, lados=6, tinta=OURO)
# pescoco, corda sagrada com borlas, punhos
torno("pes", [(.17, 0), (.30, .08), (.26, .24), (.34, .40)], 10, pos=(0, 0, Z - 1.12), tinta=OURO); mover(argola("shi", .235, .07, lados=12, sec=6, tinta=tinta("corda", "#e5cf98")), rot=(90, 0, 0), pos=(0, 0, Z - 1.20))
for i, a in enumerate((-60, -120, 60, 120)): p = graus(a, .29, Z - 1.26); torno(f"bo{i}", [(.02, -.36), (.075, -.32), (.05, -.04), (.02, 0)], 7, pos=p, tinta=tinta("pelo", "#b4302a", cor2="#ff9a7a"))
for n_, z0, z1 in (("p1", 1.60, 2.40), ("p2", .46, 1.10)): trancado(n_, .158, z0, z1, 3, .13, .045, lados=8, tinta=PRETO)
torno("pm", [(.02, -.02), (.22, .05), (.27, .18), (.16, .34)], 10, suave=2, pos=(0, 0, 0), tinta=OURO); aro("pmc", .265, .06, .035, lados=10, pos=(0, 0, .17), tinta=LACA)
pegada(N, 2.0); pegada(N, .78, "Esquerda"); rastro(N, (1.1, 0, Z - .5), (1.1, 0, Z + .5)); efeito(N, "Impacto", (1.12, 0, Z), (1, 0, 0)); efeito(N, "Raio", (0, 0, Z + 1.4)); pivo(N, (0, 0, 2.0)); pivo(N + "Luz", (0, 0, 2.0))
fecha(PASTA, "alto", [(0, 0, Z + .3, 3.2), (.3, 0, Z + .2, 2.9, (1, -.7, .2))], clarao=.35, neons={N + "Luz": RA})
