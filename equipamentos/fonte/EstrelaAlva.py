"""Estrela-d'Alva: maca dos vigias que esperam o sol."""
# IDEIA     um vigia pegou a primeira estrela da manha e fez uma gaiola para ela nao cair; ela bate nas grades para sair
# SILHUETA  estrela de oito raios de ouro, raios longos e curtos, luz presa no meio
# CORES     60 ouro palido #f2cf7a | 30 esmalte azul noite, couro branco | 10 luz quente #fff0a8
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("EstrelaAlva", "fantasia", 79); N = "EstrelaAlva"; Z = 3.05; LZ = "#ffe27a"
OP = tinta("ouro", "#f6cf78"); NOITE = tinta("pintura", "#27346e"); BRC = tinta("couro", "#ece4d6")
tubo("has", [(0, 0, .25), (0, 0, 1.3), (0, 0, Z - .42)], [.12, .11, .14], n=5, lados=9, ponta="reta", tinta=NOITE)
torno("nuc", [(.02, -.40), (.25, -.20), (.335, 0), (.25, .20), (.02, .40)], 8, pos=(0, 0, Z), facetado=True, tinta=acesa(LZ), grupo=N + "Luz")
# oito grades: cada uma e um raio da estrela
for k in range(8):
    g = k % 2 == 0; c = .86 if g else .60
    q = placa(f"ra{k}", [(.06, -.62, 1), (.28, -.46), (.40, -.18), (c, .0, 1), (.40, .18), (.28, .46), (.06, .62, 1), (.16, .40), (.29, .12), (.29, -.12), (.16, -.40)], .13 if g else .10, centro=False, suave=2, bisel=.025, fio=.06, tinta=OP if g else BRONZE); mover(q, rot=(0, 0, 45 * k), pos=(0, 0, Z))
    if g: p = graus(45 * k, .52, Z); mover(torno(f"rb{k}", [(.05, -.09), (.05, .09)], 6, tinta=NOITE), rot=(90, 0, 45 * k), pos=p[:])
for s in (1, -1): mover(aro(f"cin{s}", .345, .07, .05, lados=16, tinta=NOITE), pos=(0, 0, Z + s * .24))
# raio de cima, o mais longo, e coroa de baixo
torno("pta", [(.16, 0), (.20, .08), (.11, .18), (.13, .24), (.01, .78)], 8, pos=(0, 0, Z + .54), facetado=True, tinta=OP); torno("bas", [(.13, 0), (.25, .10), (.20, .24), (.12, .34)], 8, pos=(0, 0, Z - .84), facetado=True, tinta=OP)
for k in range(4): garra(f"gb{k}", graus(90 * k + 45, .16, Z - .78), graus(90 * k + 45, .40, Z - .98), .055, graus(90 * k + 45, .02, .05), lados=5, tinta=OP)
# ceu estrelado no cabo, sineta do amanhecer
for i, (a, z, r) in enumerate(((-90, 1.92, .12), (-50, 1.66, .08), (90, 1.86, .11), (130, 1.60, .08), (-130, 1.56, .07), (40, 2.0, .07))): p = graus(a, .112, z); q = placa(f"es{i}", "estrela", .035, tam=(r * 1.5, None), bisel=.006, tinta=OP); mover(q, rot=(0, 0, a + 90), pos=p[:])
argola("sa", .07, .02, pos=(.21, 0, Z - .84), lados=8, sec=5, tinta=OP); tubo("sf", [(.21, 0, Z - .90), (.25, -.03, Z - 1.06), (.23, -.03, Z - 1.18)], .016, n=4, lados=5, tinta=OP); torno("sin", [(.12, 0), (.095, .05), (.08, .14), (.02, .20)], 9, pos=(.23, -.03, Z - 1.37), tinta=OP); torno("bad", [(.01, -.04), (.035, 0), (.01, .04)], 6, pos=(.23, -.03, Z - 1.38), tinta=NOITE)
# punho e pomo em lua
aro("a1", .135, .10, .05, lados=9, pos=(0, 0, 1.36), tinta=OP); enrolar("co", [.125, .145, .13], .44, 1.28, 6, .13, .04, lados=8, tinta=BRC); aro("a2", .135, .09, .05, lados=9, pos=(0, 0, .36), tinta=OP)
torno("pm", [(.04, 0), (.17, .05), (.20, .16), (.12, .28)], 9, suave=2, pos=(0, 0, .02), tinta=NOITE); verso(placa("lua", "lua", .05, tam=(.15, None), bisel=.01, pos=(0, -.195, .17), tinta=OP))
pegada(N, .86); rastro(N, (.5, 0, Z - .3), (.0, 0, Z + 1.2)); efeito(N, "Estrela", (0, 0, Z)); pivo(N, (0, 0, .86)); pivo(N + "Luz", (0, 0, Z))
fecha(PASTA, "alto", [(0, 0, Z + .05, 2.1), (0, 0, 1.3, 2.0)], clarao=.5, neons={N + "Luz": LZ}, solto=("nuc",))
