"""Espinho da Rosa: adaga de duelo da nobreza de Valdora."""
# IDEIA     presente de uma rainha para quem a traiu: uma rosa de prata que so floresce quando fura alguem
# SILHUETA  estilete torcido como caule, rosa aberta na guarda, ramo de espinhos curvando para proteger os dedos
# CORES     60 prata #c3cad8 | 30 rosa carmim #b6263f | 10 verde escuro esmaltado
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("EspinhoRosa", "fantasia", 41); N = "EspinhoRosa"; Z = .98
PRATA = metal("#dde3f0", "#ffffff", "#8f98b0"); CARM = tinta("petala", "#b3203c", cor2="#ff7d8c"); VD = tinta("pintura", "#2c5e48"); FO = tinta("folha", "#3f7d57", cor2="#a8d6a0", nervura=3)
# estilete de quatro quinas que torce ate a metade
a = [[(r * math.cos(math.radians(90 * k + g)), r * .8 * math.sin(math.radians(90 * k + g)), z) for k in range(4)] for r, z, g in ((.07, Z - .32, 0), (.12, Z + .05, 0), (.12, Z + .175, 12), (.12, Z + .30, 25), (.128, Z + .425, 37), (.135, Z + .55, 50), (.126, Z + .675, 62), (.115, Z + .80, 75), (.108, Z + .90, 83), (.10, Z + 1.0, 90), (.085, Z + 1.35, 90), (.055, Z + 1.70, 90), (.03, Z + 2.0, 90))]
loft("lam", a, bisel=.007, tinta=metal("#c9d1e2", "#ffffff"))
torno("cal", [(.11, Z - .26), (.165, Z - .02), (.175, Z + .20), (.15, Z + .27), (.10, Z + .31)], 8, bisel=.012, tinta=PRATA)      # colarinho que segura a lamina dentro da rosa
# espinhos de prata na parte torcida
for i, (g, z) in enumerate(((20, .32), (150, .44), (265, .58), (60, .72), (190, .86))): p = graus(g, .08, Z + z); garra(f"es{i}", p, p + graus(g, .17, .10), .04, lados=5, tinta=PRATA)
# a rosa: tres camadas de petalas, frente e costas
for s in (1, -1):
    fl = flor(f"rosa{s}", .38, 6, "coracao", .66, camadas=3, miolo="#7d1228", tinta=CARM); apontar(fl, (0, -s * .06, Z - .06), (0, -s * 1, Z - .02))
    for i, g in enumerate((35, 155, 275)): apontar(placa(f"sp{s}{i}", [(-.02, 0, 1), (.02, 0, 1), (.10, .18), (0, .40, 1), (-.10, .18)], .035, centro=False, suave=2, bisel=.01, tinta=FO), (math.cos(math.radians(g)) * .15, -s * .05, Z - .06 + math.sin(math.radians(g)) * .15), (math.cos(math.radians(g)) * 2, -s * .3, Z - .06 + math.sin(math.radians(g)) * 2))
# ramo que protege os dedos e outro que sobe do lado oposto
R1 = [(.10, 0, Z - .06), (.46, 0, Z - .02), (.60, 0, Z - .30), (.52, 0, Z - .62), (.28, 0, Z - .86), (.10, 0, Z - .90)]; tubo("rm1", R1, [.06, .055, .05, .05, .045, .04], n=16, lados=6, tinta=PRATA); R2 = [(-.08, 0, Z - .04), (-.42, 0, Z + .02), (-.56, 0, Z + .28), (-.40, 0, Z + .42)]; tubo("rm2", R2, [.06, .05, .04, .012], n=10, lados=6, ponta="fina", tinta=PRATA)
for i, (R, t, g) in enumerate(((R1, .22, 60), (R1, .42, 0), (R1, .62, -30), (R1, .80, -70), (R2, .45, 200), (R2, .70, 120))): p = Vector(trilho(R, t)[0]); d = Vector((math.cos(math.radians(g)), 0, math.sin(math.radians(g)))); garra(f"et{i}", p, p + d * .17, .035, (0, 0, .02), lados=5, tinta=PRATA)
for i, (p, d) in enumerate((((.60, 0, Z - .30), (1, -.3, .5)), ((-.55, 0, Z + .22), (-1, -.3, .2)), ((.40, 0, Z - .76), (.6, -.4, -.8)))): apontar(placa(f"fr{i}", [(-.015, 0, 1), (.015, 0, 1), (.085, .13), (0, .30, 1), (-.085, .13)], .03, centro=False, suave=2, bisel=.008, tinta=FO), p, Vector(p) + Vector(d))
# cabo esmaltado com fio de prata e pomo em botao
torno("cab", [(.11, .16), (.145, .46), (.12, .84)], 10, suave=2, tinta=VD); enrolar("fio", [.125, .152, .13], .20, .80, 5, .035, .03, lados=8, tinta=PRATA); aro("a1", .135, .08, .04, lados=10, pos=(0, 0, .84), tinta=PRATA)
torno("bot", [(.02, -.20), (.12, -.08), (.15, .05), (.09, .18)], 8, suave=2, pos=(0, 0, .0), tinta=CARM)
for k in range(5): d = graus(72 * k + 90); apontar(placa(f"se{k}", [(-.05, 0, 1), (.05, 0, 1), (.08, .12), (0, .30, 1), (-.08, .12)], .035, centro=False, suave=2, bisel=.01, tinta=FO), d * .06 + Vector((0, 0, .18)), d * .22 + Vector((0, 0, -.06)))
pegada(N, .50); rastro(N, (0, 0, Z + .5), (0, 0, Z + 2.0)); efeito(N, "Petalas", (0, 0, Z + .1)); pivo(N, (0, 0, .50))
fecha(PASTA, "alto", [(0, 0, Z + .05, 1.5), (.15, 0, .30, 1.5)], clarao=.2)
