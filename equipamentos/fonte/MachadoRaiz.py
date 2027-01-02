"""Machado Raiz-Viva: a floresta de Eldoria engoliu um machado de pedra e nao devolveu."""
# IDEIA     uma raiz cresceu em volta de uma lamina antiga de pedra; hoje ela floresce e a pedra lembra as runas
# SILHUETA  cabo de duas raizes torcidas, tres dedos de madeira apertando a pedra, cogumelos e broto em cima
# CORES     60 madeira viva #7a5a40 | 30 pedra lavanda, musgo | 10 runa verde acesa, flor lilas
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("MachadoRaiz", "fantasia", 23); N = "MachadoRaiz"; Z = 2.85
VIVA = tinta("madeira", "#7b5a3f", veio=1.4, cor2="#4f3a2c"); CLARA = tinta("madeira", "#9a7650"); FOLHA = tinta("folha", "#6f9a4a", cor2="#c4dd7a", nervura=3); CH = tinta("pintura", "#c8663c"); PE = tinta("osso", "#efe3cc")
E1 = [(.0, 0, .0), (.09, .05, .6), (-.07, -.05, 1.25), (.08, .04, 1.9), (-.05, 0, 2.5), (-.10, 0, 3.15)]; E2 = [(.02, 0, .05), (-.09, -.06, .65), (.08, .06, 1.3), (-.08, -.05, 1.9), (.06, .0, 2.45), (.02, 0, 3.0)]
tubo("r1", E1, [.06, .125, .115, .12, .15, .11], n=20, lados=8, tinta=VIVA); tubo("r2", E2, [.05, .10, .10, .10, .12, .09], n=20, lados=7, tinta=CLARA)
# lamina de pedra lascada, pesada, com runa acesa
S = placa("pedra", [(-.18, .30, 1), (.30, .46, 1), (.78, .88, 1), (1.18, .62, 1), (1.36, .10, 1), (1.28, -.44, 1), (.92, -.92, 1), (.58, -.52, 1), (.16, -.40, 1), (-.20, -.26, 1)], .44, centro=False, bisel=.06, fio=.36, fio_onde=lambda x, z: (x - .72) / .2, lascas=4, pos=(0, 0, Z), tinta=tinta("pedra", "#8f8aa8", fio="#dcd8ea", rachaduras=.6, musgo=.25, cor2="#7b9a4c"))
runas("run", 2, .34, 1.30, .17, .05, pos=(.74, -.215, Z + .10), tinta=acesa("#9dffa0"), frente_e_tras=.43, grupo=N + "Luz")
# dedos de raiz que apertam a pedra, na frente e atras
for s in (1, -1):
    for i, (z, x, dz, r) in enumerate(((.34, .86, .16, .11), (.02, .50, -.08, .10), (-.30, .74, -.26, .10))): tubo(f"dd{s}{i}", [(-.10, 0, Z + z * .8), (.02, -s * .24, Z + z), (x * .6, -s * .27, Z + z + dz * .5), (x, -s * .20, Z + z + dz)], [.12, r, r * .75, .03], n=8, lados=6, ponta="fina", tinta=VIVA if i != 1 else CLARA)
# galho quebrado atras, com broto
tubo("gal", [(-.06, 0, Z + .05), (-.42, 0, Z + .22), (-.66, 0, Z + .56)], [.13, .10, .06], n=7, lados=7, ponta="reta", tinta=VIVA); tubo("brt", [(-.08, 0, 3.10), (-.16, -.04, 3.40), (-.05, -.06, 3.72), (.08, -.06, 3.84)], [.08, .05, .035, .02], n=8, lados=6, ponta="fina", tinta=CLARA)
for i, (p, a, t, c) in enumerate((((-.06, -.06, 3.70), 40, 30, .36), ((-.13, -.04, 3.46), 200, 24, .32), ((.06, -.06, 3.84), 0, 62, .30), ((-.56, -.02, Z + .44), 170, 36, .34), ((-.64, 0, Z + .56), 250, 54, .28))): q = folha(f"fo{i}", c, .19, .03, cair=.3, tinta=FOLHA); mover(q, rot=(t, 0, a + 90), pos=p)
fl = flor("flo", .17, 5, "pontuda", .8, pos=(0, 0, 0), miolo="#ffe08a", tinta=tinta("petala", "#b58be0", cor2="#efd9ff")); apontar(fl, (.10, -.08, 3.86), (.34, -.40, 4.12))
# cogumelos e musgo na cabeca
for i, (p, d, r) in enumerate((((-.20, -.13, Z + .16), (-.5, -.6, .8), .14), ((-.20, -.15, Z - .10), (-.6, -.7, .5), .10), ((-.21, .13, Z + .02), (-.5, .7, .6), .13), ((.06, -.12, .50), (.3, -.8, .5), .08))):
    k = [torno(f"cp{i}", [(.012, .13), (r * .6, .12), (r * 1.15, .04), (r, .0), (r * .3, .02)][::-1], 9, suave=2, pos=(0, 0, .09), tinta=CH), torno(f"cs{i}", [(r * .32, 0), (r * .25, .11)], 7, tinta=PE)]
    for o in k: apontar(o, p, Vector(p) + Vector(d))
for i, (x, y, z, t) in enumerate(((-.16, -.10, Z + .36, .17), (-.05, .14, Z + .30, .15), (-.18, .02, Z - .36, .16))): organico(f"mu{i}", [bola((x, y, z), (t, t * .7, t * .55)), bola((x + t * .7, y, z - .05), t * .5)], mistura=.05, triangulos=110, tinta=tinta("grama", "#7f9c4a"))
# punho de cipo trancado e raizinhas no fim do cabo
enrolar("cip", [.17, .18, .17], .58, 1.30, 6, .09, .05, lados=8, tinta=tinta("corda", "#a08a55"))
for i, (a, l) in enumerate(((20, .30), (140, .24), (255, .34))): garra(f"rz{i}", graus(a, .03, .10), graus(a, .22, .10 - l), .05, graus(a, .07, .0), lados=5, tinta=VIVA)
pegada(N, .94); rastro(N, (.9, 0, Z - .8), (.8, 0, Z + .8)); efeito(N, "Broto", (-.05, 0, 3.75)); efeito(N, "Runa", (.6, -.24, Z), (0, -1, 0)); pivo(N, (0, 0, .94)); pivo(N + "Luz", (0, 0, .94))
fecha(PASTA, "alto", [(.3, 0, Z + .2, 2.5), (-.1, 0, Z + .5, 1.6, (-.8, -1, .5))], clarao=.4, neons={N + "Luz": "#9dffa0"})
