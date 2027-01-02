"""Mandíbula do Leviatã: espada de duas mãos feita de osso de fera marinha."""
# IDEIA     pescadores de Silverbrook arrancaram a mandibula do leviata; a isca de luz dele continua acesa e pendurada na ponta
# SILHUETA  osso em arco com fileira de dentes de tamanhos diferentes de um lado so; antena com a lanterna caindo para tras
# CORES     60 osso #e6d6b4 | 30 escama petroleo #24606b, corda | 10 isca acesa #7dffe0
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MandibulaLeviata", "fantasia", 9); N = "MandibulaLeviata"
OSS = tinta("osso", "#e3d3b2", cor2="#9a7a58"); DENTE = tinta("osso", "#f8f0da", cor2="#b98f62"); ESC = tinta("escama", "#25636e", tamanho=.17, cor2="#7fd0c4"); CORDA_ = tinta("corda", "#b98f5a"); PELE = tinta("pele", "#1f4f5c")
B = [(-.02, 0, 1.80), (-.10, 0, 2.7), (-.02, 0, 3.9), (.26, 0, 5.1), (.74, 0, 6.15)]; O = organico("osso", [cadeia(B, [.33, .30, .33, .27, .07]), bola((-.20, 0, 1.95), (.30, .30, .34)), capsula((-.22, 0, 4.2), (-.44, 0, 4.72), .15, .07), capsula((-.28, 0, 3.0), (-.50, 0, 3.42), .14, .06)], mistura=.10, triangulos=900, tinta=OSS); mover(O, esc=(1, .62, 1))
# dentes: grandes e pequenos, quase todos apontando para cima
for i, (t, c, r, k) in enumerate([(.10, .50, .14, .10), (.20, .78, .17, .22), (.31, .58, .14, .16), (.42, .92, .19, .30), (.54, .62, .15, .24), (.66, .82, .17, .34), (.78, .52, .13, .28), (.89, .40, .10, .26)]):
    p, d, R = trilho(B, t, [.33, .30, .33, .27, .07]); q = Vector(p) + Vector((R * .72, 0, 0)); garra(f"d{i}", q, q + Vector((c, 0, k)), r, (-.02, 0, -.10), n=6, lados=7, tinta=DENTE)
    if i % 2 == 0: o = garra(f"dt{i}", q + Vector((-.06, -.10, .24)), q + Vector((c * .42, -.13, .38)), r * .6, (0, 0, -.05), lados=5, tinta=DENTE); espelhar(o, "y")
for v in ("frente", "tras"):
    m = 1 if v == "frente" else -1; rachadura("rch" + v, O, [(-.22 * m, 4.42), (-.02 * m, 4.20), (.06 * m, 3.96), (.02 * m, 3.72)], .07, 3, cor="#6d5136", lado=v); rachadura("rch2" + v, O, [(.44 * m, 5.5), (.32 * m, 5.25), (.20 * m, 5.05)], .05, 2, cor="#6d5136", lado=v)
# gengiva de escama ainda presa na base, com nadadeira
tubo("geng", [(-.02, 0, 1.62), (-.05, 0, 1.95), (-.10, 0, 2.35), (-.11, 0, 2.74)], [.30, .37, .33, .30], n=9, lados=14, achatar=.74, ponta="reta", tinta=ESC)
for i, (z, c, a) in enumerate(((2.05, .62, -58), (2.30, .78, -44), (2.56, .60, -30))): placa(f"nad{i}", [(-.10, 0, 1), (.10, 0, 1), (.12, c * .6), (0, c, 1), (-.13, c * .55)], .07, centro=False, suave=2, bisel=.02, pos=(-.26, 0, z), rot=(0, a, 0), tinta=tinta("membrana", "#2f8f93"))
# amarra de corda e um arpao quebrado que ficou cravado
for i, z in enumerate((2.72, 2.84, 2.96)): argola(f"co{i}", .30, .065, pos=(-.10, 0, z), rot=(90, 0, 0), lados=14, sec=6, tinta=CORDA_, esc=(1, .78, 1)) if False else mover(argola(f"co{i}", .32, .06, lados=12, sec=5, tinta=CORDA_), rot=(90, 0, 0), pos=(-.10, 0, z), esc=(1, .74, 1))
tubo("arp", [(-.62, -.30, 3.72), (-.10, -.05, 3.52), (.18, .22, 3.40)], [.055, .05, .05], n=3, lados=7, ponta="reta", tinta=MADEIRA2); placa("arpf", [(0, 0, 1), (.13, -.16, 1), (.035, -.12), (0, -.05), (-.035, -.12), (-.13, -.16, 1)], .06, centro=False, bisel=.015, pos=(.20, .24, 3.50), rot=(0, 62, 40), tinta=FERRO); argola("arpa", .07, .022, pos=(-.60, -.29, 3.71), lados=8, sec=5, tinta=FERRO)
# antena com a isca acesa
A = [(.60, 0, 5.85), (.30, 0, 6.42), (-.30, 0, 6.55), (-.74, 0, 6.10), (-.80, 0, 5.62)]; tubo("ant", A, [.09, .075, .06, .05, .045], n=14, lados=6, tinta=PELE); torno("isca", [(.03, 0), (.16, .10), (.20, .24), (.13, .40), (.04, .46)], 10, suave=3, pos=(-.80, 0, 5.18), tinta=acesa("#7dffe0"), grupo=N + "Luz")
for k in range(4): garra(f"ig{k}", Vector((-.80, 0, 5.66)) + graus(90 * k + 45, .05), Vector((-.80, 0, 5.34)) + graus(90 * k + 45, .17), .035, graus(90 * k + 45, .09), lados=5, tinta=PELE)
torno("gotinha", [(.01, 0), (.05, .07), (.01, .2)], 6, pos=(-.80, 0, 4.98), tinta=PELE)
# guarda de costelas e cabo de madeira do mar
for s in (1, -1): garra(f"cos{s}", (s * .16, 0, 1.60), (s * .92, 0, 1.98 if s > 0 else 1.74), .13, (0, 0, -.16), n=7, lados=7, tinta=OSS); garra(f"cos2{s}", (s * .12, 0, 1.48), (s * .58, 0, 1.28), .09, (0, 0, -.06), lados=6, tinta=OSS)
torno("colar", [(.20, 0), (.30, .08), (.28, .26), (.22, .34)], 10, pos=(0, 0, 1.38), tinta=OSS); tubo("cab", [(0, 0, .30), (.04, 0, .75), (-.03, 0, 1.15), (0, 0, 1.52)], [.16, .18, .165, .18], n=9, lados=9, tinta=tinta("madeira", "#7c6a5c")); enrolar("crd", [.19, .20, .185, .19], .46, 1.34, 8, .085, .05, lados=8, tinta=CORDA_)
argola("anc", .22, .065, pos=(0, 0, .12), lados=14, sec=7, tinta=FERRO); torno("pom", [(.15, 0), (.22, .06), (.20, .18), (.15, .22)], 9, pos=(0, 0, .24), tinta=FERRO)
for i, (x, y, z, r) in enumerate(((-.30, -.14, 3.30, .07), (-.24, -.17, 3.42, .055), (-.28, .15, 4.0, .065))): q = torno(f"crac{i}", [(r, 0), (r * .8, r * .7), (r * .45, r * .9), (r * .35, r * .5), (.005, r * .45)], 7, tinta=tinta("pedra", "#c9c2b6")); apontar(q, (x, y * .7, z), (x - .3, y * 2.2, z + .05))
pegada(N, 1.14); pegada(N, .62, "Esquerda"); rastro(N, (.3, 0, 2.2), (.8, 0, 6.1)); efeito(N, "Isca", (-.80, 0, 5.4)); pivo(N, (0, 0, 1.14)); pivo(N + "Luz", (-.80, 0, 5.62))
fecha(PASTA, "alto", [(-.1, 0, 1.9, 2.4), (-.1, 0, 5.5, 2.6)], neons={N + "Luz": "#7dffe0"}, solto=("gotinha",))
