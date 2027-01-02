"""Vinha Carnívora: alimente antes de usar."""
# IDEIA     a jardineira de Eldoria criou uma dioneia no colo; a planta cresceu, ganhou ciume e virou chicote
# SILHUETA  cipo grosso em onda com folhas e espinhos, boca de dioneia erguida na ponta como uma cobra
# CORES     60 verde #5f8f45 | 30 madeira, petalas roxas | 10 boca rosa com nectar aceso
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("VinhaCarnivora", "fantasia", 151); N = "VinhaCarnivora"; NE = "#ffe45a"
VD = tinta("pintura", "#64944a", fio="#a9cf73"); VE = tinta("pintura", "#4b7a42", fio="#8fbf62"); MA = tinta("madeira", "#6d4c3a", veio=1.3); ESP = tinta("osso", "#f3d9c0", cor2="#a8475a"); FO = tinta("folha", "#6da04a", cor2="#d0e88a", nervura=3); ROX = tinta("petala", "#8b4fb0", cor2="#e6b8ff")
# cabo de raiz com bulbo embaixo e petalas em volta da saida
tubo("cab", [(0, 0, .10), (.04, 0, .5), (-.02, 0, 1.0), (0, 0, 1.38)], [.13, .135, .13, .18], n=10, lados=8, tinta=MA); enrolar("pu", .145, .36, 1.08, 5, .12, .045, lados=8, tinta=tinta("couro", "#8a5a3a"), pos=(.02, 0, 0))
torno("bul", [(.02, -.22), (.17, -.14), (.24, .02), (.17, .20), (.10, .30)], 9, suave=2, tinta=tinta("pintura", "#a65a86", fio="#e8a9c8"))
for k in range(4): a = 90 * k + 30; tubo(f"ra{k}", [graus(a, .10, -.16)[:], graus(a + 15, .20, -.32)[:], graus(a + 50, .16, -.50)[:]], [.05, .035, .01], n=6, lados=5, ponta="fina", tinta=MA)
for k in range(6): d = graus(60 * k + 20); q = placa(f"pe{k}", [(-.05, 0, 1), (.05, 0, 1), (.16, .24), (.0, .52, 1), (-.16, .24)], .045, centro=False, suave=2, bisel=.012, tinta=ROX if k % 2 else FO); apontar(q, d * .10 + Vector((0, 0, 1.30)), d * .44 + Vector((0, 0, 1.56)))
# cipo em quatro trechos
P = [(0, 0, 1.30), (-.10, 0, 1.85), (.22, 0, 2.45), (.95, .05, 2.72), (1.65, .05, 2.95), (1.98, .28, 3.50), (1.80, .10, 4.10), (1.98, -.28, 4.65), (1.72, -.10, 5.20), (1.20, .0, 5.42)]
def trecho(i, q, a, b, g):
    r = lambda t: .155 - .06 * t; tubo(f"ci{i}", q, [r(a) * 1.10] + [r(a + (b - a) * k / 6) for k in range(1, 6)] + [r(b)], n=12, lados=7, tinta=VD if i % 2 == 0 else VE, grupo=g); T = lambda t: tuple(map(Vector, trilho(P, t)[:2]))
    p, d = T(a + .004); no = torno(f"no{i}", [(r(a) * .8, -.09), (r(a) * 1.35, 0), (r(a) * .8, .09)], 8, tinta=VE, grupo=g); apontar(no, p, p + d)
    for k in range(4):
        t = a + (b - a) * (k + .6) / 4.2; p, d = T(t); u = d.cross(Vector((math.cos(k * 2.3 + i), math.sin(k * 2.3 + i), .3))).normalized(); garra(f"es{i}{k}", p + u * r(t) * .6, p + u * (r(t) + .20) + d * .10, .055, lados=5, tinta=ESP, grupo=g)
    for k in range(2):
        t = a + (b - a) * (k * .5 + .3); p, d = T(t); s = 1 if (k + i) % 2 else -1; u = (d.cross(Vector((0, 1, 0))) * s + Vector((0, -.5 * s, 0))).normalized(); q_ = placa(f"fo{i}{k}", [(-.02, 0, 1), (.02, 0, 1), (.13, .16), (.08, .34), (0, .46, 1), (-.08, .34), (-.13, .16)], .035, centro=False, suave=2, bisel=.01, tinta=FO, grupo=g); apontar(q_, p + u * r(t) * .7, p + u + d * .5, giro=40 * k)
gomos(N, P, 4, trecho)
# gavinhas e uma flor no meio do cipo
for i, (t, s) in enumerate(((.33, 1), (.70, -1))): p = Vector(trilho(P, t)[0]); e = [(p + Vector((.05 * s + .16 * (1 - k / 9) * math.cos(k * .9), s * (.06 + .035 * k), .14 + .16 * (1 - k / 9) * math.sin(k * .9))))[:] for k in range(9)]; tubo(f"gv{i}", [p[:]] + e, [.03, .028, .026, .024, .022, .02, .018, .016, .014, .01], n=16, lados=4, tinta=VE, grupo=f"{N}Corda{int(t * 4) + 1}")
f_ = flor("flo", .24, 5, "redonda", .5, camadas=2, tinta=ROX); pf = Vector(trilho(P, .455)[0]); apontar(f_, pf + Vector((0, -.08, .05)), pf + Vector((.1, -1, .5))); [o.__setitem__("f_grupo", N + "Corda2") for o in (f_ if isinstance(f_, (list, tuple)) else [f_])]
# boca de dioneia: duas conchas com cilios, aberta para tras (-X) e para cima
B = N + "Boca"; PO = Vector(P[-1]); D = (PO - Vector(P[-2])).normalized()
def concha(s):
    pts = []; M_ = []
    chapa(f"bo{s}", lambda u, v: ((.10 + .74 * v) * 1.0, .43 * math.sin(math.pi * (v * .86 + .08)) * (2 * u - 1), s * (.05 + .30 * math.sin(math.pi * v * .9) * (1 - .55 * (2 * u - 1) ** 2) + .16 * v)), 6, 5, .07, tinta=tinta("pele", "#6f9f4c", manchas=[]), grupo=B)
    chapa(f"bi{s}", lambda u, v: ((.14 + .66 * v) * 1.0, .37 * math.sin(math.pi * (v * .84 + .08)) * (2 * u - 1), s * (.02 + .27 * math.sin(math.pi * v * .9) * (1 - .55 * (2 * u - 1) ** 2) + .15 * v)), 6, 5, .05, tinta=tinta("pele", "#d8406e"), grupo=B)
    for k in range(7): a = -1 + 2 * k / 6; v = .97 - .34 * abs(a) ** 2; y = .43 * math.sin(math.pi * (v * .86 + .08)) * (1 if abs(a) > .9 else .9) * a * (1.4 if abs(a) < .9 else 1); y = max(-.40, min(.40, y)); x = .10 + .74 * v; z = s * (.05 + .30 * math.sin(math.pi * v * .9) * (1 - .55 * min(1, abs(a)) ** 2) + .16 * v); garra(f"ci{s}{k}", (x - .03, y, z), (x + .22, y * 1.12, z - s * .16), .042, (.03, 0, s * .05), lados=5, tinta=ESP, grupo=B)
q = nova(lambda: [concha(s) for s in (1, -1)]); q.append(torno("ca", [(.06, -.10), (.13, 0), (.15, .12), (.05, .20)], 8, rot=(0, 90, 0), tinta=VE, grupo=B)); q += [torno(f"ne{i}", [(.01, -r), (r, 0), (.01, r)], 8, suave=1, pos=(x, y, z), tinta=acesa(NE), grupo=N + "Luz") for i, (x, y, z, r) in enumerate(((.40, 0, .0, .09), (.56, .13, -.06, .055), (.54, -.12, .06, .05)))]
mover(q, rot=(0, math.degrees(math.atan2(-D.z, D.x)) - 8, 0), pos=PO[:])
pegada(N, .72, x=.02); pivo(N, (.02, 0, .72)); pivo(B, PO); pivo(N + "Luz", PO); encaixe(B, "RastroPonta", PO + D * .8); encaixe(N, "RastroBase", (0, 0, 1.5)); encaixe(B, "EfeitoNectar", PO + D * .5)
fecha(PASTA, "largo", [(PO.x - .3, 0, PO.z, 2.2), (.1, 0, 1.1, 2.9)], clarao=.35, neons={N + "Luz": NE}, solto=("ne0", "ne1", "ne2"))
